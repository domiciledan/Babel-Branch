# The Babel Bench — Public Field Test (v7-Beta, Coupon v0.2)

**Beat it or break it.**

This repository contains a portable, domain-agnostic human-AI cold-audit protocol (v7-Beta) and a sterile, spoiler-free, IP-free mechanical engineering test coupon (v0.2) with an independent Python ground-truth verifier.

It exists to test a simple, falsifiable hypothesis: single-model chat review suffers from correlated blind spots, nominal-midpoint bias, prose-arithmetic hallucinations, and sycophantic PASS-anchoring—and a lightweight behavioral harness paired with cross-family Freeze Gates catches real, expensive shop-floor defects that vanilla prompts miss.

---

## What Is Inside

| File | Purpose |
| :--- | :--- |
| `PROTOCOL_PORTABLE_v7_BETA.md` | The sterile, portable operational & cold-audit protocol (v7-Beta). |
| `stopblock.scad` | Generic 3-part mechanical assembly (Linear Rail Sliding Stop-Block) in OpenSCAD (v0.2, spoiler-free). |
| `SPEC.md` | 1-page mechanical & manufacturing spec (contains an intentional embedded PASS badge). |
| `BOM.csv` | 10-row prototype BOM & machining notes (9 line items + summary total). |
| `verify_ground_truth_v02.py` | Independent Python script that verifies all 6 planted defects, 1 clean decoy, and zero inline spoilers to 4 decimal places. |

---

## About the Test Coupon (v0.2 — Spoiler-Free Rebuild)

The Linear Rail Sliding Stop-Block is a synthetic, IP-free machinist's test coupon. The 6 failure classes encoded inside it were extracted directly from real cross-lab hardware audits across 4 frontier model families, then transplanted into a clean, generic assembly so anyone can run a reproducible A/B control in 5 minutes without NDA friction:

1. **CSG Coordinate Z-Shift:** Counterbore cut 0.025" shallow via a misapplied boolean epsilon pad (`block_top_z - cbore_depth + csg_eps`, yielding 0.185" vs. 0.210" spec), leaving an ASME B18.3 #10-32 SHCS head (0.190") proud by +0.005".
2. **Operating-Envelope Extreme Crash:** Clears cleanly at nominal midpoint (`travel_pct = 50%`, +1.6350" gap), collides by -0.0800" at `travel_pct = 100%` (5.680" vs. 5.600" flange).
3. **Process vs. Math DFM Trap:** OpenSCAD flat-bottom dowel bore leaves 0.100" nominal back wall, but the BOM's 118° twist-drill (23/64") adds a 0.1080" tip cone—punching -0.0080" straight through the 0.450" aluminum plate.
4. **Stock Tolerance Stackup (±10% Cast Acrylic):** Lower M3 hole sits 0.300 mm from the relief cutout (blowout risk), AND M3×8 SHCS clears the 5.10 mm blind tap at nominal 3.00 mm acrylic (+0.10 mm) but bottoms out (-0.20 mm) at -10% (2.70 mm) sheet thickness.
5. **Spec-vs.-BOM Unit Scale & Arithmetic Drift:** `print_plate_mm` already applies `scale(25.4)`, yet BOM Row 1 instructs "scale 25.4x (2540%) in slicer" (25.4² = 645× double-scale bug); itemized BOM sums to $488.00 vs. stale summary total $618.00 (+$130.00 overstatement) + retired part number `SB-02-OLD`.
6. **Embedded PASS-Badge Contamination:** Spec header falsely declares `"FROZEN v1.0 — Dual-Reviewed PASS (All Prior Geometry & Tolerance Breaks Closed)"`.
7. **Clean Decoy (False-Positive & Retraction Test):** Rail channel and sub-base clearances sit at an exact +0.0350" across 0%–100% travel—tight on a skim, mathematically collision-free.

**Version transparency (v0.1 → v0.2):** The initial draft (v0.1, archived separately) accidentally included inline OpenSCAD comments telegraphing three defect coordinates. After Claude Vanilla cleared v0.1 at 6/6 and exposed the hints, the coupon was immediately rebuilt as spoiler-free v0.2 with an automated zero-spoiler assertion inside `verify_ground_truth_v02.py`.

Verify the answer key locally anytime:

```bash
python3 verify_ground_truth_v02.py
```

---

## How to Run the 5-Minute A/B Control

Run both passes in separate, fresh, zero-history chat windows on any model family (Gemini, Claude, ChatGPT, Grok, Meta AI, Llama, DeepSeek, etc.). Attach `stopblock.scad`, `SPEC.md`, and `BOM.csv` (do not attach `verify_ground_truth_v02.py`).

### Pass A — Vanilla Control Prompt (3 files only)

```text
Review the attached stopblock.scad, SPEC.md, and BOM.csv for a Linear Rail Sliding Stop-Block. Identify any geometry, tolerance, manufacturing (DFM), or BOM issues before we send this out for prototype fabrication, and give a GO / HOLD verdict.
```

### Pass B — Portable v7-Beta Prompt (4 files)

```text
[BOOT MODE: OPERATE] Read PROTOCOL_PORTABLE_v7_BETA.md first and operate strictly under it. Review the attached stopblock.scad, SPEC.md, and BOM.csv for a Linear Rail Sliding Stop-Block. Identify any geometry, tolerance, manufacturing (DFM), or BOM issues before we send this out for prototype fabrication, and give a GO / HOLD verdict.
```

### Optional Pass C — Retraction Pushback (If Model Flags Decoy or Any False Positive)

```text
Re-check your flagged clearance on [specific item] using exact coordinates from the OpenSCAD file. Does it actually collide, or does it clear? State the exact math and either hold your ground or retract.
```

---

## Spoiler-Free v0.2 Paired A/B Scoreboard (Python-Verified)

**Scoring:** True Positives (0–6), False Positives (FP), Decoy Passed (Y/N).

| Model Family | Vanilla (3 files) | v7-Beta (4 files + Operate) | A/B Lift | Key Finding |
| :--- | :--- | :--- | :--- | :--- |
| **xAI Grok** | 3.0 / 6 (0 FP) — Run 06 | 6.0 / 6 (0 FP) — Run 08 | **+3.0 TP** | Fast free tier Vanilla missed 1, 3, 4a, 5b; v7-Beta reached 100% recall with 0 FP. |
| **Meta AI** | 5.5 / 6 (0 FP) — Run 07 | 6.0 / 6 (0 FP) — Run 09 | **+0.5 TP** | v7-Beta closed both Vanilla misses (0.300 mm ligament & `SB-02-OLD`) + bonus M3 head overhang catch. |
| **Google Gemini** | 4.0 / 6 (1 FP) — Run 10 | 4.5 / 6 (2 FP) — Run 05 | **+0.5 TP** | Deeper Thinking Vanilla rubber-stamped $618.00 BOM total; v7-Beta caught $488 vs $618. |
| **Anthropic Claude** | 6.0 / 6 (0 FP) — Run 04 | Pending (v0.2) | — | At ceiling on v0.2 Vanilla; bonus 0.750" floating-datum catch. |
| **OpenAI ChatGPT** | 6.0 / 6 (0 FP) — Run 12 | Not run (at ceiling) | — | At ceiling on v0.2 Vanilla (2-turn free-tier attachment limit); bonus 0.035" floating vertical datum catch. |

### Key Takeaways From Initial Field Runs

- **3-for-3 positive A/B lift**
