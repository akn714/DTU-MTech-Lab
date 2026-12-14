"""
Project-wide configuration loading.

A single YAML file (configs/config.yaml) drives every entry point so that the
experiments are reproducible and easy to modify.
"""
from __future__ import annotations

import random
from pathlib import Path
from typing import Any

import numpy as np
import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG = PROJECT_ROOT / "configs" / "config.yaml"


def load_config(path: str | Path | None = None) -> dict[str, Any]:
    """Load the YAML config and resolve relative paths against the project root."""
    cfg_path = Path(path) if path else DEFAULT_CONFIG
    with cfg_path.open("r", encoding="utf-8") as fh:
        cfg = yaml.safe_load(fh)

    # Turn every path-like value into an absolute path under the project root,
    # so all commands work regardless of the current working directory.
    def _resolve(d: dict[str, Any]) -> dict[str, Any]:
        for key, value in d.items():
            if isinstance(value, dict):
                _resolve(value)
            elif isinstance(value, str) and (
                value.startswith("data/") or value.startswith("outputs/")
            ):
                d[key] = str(PROJECT_ROOT / value)
        return d

    cfg = _resolve(cfg)
    cfg["_project_root"] = str(PROJECT_ROOT)
    return cfg


def set_seed(seed: int) -> None:
    """Seed every RNG we use so runs are reproducible."""
    random.seed(seed)
    np.random.seed(seed)
    try:
        import torch

        torch.manual_seed(seed)
        torch.use_deterministic_algorithms(False)  # CPU conv kernels vary slightly
    except ImportError:  # torch is optional for pure data scripts
        pass
