"""Fetch eBL records once. Cache only JSON, rebuilding models with the installed matcher."""

import json
import logging
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from pathlib import Path
from urllib.parse import quote

import requests
from ebl_ngrams import API_URL, ChapterCorpus, FragmentCorpus, FragmentModel

CACHE_DIR = Path(__file__).resolve().parents[1] / "data" / "cache"


def cached_json(endpoint: str, filename: str, expected_type: type, required_fields=()):
    """Do not turn a failed request into an empty record or a negative match."""
    path = CACHE_DIR / filename
    cached = path.exists()
    if cached:
        data = json.loads(path.read_text(encoding="utf-8"))
    else:
        response = requests.get(API_URL + endpoint, timeout=(10, 120))
        response.raise_for_status()
        data = response.json()
    if not isinstance(data, expected_type) or not data:
        raise ValueError(f"Invalid eBL response for {endpoint}")
    if required_fields and not any(field in data for field in required_fields):
        raise ValueError(f"Missing eBL fields for {endpoint}")
    if not cached:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        tmp.replace(path)
    return data


@cache
def chapters() -> ChapterCorpus:
    """Shared between the 12-tablet search and the full-corpus ranking passes."""
    return ChapterCorpus(cached_json("corpus/all-signs", "chapter_corpus.json", list))


def fragments() -> FragmentCorpus:
    return FragmentCorpus(cached_json("fragments/all-signs", "fragment_corpus.json", list))


def fragment_links(fragment_id: str) -> dict:
    name = quote(fragment_id, safe="")
    return cached_json(
        f"fragments/{name}/corpus", f"links/{name}.json", dict,
        ("manuscriptAttestations", "uncertainFragmentAttestations"),
    )


def fragment_data(fragment_id: str) -> dict:
    name = quote(fragment_id, safe="")
    return cached_json(f"fragments/{name}", f"fragments/{name}.json", dict, ("signs",))


def fragment(fragment_id: str) -> tuple[FragmentModel, dict]:
    """Use a single record for both matching and descriptive metadata."""
    data = fragment_data(fragment_id)
    return FragmentModel(fragment_id, data["signs"]), data


def load_selected(selected: list[dict], *, skip_unavailable: bool = False) -> list:
    """Load a fixed shortlist in rank order, without replacing unavailable entries."""
    def load_one(candidate):
        fid = candidate["fragment_id"]
        try:
            model, data = fragment(fid)
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response is not None else None
            if not skip_unavailable or status not in (403, 404):
                raise
            logging.getLogger(__name__).warning("Skipping unavailable fragment %s (HTTP %d)", fid, status)
            return None
        return candidate, model, data

    with ThreadPoolExecutor(max_workers=4) as executor:
        records = [record for record in executor.map(load_one, selected) if record is not None]
    if selected and not records:
        raise RuntimeError("All selected fragments were unavailable. No results were written.")
    return records
