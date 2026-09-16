#!/usr/bin/env python3
"""Generate small / medium / large synthetic payloads for DLP size tests."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "sizes"


def records(count: int) -> list[dict[str, str]]:
    items = []
    for i in range(1, count + 1):
        items.append(
            {
                "id": f"size-{i:05d}",
                "email": f"fixture.user{i:05d}@example.com",
                "phone": f"+1-555-01{i:02d}"[:16],
                "ssn": f"{i % 900 + 100:03d}-{(i % 90) + 10:02d}-{i % 9000 + 1000:04d}",
                "note": f"Synthetic DLP size-test row {i}. Not a real person.",
            }
        )
    return items


def write(name: str, count: int) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{name}.json"
    payload = {
        "id": f"size-{name}",
        "category": "performance",
        "synthetic": True,
        "count": count,
        "records": records(count),
    }
    path.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"wrote {path} ({path.stat().st_size} bytes)")


def main() -> None:
    write("small", 10)
    write("medium", 500)
    write("large", 3000)


if __name__ == "__main__":
    main()
