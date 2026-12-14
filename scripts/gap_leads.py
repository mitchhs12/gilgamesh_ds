"""Verify a compact offline extract of the April reading list from public eBL records."""

import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import quote

if __package__:
    from . import report, witnesses
else:
    import report
    import witnesses


LEADS = report.FRAGMENTS_DIR.parent / "gaps" / "leads.json"
LEADS_HASH = "37e57cde00c0c0e85b6f906cc33a099e01ad3ebfea1afd4179ee6e63dabaed4c"
ENSEMBLE = report.FRAGMENTS_DIR / "ensemble.json"


def lead_ids():
    """Sort by identifier so the extract carries no ensemble ranking."""
    ids = sorted(r["fragment_id"] for r in json.loads(ENSEMBLE.read_bytes())
                 if report.disposition(r) == "Shortlisted"
                 and r["fragment_id"] not in report.ALTERNATIVE_READINGS)
    if len(ids) != 17 or len(set(ids)) != len(ids):
        raise ValueError("Expected 17 distinct April leads")
    return ids


def _number(line):
    n = line.get("lineNumber") or {}
    if (n.get("type") == "LineNumber" and type(n.get("number")) is int
            and isinstance(n.get("hasPrime"), bool)
            and not n.get("suffixModifier") and not n.get("prefixModifier")):
        return n["number"], n["hasPrime"]
    return None


def runs(lines):
    """Keep numbered lines in order, even when no unflagged sign survives."""
    result = []
    surface = column = ""
    previous = None
    for line in lines:
        kind = line["type"]
        if kind in ("ParallelFragment", "ParallelLiterature", "NoteLine"):
            continue
        if kind != "TextLine":
            # Rulings, blanks, damaged stretches and unknown structural
            # records end a run even when the next line number continues.
            previous = None
            if kind == "SurfaceAtLine":
                surface, column = line["displayValue"], ""
            elif kind == "ColumnAtLine":
                column = line["displayValue"]
            continue

        number = _number(line)
        if previous is None or number != (previous[0] + 1, previous[1]):
            result.append([])
        label = " ".join(filter(None, (surface, column, line["prefix"].rstrip("."))))
        result[-1].append({"label": label, "tokens": list(witnesses._tokens(line["content"]))})
        previous = number
    return result


def _brief(text, limit):
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + "…"


def _record(fid, data):
    if witnesses._identity(data)[0] != fid:
        raise ValueError(f"Incorrect museum number in gap_{fid}.json")
    script = data["script"]
    modifier = script.get("periodModifier")
    period = (modifier + " " if modifier and modifier != "None" else "") + script["period"]
    genres = []
    for item in data["genres"]:
        path = " / ".join(c.title() if c.isupper() else c for c in item["category"])
        genres.append(path + (" (?)" if item["uncertain"] else ""))
    dimensions = []
    for name in ("width", "length", "thickness"):
        measurement = data.get(name) or {}
        if measurement.get("value") is not None:
            dimensions.append(f"{name.capitalize()} {measurement['value']}")
    return {
        "id": fid, "runs": runs(data["text"]["lines"]),
        # Catalogue context for subsequent human inspection only.
        "period": period + (" (?)" if script["uncertain"] else ""),
        "genres": genres, "description": _brief(data["description"], 140),
        "notes": _brief(data["notes"]["text"], 72),
        "dimensions": " · ".join(dimensions) or "Not recorded",
        "source": "https://www.ebl.lmu.de/library/" + quote(fid, safe=","),
        "has_photo": data["hasPhoto"] is True,
    }


def prepare(directory):
    hashes, records = {}, []
    for fid in lead_ids():
        raw = (directory / f"gap_{fid}.json").read_bytes()
        hashes[fid] = hashlib.sha256(raw).hexdigest()
        records.append(_record(fid, json.loads(raw)))
    return {"version": 1, "ensemble_sha256": hashlib.sha256(ENSEMBLE.read_bytes()).hexdigest(),
            "source_sha256": hashes, "records": records}


def _archive():
    raw = LEADS.read_bytes()
    if hashlib.sha256(raw).hexdigest() != LEADS_HASH:
        raise ValueError("Frozen lead extract has changed")
    archive = json.loads(raw)
    if (archive["ensemble_sha256"] != hashlib.sha256(ENSEMBLE.read_bytes()).hexdigest()
            or [r["id"] for r in archive["records"]] != lead_ids()):
        raise ValueError("Lead extract differs from the April reading list")
    return archive


def load():
    """Load verified readings offline. Only the token sequences belong in scorers."""
    return _archive()["records"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Directory containing gap_<museum number>.json files")
    parser.add_argument("--write", type=Path, help="Create a separate extract for review")
    args = parser.parse_args()
    data = prepare(args.directory)
    if args.write:
        args.write.parent.mkdir(parents=True, exist_ok=True)
        with args.write.open("x", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
    elif data != _archive():
        raise ValueError("Source files or extracted readings differ from the frozen study")
    print(f"Verified {len(data['records'])} lead records")


if __name__ == "__main__":
    main()
