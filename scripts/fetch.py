"""
Fetch all Epic of Gilgamesh data from the eBL (Electronic Babylonian Literature) API.

Pulls chapter listings and display data for all versions:
- Standard Babylonian (Tablets I-XII)
- Old Babylonian
- Middle Babylonian
- Neo-Assyrian

Saves raw JSON responses to data/raw/
"""

import json
import time
import sys
from pathlib import Path
from urllib.parse import quote

import requests

BASE_URL = "https://www.ebl.lmu.de/api"
GILGAMESH_PATH = "L/1/4"
RAW_DIR = Path(__file__).parent.parent / "data" / "raw"


def fetch_chapter_listing():
    """Get the full list of chapters for the Epic of Gilgamesh."""
    url = f"{BASE_URL}/texts/{GILGAMESH_PATH}"
    print(f"Fetching chapter listing from {url}")
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    return resp.json()


def fetch_chapter_display(stage: str, name: str):
    """Fetch the display data for a single chapter (includes ATF, translations, manuscripts)."""
    encoded_stage = quote(stage)
    encoded_name = quote(name, safe="")
    url = f"{BASE_URL}/texts/{GILGAMESH_PATH}/chapters/{encoded_stage}/{encoded_name}/display"
    resp = requests.get(url, timeout=60)
    resp.raise_for_status()
    return resp.json()


def safe_filename(stage: str, name: str) -> str:
    """Create a filesystem-safe filename from stage and chapter name."""
    stage_clean = stage.replace(" ", "_").replace("/", "_")
    name_clean = name.replace("/", "_").replace("₁", "1").replace("₂", "2").replace("₃", "3")
    return f"{stage_clean}_{name_clean}.json"


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    # Step 1: Get chapter listing
    listing = fetch_chapter_listing()
    listing_path = RAW_DIR / "chapter_listing.json"

    # Extract chapters from the listing
    chapters = []
    for chapter in listing.get("chapters", []):
        stage = chapter.get("stage", "")
        name = chapter.get("name", "")
        if stage and name:
            chapters.append((stage, name))

    if not chapters:
        print("ERROR: No chapters found in listing. Dumping keys:")
        print(list(listing.keys()))
        sys.exit(1)

    print(f"\nFound {len(chapters)} chapters to fetch:")
    for stage, name in chapters:
        print(f"  {stage} / {name}")

    # Step 2: Fetch each chapter's display data
    print(f"\nFetching display data for {len(chapters)} chapters...")
    success = 0
    failed = []

    for i, (stage, name) in enumerate(chapters):
        filename = safe_filename(stage, name)
        filepath = RAW_DIR / filename

        # Skip if already downloaded
        if filepath.exists():
            print(f"  [{i+1}/{len(chapters)}] SKIP (cached): {stage} / {name}")
            success += 1
            continue

        print(f"  [{i+1}/{len(chapters)}] Fetching: {stage} / {name} ...", end=" ", flush=True)
        try:
            data = fetch_chapter_display(stage, name)
            filepath.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
            print(f"OK ({len(data.get('lines', []))} lines)")
            success += 1
        except requests.RequestException as e:
            print(f"FAILED: {e}")
            failed.append((stage, name, str(e)))

        # Be polite to the API
        time.sleep(1)

    print(f"\nDone: {success} succeeded, {len(failed)} failed")
    if failed:
        print("Failed chapters:")
        for stage, name, err in failed:
            print(f"  {stage} / {name}: {err}")
        sys.exit(1)
    listing_path.write_text(json.dumps(listing, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved chapter listing to {listing_path}")


if __name__ == "__main__":
    main()
