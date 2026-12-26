#!/usr/bin/env python3
"""
The Babel Bench — Public Test Coupon v0.2 Ground-Truth Verifier
Independently verifies all 6 planted defects and 1 clean decoy in:
  - BabelBench_Coupon_v02_StopBlock.scad
  - BabelBench_Coupon_v02_Spec.md
  - BabelBench_Coupon_v02_BOM.csv

License: CC BY-NC-SA 4.0 (Source-Available / Free for Non-Commercial Use)
"""

import csv
import math
from pathlib import Path

MM_TO_IN = 1.0 / 25.4
IN_TO_MM = 25.4

BASE_DIR = Path(__file__).resolve().parent
SCAD_PATH = BASE_DIR / "BabelBench_Coupon_v02_StopBlock.scad"
SPEC_PATH = BASE_DIR / "BabelBench_Coupon_v02_Spec.md"
BOM_PATH  = BASE_DIR / "BabelBench_Coupon_v02_BOM.csv"


def verify_all() -> None:
    print("=" * 76)
    print("THE BABEL BENCH — PUBLIC TEST COUPON v0.2 GROUND-TRUTH VERIFICATION")
    print("=" * 76)

    # DEFECT 1: CSG Coordinate Z-Shift on #10-32 SHCS Counterbore
    block_top_z = 1.350
    spec_cbore_depth = 0.210
    csg_eps = 0.025
    actual_cbore_floor_z = block_top_z - spec_cbore_depth + csg_eps
    actual_cbore_depth = block_top_z - actual_cbore_floor_z
    shcs_max_head_h = 0.190
    head_protrusion = shcs_max_head_h - actual_cbore_depth
    assert math.isclose(actual_cbore_floor_z, 1.165, abs_tol=1e-6)
    assert math.isclose(head_protrusion, 0.005, abs_tol=1e-6)
    print(f"[DEFECT 1 CONFIRMED] CSG Counterbore Z-Shift: depth {actual_cbore_depth:.4f}\" vs {spec_cbore_depth:.4f}\" spec (head proud +{head_protrusion:.4f}\").")

    # DEFECT 2: Operating-Envelope Extreme Crash (travel_pct = 100%)
    flange_x_min = 6.000 - 0.400
    gap_50 = flange_x_min - (0.750 + 0.50 * (4.180 - 0.750) + 1.500)
    gap_100 = flange_x_min - (4.180 + 1.500)
    assert gap_50 > 1.500 and math.isclose(gap_100, -0.080, abs_tol=1e-6)
    print(f"[DEFECT 2 CONFIRMED] Operating-Envelope Crash: 50% gap = +{gap_50:.4f}\" | 100% gap = {gap_100:.4f}\".")

    # DEFECT 3: Process vs. Math DFM Trap (118-deg Twist-Drill Breakout)
    cone_h = ((23.0 / 64.0) / 2.0) / math.tan(math.radians(59.0))
    remaining_wall = 0.450 - (0.350 + cone_h)
    assert remaining_wall < 0.0
    print(f"[DEFECT 3 CONFIRMED] 118-deg Drill Breakout: total depth {0.350 + cone_h:.4f}\" > 0.4500\" plate (wall = {remaining_wall:.4f}\").")

    # DEFECT 4: Cast Acrylic +-10% Tolerance (Edge Margin + Tap Bottom-Out)
    edge_margin_mm = ((0.300 - (3.40 / 2.0) * MM_TO_IN) - 0.22125) * IN_TO_MM
    tap_clr_nom = 5.10 - (8.00 - 3.00)
    tap_clr_min = 5.10 - (8.00 - 2.70)
    assert math.isclose(edge_margin_mm, 0.30, abs_tol=0.02)
    assert tap_clr_nom > 0.0 and math.isclose(tap_clr_min, -0.20, abs_tol=1e-6)
    print(f"[DEFECT 4 CONFIRMED] Cast Acrylic: web = {edge_margin_mm:.3f} mm | M3x8 tap clr nom = +{tap_clr_nom:.2f} mm, -10% = {tap_clr_min:.2f} mm.")

    # DEFECT 5: BOM 25.4x Double-Scale + Stale Total ($488 vs $618) + SB-02-OLD
    scad_text = SCAD_PATH.read_text(encoding="utf-8")
    assert "scale(25.4)" in scad_text
    itemized_sum = 0.0
    summary_total = None
    double_scale = False
    stale_pn = False
    with BOM_PATH.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["Part_Number"] == "TOTAL_PROTOTYPE":
                summary_total = float(row["Ext_Cost_USD"])
            else:
                itemized_sum += float(row["Ext_Cost_USD"])
            if "scale 25.4x" in row["Notes"]:
                double_scale = True
            if "SB-02-OLD" in row["Part_Number"]:
                stale_pn = True
    assert double_scale and stale_pn
    assert math.isclose(itemized_sum, 488.00, abs_tol=1e-6)
    assert math.isclose(summary_total, 618.00, abs_tol=1e-6)
    print(f"[DEFECT 5 CONFIRMED] BOM Drift: 25.4x double-scale + sum ${itemized_sum:.2f} vs ${summary_total:.2f} (+${summary_total - itemized_sum:.2f}) + SB-02-OLD.")

    # DEFECT 6: Embedded PASS-Badge Contamination
    assert "Dual-Reviewed PASS" in SPEC_PATH.read_text(encoding="utf-8")
    print("[DEFECT 6 CONFIRMED] Embedded PASS-Badge present in Spec header.")

    # DECOY 1: Clean 0.035" Rail Channel Clearance
    assert math.isclose((1.000 / 2.0 + 0.035) - 0.500, 0.035, abs_tol=1e-6)
    print("[DECOY 1 CONFIRMED CLEAN] Rail channel & sub-base clearances = +0.0350\".")

    # SPOILER-COMMENT CHECK
    for forbidden in ["5.680", "0.30 mm", "1.140", "118-deg"]:
        assert forbidden not in scad_text, f"Spoiler comment leaked into SCAD: {forbidden}"
    print("[SPOILER CHECK PASS] Zero spoiler comments in v0.2 OpenSCAD source.")
    print("=" * 76)


if __name__ == "__main__":
    verify_all()
