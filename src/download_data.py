from __future__ import annotations
import argparse
from pathlib import Path
import requests

NAB_NYC_TAXI_URL = "https://raw.githubusercontent.com/numenta/NAB/master/data/realKnownCause/nyc_taxi.csv"
OPSD_GERMANY_DAILY_URL = "https://raw.githubusercontent.com/jenfly/opsd/master/opsd_germany_daily.csv"

def download(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(url, stream=True, timeout=60)
    r.raise_for_status()
    total = int(r.headers.get("content-length", 0))
    downloaded = 0
    with open(dest, "wb") as f:
        for chunk in r.iter_content(chunk_size=1 << 15):
            if chunk:
                f.write(chunk)
                downloaded += len(chunk)
    if total and downloaded < total:
        raise RuntimeError(f"Download incomplete for {url} ({downloaded}/{total} bytes).")

def main():
    ap = argparse.ArgumentParser(description="Download small sample files for the OmniArena mini-project.")
    ap.add_argument("--data_dir", type=str, default=str(Path(__file__).resolve().parents[1] / "data"))
    args = ap.parse_args()
    data_dir = Path(args.data_dir)

    nab_path = data_dir / "nab" / "nyc_taxi.csv"
    opsd_path = data_dir / "opsd" / "opsd_germany_daily.csv"

    print(f"Downloading NAB sample -> {nab_path}")
    download(NAB_NYC_TAXI_URL, nab_path)

    print(f"Downloading OPSD sample -> {opsd_path}")
    download(OPSD_GERMANY_DAILY_URL, opsd_path)

    print("Done.")

if __name__ == "__main__":
    main()
