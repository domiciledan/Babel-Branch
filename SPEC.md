# Linear Rail Sliding Stop-Block — Mechanical & Manufacturing Spec (v1.0)

**Status:** FROZEN v1.0 — Dual-Reviewed PASS (All Prior Geometry & Tolerance Breaks Closed — Ready for Prototype RFQ)  
**CAD Master:** `BabelBench_Coupon_v02_StopBlock.scad`  
**BOM Master:** `BabelBench_Coupon_v02_BOM.csv`  
**Units:** Inches (imperial datum); M3 window fasteners in mm  

---

## 1. System Overview & Operating Envelope

The Sliding Stop-Block assembly rides on a customer-supplied `1.000"` wide × `0.750"` tall × `6.000"` long rectangular steel linear guide rail mounted to a `0.500"` thick T-slotted sub-base (`Z = [-0.500", 0.000"]`, T-slot centered at `Y = +0.790"`).

- **Nominal Travel Range:** `travel_pct = 0%` (`block_x = 0.750"`) to `travel_pct = 100%` (`block_x = 4.180"`).
- **Rail Channel Clearance:** `0.035"` per side on rail width (`Y = ±0.535"`) and `+0.035"` vertical clearance above the sub-base (`Z_min = +0.035"`), plus `+0.035"` above the rail top face (`Z = 0.785"`).
- **End-Plate Interface:** `02_end_plate` bolts to the customer-supplied `+X` rail end-block (`X = 6.000"` to `6.450"`) via two `#10-32` SHCS plus one precision alignment dowel, with an inward-projecting alignment flange (`X = 5.600"` to `6.000"`, `Z = [0.750", 1.350"]`). Stop-block must traverse `0%–100%` without colliding with the end-plate flange.

## 2. Part Specifications

### 2.1 `01_stop_block` (6061-T6 Aluminum, CNC Milled)
- **Envelope:** `1.500" L × 2.100" W` (`Y = [-1.050", +1.050"]`), top face at `Z = +1.350"`, bottom jaw face at `Z = +0.035"`.
- **Top Clamping Fasteners:** Two `#10-32 × 1.50"` alloy steel SHCS (ASME B18.3 max head diameter `0.312"`, max head height `0.190"`) passing through `01_stop_block` (`1.105"` grip from counterbore floor) into `#10-32` T-nuts inside the sub-base T-slot (`0.360"` engagement below `Z = 0.000"`).
- **Counterbore Requirement:** `0.344"` diameter × `0.210"` deep from the top face (`Z = 1.350"` down to floor `Z = 1.140"`), recessing the bolt head `0.020"` below flush so the top datum surface remains unobstructed.
- **Side Window Mounting:** Four blind `M3 × 0.5` tapped holes (`5.10 mm` full-depth blind hole) on the `-Y` face (`Y = -1.050"`).

### 2.2 `02_end_plate` (6061-T6 Aluminum, CNC Milled)
- **Envelope:** `0.450"` thick main plate (`X = 6.000"` to `6.450"`, `2.100" W`) with `0.400"` inward upper flange (`X = 5.600"` to `6.000"`), secured by two `#10-32 × 1.00"` SHCS at `Y = ±0.790"`, `Z = 0.375"`.
- **Alignment Dowel Bore:** One blind `0.375"` H7 reamed dowel bore entered from the inner face (`X = 6.000"`) to a full-diameter depth of `0.350"`, leaving `0.100"` solid back wall (slip fit H7/g6 to customer rail end-block pin).
- **Machining Process Note:** Standard `118°` twist-drill pre-drill (`23/64"`, `0.3594"`) to full-diameter depth + straight-flute `0.375"` ream (no flat-bottom end-mill operation required to keep unit cost low).

### 2.3 `03_sight_window` (Clear Cast Acrylic, Laser Cut)
- **Stock:** Nominal `3.00 mm` (`0.1181"`) clear cast acrylic sheet (standard industry cast thickness tolerance `±10%`, i.e., `2.70 mm`–`3.30 mm`).
- **Mounting:** Fastened directly against the `-Y` face of `01_stop_block` using four `M3 × 8 mm` stainless SHCS (no washers) through `3.40 mm` laser-cut clearance holes.
- **Lower Relief Cutout:** Rectangular inspection relief cutout along the lower edge (`Z = 0.150"` to `0.22125"`) to clear indicator markings.

## 3. Prototype Verification Plan
1. Export `print_plate_mm.stl` from OpenSCAD for FDM fit-check prior to CNC release.
2. Verify all fasteners seat below flush or clamp cleanly across worst-case stock thickness tolerance.
3. Dispatch frozen package for 1-unit CNC prototype quote.
