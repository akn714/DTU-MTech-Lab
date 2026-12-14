"""
Download the official Bot-IoT 5% subset.

Dataset provenance
------------------
The official Bot-IoT dataset is published by UNSW Canberra:
    https://research.unsw.edu.au/projects/bot-iot-dataset

The "HERE" link on that page points at a UNSW SharePoint folder:
    https://unsw-my.sharepoint.com/:f:/g/personal/z5131399_ad_unsw_edu_au/EjlBDf2KODxPgXmqbO3MxxsBBVARCKZxGUG47OiFHb_AnQ

That SharePoint folder requires an authenticated Microsoft/UNSW login, so it
cannot be downloaded automatically from a clean machine.

Automated fallback used here
----------------------------
A public, unauthenticated mirror of the *same* 5% subset on Hugging Face:
    https://huggingface.co/datasets/GoelPriyanka22/BoT_IoT_5percent_merged
It ships the official 5% subset merged into a single CSV (`bot_final.csv`).
Its size (1,033,064,671 bytes ~ 1.03 GB) matches the official description of
the 5% subset ("4 files, approx. 1.07 GB"), and the header/labels match the
Bot-IoT schema exactly (46 columns, `category` with DoS/DDoS/Reconnaissance/
Normal, `attack`, `subcategory`).

Set DRPM_DATASET_URL to any alternate CSV URL to override the mirror.

Usage:
    python scripts/download_dataset.py
    python scripts/download_dataset.py --url <csv-url>
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

import requests

# ----------------------------------------------------------------------------
# Paths (resolved relative to the project root so the script works from cwd)
# ----------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
TARGET_FILE = RAW_DIR / "bot_iot_5percent.csv"

MIRROR_URL = (
    "https://huggingface.co/datasets/GoelPriyanka22/BoT_IoT_5percent_merged"
    "/resolve/main/bot_final.csv"
)
OFFICIAL_PAGE = "https://research.unsw.edu.au/projects/bot-iot-dataset"
OFFICIAL_SHAREPOINT = (
    "https://unsw-my.sharepoint.com/:f:/g/personal/z5131399_ad_unsw_edu_au/"
    "EjlBDf2KODxPgXmqbO3MxxsBBVARCKZxGUG47OiFHb_AnQ"
)

# Size of the mirrored 5% subset (bytes). Used to sanity-check the download.
EXPECTED_BYTES = 1_033_064_671

# Required columns that prove we really downloaded Bot-IoT and not something else.
REQUIRED_COLUMNS = {"pkSeqID", "proto", "saddr", "daddr", "pkts", "bytes",
                    "state", "dur", "seq", "mean", "stddev", "min", "max",
                    "N_IN_Conn_P_SrcIP", "N_IN_Conn_P_DstIP", "srate", "drate",
                    "category"}


def _human(n: float) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


def validate_csv(path: Path) -> None:
    """Check that the downloaded file looks like Bot-IoT before accepting it."""
    with path.open("r", encoding="utf-8", errors="replace") as fh:
        header = fh.readline().strip().split(",")
    cols = set(header)
    missing = REQUIRED_COLUMNS - cols
    if missing:
        raise ValueError(
            f"Downloaded file does not look like Bot-IoT. Missing columns: "
            f"{sorted(missing)}. Header was: {header[:10]}..."
        )
    print(f"[ok] Header verified: {len(header)} columns, Bot-IoT schema.")


def download(url: str, dest: Path, expected_bytes: int | None = None) -> Path:
    """Streaming, resumable download. Never loads the file into memory."""
    dest.parent.mkdir(parents=True, exist_ok=True)

    # Resume support: if a partial file exists, ask the server for the rest.
    existing = dest.stat().st_size if dest.exists() else 0
    headers = {"User-Agent": "Mozilla/5.0 (DRPM-academic-research)"}
    if existing:
        headers["Range"] = f"bytes={existing}-"
        print(f"[info] Resuming from {_human(existing)}")

    with requests.get(url, headers=headers, stream=True, timeout=120) as r:
        r.raise_for_status()
        total = int(r.headers.get("Content-Length", 0)) + existing
        if expected_bytes and total and abs(total - expected_bytes) > 1_048_576:
            print(f"[warn] Expected ~{_human(expected_bytes)}, server reports "
                  f"{_human(total)}")

        mode = "ab" if existing and r.status_code == 206 else "wb"
        if mode == "wb":
            existing = 0

        done = existing
        start = time.time()
        with dest.open(mode) as fh:
            for chunk in r.iter_content(chunk_size=8 * 1024 * 1024):
                if not chunk:
                    continue
                fh.write(chunk)
                done += len(chunk)
                elapsed = max(time.time() - start, 1e-6)
                speed = (done - existing) / elapsed
                if total:
                    pct = 100.0 * done / total
                    print(f"\r[download] {pct:5.1f}%  {_human(done)} / "
                          f"{_human(total)}  ({_human(speed)}/s)   ",
                          end="", flush=True)
                else:
                    print(f"\r[download] {_human(done)}  "
                          f"({_human(speed)}/s)   ", end="", flush=True)
        print()
    return dest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=os.environ.get("DRPM_DATASET_URL",
                                                        MIRROR_URL),
                        help="CSV URL to download (default: verified mirror)")
    parser.add_argument("--force", action="store_true",
                        help="Re-download even if the file already exists")
    args = parser.parse_args()

    if TARGET_FILE.exists() and not args.force:
        size = TARGET_FILE.stat().st_size
        if size >= EXPECTED_BYTES - 1_048_576:
            print(f"[skip] {TARGET_FILE} already exists ({_human(size)}).")
            validate_csv(TARGET_FILE)
            return 0
        print(f"[info] Found a partial download ({_human(size)} of "
              f"~{_human(EXPECTED_BYTES)}); resuming.")

    print("Official source (requires Microsoft login, cannot be automated):")
    print(f"  page       : {OFFICIAL_PAGE}")
    print(f"  sharepoint : {OFFICIAL_SHAREPOINT}")
    print(f"Downloading the verified Bot-IoT 5% subset from:\n  {args.url}\n")

    try:
        download(args.url, TARGET_FILE, EXPECTED_BYTES)
        validate_csv(TARGET_FILE)
    except Exception as exc:  # noqa: BLE001 - we want a friendly failure message
        print(f"\n[error] Download failed: {exc}", file=sys.stderr)
        print("\nManual fallback:", file=sys.stderr)
        print(f"  1. Open {OFFICIAL_PAGE}", file=sys.stderr)
        print("  2. Follow the 'HERE' link and sign in with a Microsoft account "
              "(a free account is accepted for the UNSW folder).", file=sys.stderr)
        print("  3. Download the 5% CSV bundles, merge them, and save the result "
              f"as:\n     {TARGET_FILE}", file=sys.stderr)
        return 1

    print(f"[done] Saved {_human(TARGET_FILE.stat().st_size)} -> {TARGET_FILE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
