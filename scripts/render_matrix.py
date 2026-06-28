#!/usr/bin/env python3
"""Render the public feature matrix from structured JSON data."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FEATURES_PATH = ROOT / "data" / "harness_features.json"
OUTPUT_PATH = ROOT / "docs" / "generated" / "matrix.md"


def source_refs(source_ids: list[str]) -> str:
    return ", ".join(f"`{source_id}`" for source_id in source_ids)


def main() -> None:
    data = json.loads(FEATURES_PATH.read_text(encoding="utf-8"))
    dimensions = data["dimensions"]
    products = data["products"]

    lines = [
        "# Feature Comparison Matrix",
        "",
        "Generated from `data/harness_features.json`.",
        "",
        "| Dimension | Claude Code | OpenAI Codex | Cursor |",
        "| --- | --- | --- | --- |",
    ]

    product_by_id = {product["id"]: product for product in products}
    ordered_ids = ["claude-code", "codex", "cursor"]

    for dimension in dimensions:
        cells = [dimension["label"]]
        for product_id in ordered_ids:
            feature = product_by_id[product_id]["features"][dimension["id"]]
            cells.append(f"**{feature['rating']}**<br>{feature['evidence']}")
        lines.append("| " + " | ".join(cells) + " |")

    lines.extend(["", "## Source Map", ""])
    for product in products:
        lines.append(f"### {product['name']}")
        for dimension in dimensions:
            feature = product["features"][dimension["id"]]
            lines.append(
                f"- **{dimension['label']}**: {source_refs(feature['sources'])}"
            )
        lines.append("")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
