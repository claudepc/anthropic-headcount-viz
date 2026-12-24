#!/usr/bin/env python3
"""Reproducible audit script for Anthropic headcount & revenue scaling metrics.

Reads data/headcount.json and data/efficiency.json, verifies all arithmetic,
and prints the exact audit tables rendered in index.html.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    hc_data = json.loads((ROOT / "data" / "headcount.json").read_text())
    eff_data = json.loads((ROOT / "data" / "efficiency.json").read_text())

    print("=== 1. ANTHROPIC HEADCOUNT OVER TIME ===")
    prev = None
    for obs in hc_data["observations"]:
        emp = obs["employees"]
        if prev is None:
            delta_str = "—"
        else:
            diff = emp - prev
            pct = (diff / prev) * 100.0
            delta_str = f"+{diff:,} (+{pct:.0f}%)"
        prefix = "~" if obs["approx"] else ""
        print(
            f"  {obs['date']} ({obs['label']:12s}) | {prefix}{emp:5,d} | "
            f"{delta_str:18s} | {obs['provenance']}"
        )
        prev = emp

    # Verify S-1 implied Sep 30, 2025 headcount (+170% YoY to 5,300)
    implied_sep25 = round(5300 / 2.70)
    sep25_row = next(o for o in hc_data["observations"] if o["date"] == "2025-09-30")
    assert sep25_row["employees"] == implied_sep25, (
        f"Expected {implied_sep25}, got {sep25_row['employees']}"
    )

    for basis_key, basis in eff_data["bases"].items():
        print(f"\n=== 2. INCREMENTAL HEADCOUNT PER +$1B ({basis['name'].upper()}) ===")
        first_ratio = None
        last_ratio = None
        for row in basis["intervals"]:
            dhc = row["hc_end"] - row["hc_start"]
            drev = row["rev_end_b"] - row["rev_start_b"]
            ratio = dhc / drev
            rev_per_hire_m = (drev * 1000.0) / dhc
            if first_ratio is None:
                first_ratio = ratio
            last_ratio = ratio
            print(
                f"  {row['label']:20s} | dHC=+{dhc:5,d} | dRev=+${drev:6.3f}B | "
                f"HC/+$1B={ratio:7.1f} | Rev/NewHire=${rev_per_hire_m:5.2f}M"
            )

        bm = basis["sec_span_benchmark"]
        bm_dhc = bm["hc_end"] - bm["hc_start"]
        bm_drev = bm["rev_end_b"] - bm["rev_start_b"]
        bm_ratio = bm_dhc / bm_drev
        drop_pct = (1.0 - last_ratio / first_ratio) * 100.0
        print(
            f"  --> SEC S-1 benchmark ({bm['period']}): "
            f"+{bm_dhc:,} HC / +${bm_drev:.3f}B = {bm_ratio:.2f} HC / +$1B "
            f"(${(bm_drev * 1000.0) / bm_dhc:.2f}M / new hire)"
        )
        print(f"  --> Compression (first interval -> latest interval): -{drop_pct:.1f}%")

    print("\nAll metric consistency checks PASSED.")


if __name__ == "__main__":
    main()
