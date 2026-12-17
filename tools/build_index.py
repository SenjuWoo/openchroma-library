"""Rebuilds index.json from the effect files in effects/ (sizes and SHA-256 included).

Usage: python tools/build_index.py
"""
import hashlib
import json
import pathlib
import datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
NEEDS = {"screen": "screen", "ripple": "keys", "reactive": "keys", "audio": "audio"}


def needs(effect):
    found = set()
    for layer in effect["effect"]["layers"]:
        kind = layer["source"]["kind"]
        if kind in NEEDS:
            found.add(NEEDS[kind])
        drive = layer.get("drive", {}).get("input")
        if drive in ("level", "bass", "mid", "treble", "beat"):
            found.add("audio")
        elif drive == "keys":
            found.add("keys")
    return sorted(found)


items = []
for path in sorted((ROOT / "effects").glob("*.ocfx.json")):
    data = path.read_bytes()
    effect = json.loads(data)
    items.append({
        "id": effect["id"],
        "name": effect["name"],
        "author": effect.get("author", ""),
        "description": effect.get("description", ""),
        "tags": effect.get("tags", []),
        "revision": effect.get("revision", 1),
        "format_version": effect["version"],
        "path": f"effects/{path.name}",
        "sha256": hashlib.sha256(data).hexdigest(),
        "size": len(data),
        "needs": needs(effect),
    })

index = {
    "format": "openchroma.index",
    "version": 1,
    "name": "OpenChroma community library",
    "updated": datetime.date.today().isoformat(),
    "submit_url": "https://github.com/SenjuWoo/openchroma-library/issues/new",
    "items": items,
}
(ROOT / "index.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8", newline="\n")
print(f"{len(items)} effects")
