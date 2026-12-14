"""
Training and inference for the lightweight 1D CNN.

Design choices that matter for this project
-------------------------------------------
* Class imbalance. The stream is dominated by attacks, and after a concept
  change the *mix* is what changes. Training on the *initial* concept only
  (Experiment A) already learns a skewed prior; we therefore do **not** apply
  class weights to the base model, because the whole point of Experiment A is
  to show what an un-adapted model does. For retraining we also keep it plain,
  so the two experiments differ only in *whether* the model is adapted, not in
  how it is weighted. This keeps the comparison fair and is stated in the
  README.
* Determinism. Every entry point seeds Python, NumPy and PyTorch from the same
  config value; DataLoader shuffling uses a torch Generator seeded the same
  way.
* CPU only. No CUDA calls anywhere.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

from .cnn_model import LightweightCNN

__all__ = ["Trainer", "TrainHistory", "train_model"]


@dataclass
class TrainHistory:
    train_loss: list[float] = field(default_factory=list)
    val_loss: list[float] = field(default_factory=list)
    train_acc: list[float] = field(default_factory=list)
    val_acc: list[float] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "train_loss": self.train_loss,
            "val_loss": self.val_loss,
            "train_acc": self.train_acc,
            "val_acc": self.val_acc,
        }


class Trainer:
    """Owns the model, optimizer and training loop.

    Parameters
    ----------
    n_features, n_classes : int
        Shapes of the input and output.
    epochs, batch_size, learning_rate, weight_decay : training hyper-parameters.
    device : torch.device
        Always CPU in this project, but kept explicit so the code is portable.
    """

    def __init__(
        self,
        n_features: int,
        n_classes: int,
        conv_channels: tuple[int, int] = (32, 64),
        kernel_size: int = 3,
        dropout: float = 0.3,
        epochs: int = 40,
        batch_size: int = 64,
        learning_rate: float = 1e-3,
        weight_decay: float = 1e-4,
        device: str | torch.device = "cpu",
    ) -> None:
        self.n_features = n_features
        self.n_classes = n_classes
        self.epochs = epochs
        self.batch_size = batch_size
        self.device = torch.device(device)
        self.model = LightweightCNN(
            n_features=n_features,
            n_classes=n_classes,
            conv_channels=conv_channels,
            kernel_size=kernel_size,
            dropout=dropout,
        ).to(self.device)
        self.optimizer = torch.optim.AdamW(
            self.model.parameters(), lr=learning_rate,
            weight_decay=weight_decay)
        self.loss_fn = nn.CrossEntropyLoss()

    # ------------------------------------------------------------------ #
    def _loader(self, X: np.ndarray, y: np.ndarray, shuffle: bool,
                seed: int = 0) -> DataLoader:
        dataset = TensorDataset(
            torch.from_numpy(np.asarray(X, dtype=np.float32)),
            torch.from_numpy(np.asarray(y, dtype=np.int64)),
        )
        generator = torch.Generator().manual_seed(seed)
        return DataLoader(
            dataset,
            batch_size=self.batch_size,
            shuffle=shuffle,
            generator=generator,
            num_workers=0,  # Windows-safe and fast enough at this scale
            drop_last=False,
        )

    def _run_epoch(self, loader: DataLoader, train: bool) -> tuple[float, float]:
        if train:
            self.model.train()
        else:
            self.model.eval()
        total_loss, correct, seen = 0.0, 0, 0
        context = torch.enable_grad() if train else torch.no_grad()
        with context:
            for xb, yb in loader:
                xb, yb = xb.to(self.device), yb.to(self.device)
                if train:
                    self.optimizer.zero_grad()
                logits = self.model(xb)
                loss = self.loss_fn(logits, yb)
                if train:
                    loss.backward()
                    self.optimizer.step()
                total_loss += float(loss.item()) * len(yb)
                correct += int((logits.argmax(dim=1) == yb).sum().item())
                seen += len(yb)
        return total_loss / max(seen, 1), correct / max(seen, 1)

    # ------------------------------------------------------------------ #
    def fit(
        self,
        X_train: np.ndarray,
        y_train: np.ndarray,
        X_val: np.ndarray | None = None,
        y_val: np.ndarray | None = None,
        epochs: int | None = None,
        seed: int = 0,
    ) -> TrainHistory:
        """Train the model. Records per-epoch train/validation loss."""
        epochs = self.epochs if epochs is None else epochs
        train_loader = self._loader(X_train, y_train, shuffle=True, seed=seed)
        val_loader = (self._loader(X_val, y_val, shuffle=False, seed=seed)
                      if X_val is not None and len(X_val) else None)
        history = TrainHistory()
        for epoch in range(epochs):
            tr_loss, tr_acc = self._run_epoch(train_loader, train=True)
            history.train_loss.append(tr_loss)
            history.train_acc.append(tr_acc)
            if val_loader is not None:
                va_loss, va_acc = self._run_epoch(val_loader, train=False)
                history.val_loss.append(va_loss)
                history.val_acc.append(va_acc)
            if (epoch + 1) % 10 == 0 or epoch == epochs - 1:
                msg = (f"    epoch {epoch + 1:3d}/{epochs}  "
                       f"train_loss={tr_loss:.4f} acc={tr_acc:.3f}")
                if val_loader is not None:
                    msg += (f"  val_loss={va_loss:.4f} acc={va_acc:.3f}")
                print(msg)
        return history

    # ------------------------------------------------------------------ #
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Return predicted class indices for X."""
        self.model.eval()
        loader = self._loader(X, np.zeros(len(X), dtype=np.int64),
                              shuffle=False)
        preds = []
        with torch.no_grad():
            for xb, _ in loader:
                logits = self.model(xb.to(self.device))
                preds.append(logits.argmax(dim=1).cpu().numpy())
        return np.concatenate(preds) if preds else np.empty(0, dtype=np.int64)

    def save(self, path: str | Path) -> None:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        torch.save({
            "state_dict": self.model.state_dict(),
            "n_features": self.n_features,
            "n_classes": self.n_classes,
        }, path)

    def load(self, path: str | Path) -> "Trainer":
        payload = torch.load(path, map_location=self.device, weights_only=True)
        self.model.load_state_dict(payload["state_dict"])
        return self


def train_model(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_val: np.ndarray | None,
    y_val: np.ndarray | None,
    cfg: dict,
    seed: int = 42,
) -> tuple[Trainer, TrainHistory]:
    """Convenience wrapper: build a Trainer from the config dict and fit it."""
    torch.manual_seed(seed)
    trainer = Trainer(
        n_features=X_train.shape[1],
        n_classes=int(max(y_train.max() + 1, len(np.unique(y_train)))),
        conv_channels=tuple(cfg.get("conv_channels", (32, 64))),
        kernel_size=int(cfg.get("kernel_size", 3)),
        dropout=float(cfg.get("dropout", 0.3)),
        epochs=int(cfg.get("epochs", 40)),
        batch_size=int(cfg.get("batch_size", 64)),
        learning_rate=float(cfg.get("learning_rate", 1e-3)),
        weight_decay=float(cfg.get("weight_decay", 1e-4)),
    )
    history = trainer.fit(X_train, y_train, X_val, y_val, seed=seed)
    return trainer, history
