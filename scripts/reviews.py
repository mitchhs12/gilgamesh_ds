"""Compare two offline review exports without revealing readings or notes."""

import re


def _labels(export, study, ids):
    if not isinstance(export, dict) or export.get("study") != study:
        raise ValueError("Review export does not match this study")
    if set(export) != {"study", "reviews"} or not isinstance(export["reviews"], list):
        raise ValueError("Invalid review export")
    labels = {}
    for row in export["reviews"]:
        if not isinstance(row, dict) or set(row) != {"id", "label", "note"}:
            raise ValueError("Invalid review fields")
        key = row["id"]
        if not isinstance(key, str) or key not in ids or key in labels:
            raise ValueError("Unknown or duplicate review ID")
        if row["label"] not in ("gilgamesh", "other", "uncertain") or not isinstance(row["note"], str):
            raise ValueError("Invalid review label or note")
        labels[key] = row["label"]
    return labels


def compare(packet: dict, first: dict, second: dict) -> str:
    """Measure three-way agreement on shared answers. Flag uncertainty even in partial files."""
    if not isinstance(packet, dict) or not isinstance(packet.get("study"), str):
        raise ValueError("Invalid study packet")
    study = packet["study"]
    if not re.fullmatch(r"[0-9a-fA-F]{16}", study) or not isinstance(packet.get("items"), list):
        raise ValueError("Invalid study packet")
    ids = set()
    for item in packet["items"]:
        key = item.get("id") if isinstance(item, dict) else None
        if not isinstance(key, str) or not key.strip() or not key.isprintable() or "`" in key or key in ids:
            raise ValueError("Invalid or duplicate packet ID")
        tokens = item.get("tokens")
        if not isinstance(tokens, list) or not all(isinstance(t, str) for t in tokens) or not any(tokens):
            raise ValueError("Invalid packet reading")
        ids.add(key)
    if not ids:
        raise ValueError("Empty study packet")

    a, b = _labels(first, study, ids), _labels(second, study, ids)
    shared = a.keys() & b.keys()
    conflicts = {k for k in shared if a[k] != b[k]}
    uncertain = {k for k in ids if "uncertain" in (a.get(k), b.get(k))}
    n = len(shared)
    same = n - len(conflicts)
    agreement = f"{same}/{n} ({same/n:.1%})" if n else "unavailable"

    def listing(keys):
        return ", ".join(f"`{k}`" for k in sorted(keys)) or "None"

    lines = [
        "# Independent manuscript reviews", "", f"Study `{study}` · {len(ids)} readings", "",
        "| Reviewer | Answered | Missing | Uncertain |", "|---|---:|---:|---:|",
    ]
    for reviewer, labels in enumerate((a, b), 1):
        count = sum(label == "uncertain" for label in labels.values())
        lines.append(f"| {reviewer} | {len(labels)} | {len(ids) - len(labels)} | {count} |")
    return "\n".join(lines + [
        "", f"Both reviewers answered **{n}** readings. Exact agreement was **{agreement}**. "
        "Matching uncertain answers count as agreement. Agreement alone cannot establish an attribution.",
        "", "## Adjudication", "",
        f"- **Different answers ({len(conflicts)})** {listing(conflicts)}",
        f"- **Either reviewer uncertain ({len(uncertain)})** {listing(uncertain)}", "",
    ])
