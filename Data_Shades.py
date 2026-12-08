"""Shade catalog: loaded from CSV and validated at the boundary."""
from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Shade:
    name: str
    hex: str
    finish: str
    opacity: float

    @property
    def rgb(self) -> tuple[int, int, int]:
        h = self.hex.lstrip("#")
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)

    @property
    def bgr(self) -> tuple[int, int, int]:
        r, g, b = self.rgb
        return b, g, r


def _validate(row: dict, line: int) -> Shade:
    hex_ = row["hex"].strip()
    if len(hex_) != 7 or not hex_.startswith("#"):
        raise ValueError(f"shades.csv line {line}: bad hex {hex_!r}")
    int(hex_[1:], 16)  # raises ValueError if not hex
    opacity = float(row["opacity"])
    if not 0.0 <= opacity <= 1.0:
        raise ValueError(f"shades.csv line {line}: opacity {opacity} outside [0, 1]")
    return Shade(row["name"].strip(), hex_, row["finish"].strip(), opacity)


def load_shades(path: Path) -> list[Shade]:
    with open(path, newline="", encoding="utf-8") as f:
        shades = [_validate(r, i) for i, r in enumerate(csv.DictReader(f), start=2)]
    if not shades:
        raise ValueError(f"No shades found in {path}")
    return shades
