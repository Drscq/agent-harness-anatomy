#!/usr/bin/env python3
"""Validate that feature citations refer to registered sources."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    features = json.loads((ROOT / "data" / "harness_features.json").read_text())
    sources = json.loads((ROOT / "data" / "sources.json").read_text())
    known_sources = {source["id"] for source in sources["sources"]}

    missing = []
    for product in features["products"]:
        for dimension_id, feature in product["features"].items():
            for source_id in feature["sources"]:
                if source_id not in known_sources:
                    missing.append((product["id"], dimension_id, source_id))

    if missing:
        for product_id, dimension_id, source_id in missing:
            print(f"missing source: {product_id}.{dimension_id} -> {source_id}")
        raise SystemExit(1)

    print(f"validated {len(known_sources)} registered sources")


if __name__ == "__main__":
    main()
