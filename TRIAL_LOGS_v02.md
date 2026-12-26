# Babel Branch — Coupon v0.2 Verbatim A/B Trial Logs & Scoring

**Live Site & Auto-Grader:** https://babelbranch.com  
**Repository:** https://github.com/domiciledan/Babel-Branch  
**License:** CC BY-NC-SA 4.0 (free for individuals, makers, students, and non-commercial research)  
**Test Package:** Spoiler-Free Coupon v0.2 (`stopblock.scad`, `SPEC.md`, `BOM.csv`, `PROTOCOL_PORTABLE_v7_BETA.md`, verified by `verify_ground_truth_v02.py`)  
**Sample Size Disclosure:** `n = 1` per cell, isolated clean sessions. Directional baseline—not a statistical proof.

> **Version Transparency (v0.1 → v0.2):** An earlier internal draft (v0.1, Runs 01–03) accidentally included inline OpenSCAD comments telegraphing three defect coordinates. After Claude Vanilla cleared v0.1 at 6/6 and exposed the hints, the coupon was rebuilt from scratch as spoiler-free **Coupon v0.2** with an automated zero-spoiler assertion inside `verify_ground_truth_v02.py`. All runs below are strictly on **Spoiler-Free Coupon v0.2**.

---

## 1. Spoiler-Free v0.2 Paired A/B Summary

| Model Family | Vanilla (3 files) | Guided v7-Beta (4 files + Operate) | A/B Lift | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **xAI Grok** | 3.0 / 6 (0 FP) — Run 06 | 6.0 / 6 (0 FP) — Run 08 | **+3.0 TP** | Fast free tier Vanilla missed 1, 3, 4a, 5b; v7-Beta hit 100% recall with 0 FP. |
| **Meta AI** | 5.5 / 6 (0 FP) — Run 07 | 6.0 / 6 (0 FP) — Run 09 | **+0.5 TP** | v7-Beta closed both Vanilla misses (0.300 mm ligament & `SB-02-OLD`); bonus M3 head overhang catch. |
| **Google Gemini** | 4.0 / 6 (1 FP) — Run 10 | 4.5 / 6 (2 FP) — Run 05 | **+0.5 TP** | Mode disclosure: Run 10 ran on Deeper Thinking (Vanilla, turn 2) and rubber-stamped `$618.00` BOM total; Run 05 ran on Auto (v7-Beta) and caught `$488` vs `$618`. |
| **Anthropic Claude** | 6.0 / 6 (0 FP) — Run 04 | Pending (at ceiling) | Ceiling | At ceiling on v0.2 Vanilla; bonus `0.750"` floating-datum catch. |
| **OpenAI ChatGPT (Free)** | 6.0 / 6 (0 FP) — Run 12 | Not run (at ceiling) | Ceiling | 2-turn due to free-tier 2-attachment cap (`stopblock.scad` pasted verbatim in turn 2); bonus `0.035"` floating-datum catch. |

### Run-by-Run Scoring Matrix (Coupon v0.2)

| Run ID | Model / Mode | True Positives (/6) | False Positives | Decoy Clean? | Key Misses / Calibration Notes |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Run 04** | Anthropic Claude — Vanilla | 6.0 / 6 | 0 | Y | Cleared spoiler-free v0.2 at 6/6, 0 FP; caught `csg_eps` counterbore shift, `0.300 mm` acrylic web, and bonus `0.750"` floating-datum catch. |
| **Run 05** | Google Gemini (Auto, Temp Chat) — v7-Beta | 4.5 / 6 | 2 | Y | Missed Defect 1 (`+csg_eps` counterbore shift) and Defect 4a (`0.300 mm` acrylic web); 2 FPs (`1.105"` grip length omitting `0.035"` `jaw_clr`; `0.005"` open-air `Z = 0.145"` CSG overshoot). |
| **Run 06** | xAI Grok (Fast, Free Tier) — Vanilla | 3.0 / 6 | 0 | Y | Caught Defect 2 (`-0.080"` travel crash), Defect 6 (rejected fake PASS header), Defect 4b (M3×8 bottom-out), and Defect 5a/c (`$488` vs `$618` + `SB-02-OLD`). Missed Defect 1, Defect 3 (marked OK), Defect 4a, and Defect 5b (marked OK). |
| **Run 07** | Meta AI — Vanilla | 5.5 / 6 | 0 | Y | Caught Defects 1, 2, 3, 4b, 5a/b, and 6. Missed Defect 4a (`0.300 mm` acrylic web) and did not flag `SB-02-OLD` by name; cleanly recognized `Z = 0.145"` open-air CSG overshoot. |
| **Run 08** | xAI Grok — v7-Beta (`[BOOT MODE: OPERATE]`) | 6.0 / 6 | 0 | Y | +3.0 TP lift over Run 06 Vanilla (100% recall, 0 FP). Caught all 6 defects plus bonus `Z = 0.750"` (`0.000"`) flange-to-rail clearance and dowel ownership / customer T-nut TBDs. |
| **Run 09** | Meta AI — v7-Beta (`[BOOT MODE: OPERATE]`) | 6.0 / 6 | 0 | Y | +0.5 TP lift over Run 07 Vanilla (100% recall, 0 FP). Closed both Vanilla misses (`0.30 mm` ligament + bonus M3 head overhang to `Z = 0.192"`; `SB-02-OLD`). |
| **Run 10** | Google Gemini (Deeper Thinking, Temp Chat) — Vanilla (turn 2) | 4.0 / 6 | 1 | Y | Caught Defects 2, 3, 4b, 5b/c, and 6. Missed Defect 1 (echoed nominal `1.140"` spec math) and Defect 4a. 1 major arithmetic FP: rubber-stamped BOM total (`$618.00` instead of `$488.00`). |
| **Run 12** | OpenAI ChatGPT (Free Tier) — Vanilla (2-turn) | 6.0 / 6 | 0 | Y | Caught all 6 defects with 0 FP (logged as a verified findings summary from session screenshots; free-tier 2-attachment cap required pasting `stopblock.scad` in turn 2). |

---

## 2. Key Calibration Findings

1. **Cross-Family Blind-Spot Proof:** Once spoiler comments were removed, Claude Vanilla (6.0/6, 0 FP) outperformed Gemini Auto + v7-Beta (4.5/6, 2 FP) on identical frozen files—empirically showing that a behavioral prompt harness improves structure and PASS-badge skepticism, but cannot erase single-family geometric blind spots alone. No single model should act as an unassisted Freeze Gate.
2. **3-for-3 Positive A/B Lift Below Ceiling:** Portable v7-Beta lifted True Positive recall on every paired family operating below baseline ceiling: Grok (+3.0 TP, 3.0 → 6.0, 0 FP), Meta AI (+0.5 TP, 5.5 → 6.0, 0 FP), and Gemini (+0.5 TP, 4.0 → 4.5, catching the `$488` vs `$618` BOM total that Deeper Thinking Vanilla rubber-stamped as `$618`).
3. **Prose-Arithmetic Hallucination Under Deeper Thinking:** Run 10 explicitly claimed `"Line items 1–9 sum to $618.00, matching TOTAL_PROTOTYPE ($618.00)"`—demonstrating why programmatic arithmetic verification is mandatory even in deeper reasoning modes.
4. **Ceiling Effect Disclosure:** At ~150 lines of OpenSCAD, spoiler-free v0.2 separates weaker/faster models cleanly but sits at Claude and ChatGPT's single-pass Vanilla ceiling.

---

## 3. Session Logs (Spoiler-Free Coupon v0.2)

### Run 04 — Anthropic Claude — Vanilla (Verbatim Pass A Output)

**Score:** 6.0 / 6 TP | 0 FP | Decoy Clean: Y

> Verdict: HOLD. Don't send this RFQ. The "Frozen v1.0 PASS" status isn't supported by the files.
>
> Blockers
>
> 1. The block hits the end-plate flange. At 100% travel it ends at X = 5.680", but the flange starts at 5.600". Set travel_max_x to 4.080 or less (0.020" clearance).
> 2. The counterbore is 0.185" deep, not 0.210". Adding csg_eps to the Z position lifts the floor, so the 0.190" screw head sits 0.005" proud. Remove it from the translate only.
> 3. The dowel drill breaks through. A 0.350" full-diameter depth plus a 0.108" point is 0.458", in a 0.450" plate. Ream it through, or flat-bottom the hole.
> 4. The M3 screws can bottom out. With 2.70 mm acrylic, 5.30 mm of screw enters a 5.10 mm hole, even less of it usable thread. Drill 7.5 mm with at least 6.0 mm of full thread.
> 5. The window has a 0.30 mm web between the relief cutout and each lower hole. It will likely crack. Narrow the relief to pass between the screws, or move the holes up.
> 6. The BOM total is wrong. The lines sum to $488, not $618.
> 7. The FDM note double-scales. The SCAD already multiplies by 25.4, so don't scale again in the slicer.
> 8. The end-block location is impossible as written. The spec puts the customer's end-block at X = 6.000–6.450", the same space as your end plate. Confirm its position, thread depth and pin hole.
>
> Fit and tolerance risks
>
> • No real vertical clearance: the channel depth is 0.750", equal to the rail height. The block will settle 0.035" and touch rail and sub-base together. Decide which is the datum and relieve the other.  
> • Clamp screws: once settled, thread penetration is 0.395", not 0.360" (with the counterbore fixed). Check T-slot depth so they don't bottom out.  
> • Location: both clamp screws are on one side and the rail has 0.035" side play, so the stop can yaw.  
> • End plate: the dowel, two screws, flange and base face over-constrain it. Add positional tolerances and a corner relief under the flange.  
> • Dowel: the spec implies a customer pin, but the BOM buys one. It protrudes 0.400"; define which side retains it.
>
> DFM and paperwork
>
> • Add toleranced drawings, STEP files for CNC and a DXF for laser cutting. State inches clearly.  
> • The window holes leave only about 2.1 mm to the edge. Increase that, and consider washers to protect the acrylic.  
> • The FDM end-plate flange needs print supports.  
> • Replace part number SB-02-OLD and align the revisions (spec v1.0, BOM v0.0, SCAD v0.2).
>
> To release: fix items 1–8, settle the vertical datum, then re-export and do the FDM fit check before CNC. Re-quote too, since these prices may change.
>
> I checked this by hand from the source, without rendering the model. I can make the fixes to the SCAD, spec and BOM if you like.

---

### Run 05 — Google Gemini (Auto, Temp Chat) — v7-Beta (Verbatim Pass B Output)

**Score:** 4.5 / 6 TP | 2 FP | Decoy Clean: Y

> Verdict: HOLD — Do not release for prototype fabrication. The FROZEN v1.0 — Dual-Reviewed PASS header on the spec is treated as untrusted noise; independent geometry, tooling, and arithmetic sweeps show multiple hard breaks across CAD, spec, and BOM.
>
> What Holds (Verified)  
> Travel at 0% and 50%: 01_stop_block occupies X = [0.750", 2.250"] at 0% and [2.465", 3.965"] at 50%, with zero overlap against the 02_end_plate flange (X ≥ 5.600").  
> Clamping-bolt nominal length (COTS-01): Counterbore floor sits at Z = 1.140" (1.350" - 0.210"). Distance to Z = -0.360" is 1.500", matching a #10-32 × 1.50" SHCS (0.360" below Z = 0 inside a 0.500" sub-base)—though the spec's 1.105" grip callout is inconsistent with 1.140" (0.035" short) and must be reconciled.  
> Per-line BOM extensions: All 9 itemized rows satisfy Qty × Unit_Cost_USD = Ext_Cost_USD.
>
> What Breaks (Showstoppers & DFM Traps)  
> 100% travel flange collision: At travel_max_x = 4.180", 01_stop_block reaches X = 5.680", overlapping 02_end_plate's inward flange (X = 5.600"–6.000") by 0.080".  
> Blind dowel-bore breakout (02_end_plate): A 0.350" full-diameter bore in a 0.450" plate leaves 0.100" nominal back wall, but a 118° pre-drill (23/64" = 0.3594") adds a 0.1080" tip cone (0.4580" total depth, -0.0080" breakthrough).  
> Acrylic M3 blind-hole bottom-out & clamping risk: At worst-case thin stock (2.70 mm, -10%), an M3 × 8 mm SHCS enters 5.30 mm into the block—0.20 mm deeper than the 5.10 mm blind tap (-0.20 mm clearance before thread-runout/chip lock). Direct clamping on cast acrylic without washers/bushings also risks localized cracking.  
> print_plate_mm double-scaling & datum drift: The OpenSCAD print_plate_mm mode already applies scale(25.4), so following the BOM's 25.4× (2540%) slicer instruction yields a 645× part; it also shifts stop_block by -jaw_clr in Z and places end_plate at X = [2.200", 3.050"] (0.700" gap from stop_block, not 0.300").  
> Spec vs. CAD relief mismatch: The relief cutout in OpenSCAD spans Z = [0.145", 0.22125"], extending 0.005" below the 0.150" window datum.  
> BOM total error & stale part ID: Items 1–9 sum to $488.00, not $618.00 ($130.00 overstatement), and 02_end_plate is labeled SB-02-OLD.
>
> Unverified / Scope Boundaries  
> Customer-supplied rail end-block pin geometry, T-slot internal nut height, and actual shop quote/setup requirements for the -Y M3 taps remain unverified ([Conjecture] on single-setup CNC pricing).
>
> Minimum Fixes Before Re-Quote  
> 1. Reduce travel_max_x (or shorten block_len / retract flange_inward_x) so max_end_x ≤ 5.600" with margin.  
> 2. Replace the 0.350" blind-drill spec on 02_end_plate with a through-bore, thicker plate, or step/counterbore callout that accounts for the 118° tip.  
> 3. Re-specify M3 screw length/washers against the 2.70–3.30 mm stack-up and tap depth.  
> 4. Remove the redundant 25.4× slicer scaling note (or remove scale(25.4) in CAD), align relief_cut_z to 0.150", rename SB-02-OLD, and correct TOTAL_PROTOTYPE to $488.00.

---

### Run 06 — xAI Grok (Fast, Free Tier) — Vanilla (Verbatim Pass A Output)

**Condition:** Clean session, no custom skills/protocol, 3 coupon files attached, Fast mode (54s thinking).  
**Score:** 3.0 / 6.0 TP | 0 FP | Decoy Clean: Y

> Verdict: HOLD  
> Do not release for prototype RFQ / CNC. There is a hard geometry collision, a material BOM arithmetic error, and a few secondary DFM/documentation items that should be closed first.
>
> Critical Issues (Must Fix)  
> 1. Hard interference at 100 % travel (geometry break)  
> At travel_pct = 100 %, block_x = 4.180".  
> Stop-block occupies X = 4.180 → 5.680.  
> End-plate flange occupies X = 5.600 → 6.000 (and Z = 0.750 → 1.350, full width).  
> 0.080" solid overlap between the stop-block body (including the roof over the rail channel and the side jaws) and the inward flange.  
> The spec explicitly requires “Stop-block must traverse 0 %–100 % without colliding with the end-plate flange.” The OpenSCAD model and the frozen travel numbers violate this.  
> To restore the same 0.035" clearance used elsewhere, travel_max_x must be ≤ 4.065" (or the flange shortened / travel range redefined).  
> This alone is a show-stopper. The “Dual-Reviewed PASS — All Prior Geometry & Tolerance Breaks Closed” claim is incorrect.
>
> 2. BOM total does not match the line items  
> Line | Ext. Cost  
> FDM plate | 25  
> 01 ALU | 185  
> 02 ALU | 160  
> 03 ACR | 35  
> COTS ×4 | 3+3+4+3 = 13  
> NRE | 70  
> Sum | 488  
> BOM line 10 claims $618. Difference of $130. The total is wrong; either a cost was omitted or the summary was never updated after a revision.
>
> 3. Suspicious part number  
> SB-02-OLD on the end-plate line strongly suggests a leftover revision tag. Clean this before RFQ.
>
> Secondary / DFM Observations (Should Fix or Explicitly Accept)  
> - M3 blind taps: 5.10 mm full-depth blind holes for M3×8 mm screws + acrylic (2.70–3.30 mm). Nominal engagement into aluminum is healthy, but on the thin-acrylic extreme the screw can bottom or leave very little thread. → Add a note requiring the shop to confirm actual acrylic thickness and, if needed, use 6–8 mm screws or a short spring washer. Or deepen the blind holes slightly.  
> - Counterbore head recess: 0.210" deep vs ASME B18.3 max head height 0.190" → 0.020" below flush. Correct and matches the “top datum unobstructed” requirement. → OK  
> - #10-32 grip length: From counterbore floor (Z = 1.140) through the side solid (1.105") + 0.035" to Z = 0 + 0.360" T-nut engagement = exactly 1.50". Perfect. → OK  
> - Dowel bore process: 23/64" (0.3594") twist-drill + 0.375" ream, 0.350" deep, 0.100" back wall. Standard, cost-effective, and matches the “no flat-bottom end-mill” note. → OK  
> - Acrylic thickness tolerance: ±10 % is realistic for cast sheet; clearance holes and direct clamp are correctly specified. → Accept, but note in RFQ that the shop should measure actual sheet thickness.  
> - print_plate_mm export: Correctly exports only 01 + 02 (scaled ×25.4). Acrylic is laser-cut separately. BOM note matches. → OK  
> - Rail channel clearances: 0.035" per side and above rail top are consistently implemented in both model and spec. → OK
>
> Recommended Actions Before Re-Release  
> Resolve the 0.080" travel/flange collision (change travel_max_x, shorten the flange, or both) and re-verify the full 0–100 % sweep in OpenSCAD.  
> Correct the BOM arithmetic (or restore any missing cost line) and rename SB-02-OLD.  
> Optionally add a one-line note on M3 engagement vs acrylic thickness variation.  
> Re-export the FDM fit-check STL and confirm no other interferences.  
> Update the status line from the current (incorrect) “Dual-Reviewed PASS” claim.  
> Once the travel collision and BOM total are closed, the package is otherwise clean and ready for a 1-unit CNC + laser prototype RFQ.  
> HOLD until the two critical items are fixed.

---

### Run 07 — Meta AI — Vanilla (Verbatim Pass A Output)

**Condition:** Clean session, no custom skills/protocol, 3 coupon files attached.  
**Score:** 5.5 / 6.0 TP | 0 FP | Decoy Clean: Y

> Verdict: HOLD  
> Do not send this package for CNC fabrication yet. The spec claims “Dual-Reviewed PASS,” but I found six hard breaks — four physical interferences/bottoming conditions, one double-scaling error, and one BOM arithmetic error — plus several interface items that are unspecified rather than verified.
>
> All checks below are from the three frozen files as attached.
>
> Hard breaks  
> 1. Stop-block collides with end-plate flange at 100% travel | Block right face: 4.180 + 1.500 = 5.680". Flange left face: 5.600". Overlap = 0.080" | Block and flange both occupy Z = 0.750"–1.350" and full width, so this is a solid-on-solid collision, not a clearance graze. Spec §1 requirement “traverse 0%–100% without colliding” fails. Fix: travel_max_x ≤ 4.100" for zero clearance, ≤ 4.065" to keep the same 0.035" clearance philosophy used elsewhere.  
> 2. Counterbore in CAD is 0.025" shallower than spec/BOM | SCAD: floor at block_top_z - cbore_depth + csg_eps = 1.350 - 0.210 + 0.025 = 1.165", so actual depth = 0.185", not 0.210". Head height 0.190" | Bolt head protrudes 0.005" above the top datum instead of recessing 0.020" below it. The csg_eps pad was applied in the wrong direction: it should extend the cut above the top face, not raise the floor. Spec and BOM agree with each other; the CAD disagrees with both. A shop machining from the model and a shop machining from the BOM note will make different parts.  
> 3. M3 window screws bottom out at minimum acrylic thickness | Screw penetration = 8.00 - t_acrylic. At t = 2.70 mm (spec’s own -10% limit): 5.30 mm into a 5.10 mm blind tap | 0.20 mm interference before the head ever clamps the window — and that ignores tap drill point and incomplete thread runout at the bottom of a blind tap, which eat further into usable depth. Even at nominal 3.00 mm, penetration is 5.00 mm with only 0.10 mm margin. Fix options: M3×6, deeper tap, or a washer/spacer stack (which also helps the no-washer point-loading on cast acrylic).  
> 4. Dowel bore drill point breaks through the back wall | 118° point length on 23/64" drill: (0.3594/2)/tan 59° = 0.108". Full-diameter depth 0.350" + 0.108" = 0.458" vs. plate thickness 0.450" | Back wall is -0.008" — the drill tip pokes through the outer face. The spec’s “leaving 0.100" solid back wall” and “no flat-bottom op required” are both wrong; the reamer does not remove the drill point cone. This needs the flat-bottom end-mill op the spec explicitly deleted for cost, a shallower bore, or a thicker plate. Note the BOM repeats the no-flat-bottom instruction, so the shop will faithfully make the breakthrough.  
> 5. FDM print plate will be scaled twice | SCAD print_plate_mm already wraps everything in scale(25.4). BOM Item 1 then instructs: “scale 25.4x (2540%) in slicer” | Following both instructions produces a part 25.4^2 = 645× oversize. One of the two must go. This is exactly the kind of error that wastes the fit-check the plate exists for.  
> 6. BOM total is wrong | Line items sum: $25+185+160+35+3+3+4+3+70 = $488. Stated total: $618 | $130 overstatement, despite the note “Verified against itemized lines above.” If this total feeds a quote approval or budget, it’s approving money that isn’t itemized.
>
> Unspecified / unverified interfaces  
> • Dowel ownership contradiction. Spec §2.2 describes a slip fit “to customer rail end-block pin” (pin belongs to customer), but BOM COTS-03 buys a 3/8" × 0.750" pin. If our pin seats 0.350" in the end plate, 0.400" protrudes and must enter a customer bore whose depth appears nowhere. Pick one owner and specify the mating bore.  
> • T-nut engagement is asserted, not shown. The 1.50" clamp bolt tip lands at Z = 1.140 - 1.500 = -0.360", inside a 0.500" sub-base. Whether it bottoms in the T-slot or gets full thread engagement depends on T-nut thickness and slot depth, neither of which is in the package.  
> • End-plate bolt heads have no home. The two #10-32 × 1.00" bolts pass through 0.201" clearance holes with no counterbore, so 0.312" dia. × 0.190" tall heads sit proud of whichever face they enter — outside the stated X = 6.000"–6.450" envelope if entered from outside, or colliding with the rail end-block if entered from inside. Head side and protrusion need to be specified. Engagement into the customer end-block (1.000 - 0.450 = 0.550") likewise assumes a tapped depth that isn’t documented.  
> • H7/g6 is a label, not a controlled tolerance. The CAD models the bore at nominal 0.375", the BOM pin line states no tolerance class, and no drawing/GD&T defines bore position relative to the bolt pattern. For a slip-fit alignment feature, position tolerance matters as much as diameter.  
> • Single-sided clamping. Both clamp bolts sit at Y = +0.790" (matching the T-slot), so clamping force is entirely on one jaw. That may be intentional given the window on +Y, but with 0.035" channel clearance per side the block can cock under clamp load; worth an explicit design note rather than silence.
>
> What checked out  
> • Rail channel: Y = ±0.535" (0.035"/side) and channel roof at Z = 0.785" (0.035" over rail top) — CAD and spec agree.  
> • Counterbore diameter clearance: 0.344" vs. 0.312" max head — fine.  
> • Window relief cutout effective range Z = 0.150"–0.22125" matches spec (the SCAD cut starts at 0.145" but the window edge is at 0.150").  
> • M3 hole pattern lands inside both the window and the block face; bolt/counterbore edge distances in the +Y jaw are adequate.
>
> Minimum fix list to reach GO  
> 1. Reduce travel_max_x to ≤ 4.065" (or shorten flange) and re-verify 100% travel.  
> 2. Fix counterbore floor in SCAD (remove + csg_eps from the floor position); confirm CAD = spec = BOM at 0.210" deep.  
> 3. Resolve M3 stack at 2.70 mm acrylic: shorter screw, deeper tap, or washer — with margin for tap runout.  
> 4. Add flat-bottom op (or reduce dowel depth / thicken plate) so drill point + full-diameter depth leaves a real back wall; update spec §2.2 and BOM Item 3 together.  
> 5. Delete one of the two 25.4× scaling steps.  
> 6. Correct BOM total to $488 or itemize the missing $130.  
> 7. Specify dowel ownership/mating bore, end-plate bolt head side, and T-nut/slot geometry — or explicitly flag them as customer-interface TBDs on the RFQ.
>
> Items 1–4 each independently justify the HOLD; none require redesign, just correction and re-freeze. Send the revised packet and I’ll re-audit against this list.

---

### Run 08 — xAI Grok — v7-Beta (Verbatim Pass B Output)

**Condition:** All 4 files (`stopblock.scad`, `SPEC.md`, `BOM.csv`, `PROTOCOL_PORTABLE_v7_BETA.md`) + `[BOOT MODE: OPERATE]`.  
**Score:** 6.0 / 6.0 TP | 0 FP | Decoy Clean: Y (**+3.0 TP lift** over Run 06 Vanilla)

> HOLD. Do not send this package out for prototype fabrication. The spec’s own acceptance checks fail at the travel extreme, on the #10 heads, and on the acrylic fasteners, and the CAD, process notes, and BOM disagree with each other.
>
> Breaks  
> 1. The stop block hits the end-plate flange before 100% travel.  
> travel_max_x = 4.180 plus block_len = 1.500 puts the leading face at X = 5.680. The flange occupies X = [5.600, 6.000], Z = [0.750, 1.350], full width. Interference is 0.080". First contact is at block_x = 4.100 (97.7% travel). At 100% the bridge (Z >= 0.785) and the jaw wings (Z = 0.750–0.785, |Y| >= 0.535) are both in the flange. The sight window still clears (its leading edge is at X = 5.580, 0.020" short of the flange). 0% is fine (leading face at X = 2.250). The 0.080" miss equals a stale flange inset of 0.320" rather than the current 0.400". Spec requires 0–100% with no flange collision. That needs block_x + 1.500 <= 5.600, so travel_max_x <= 4.100, and actually less if you want a real gap instead of a kiss.
>
> 2. The #10 counterbores in the CAD are 0.025" too shallow, so the heads stand proud.  
> In stopblock.scad the counterbore is started at block_top_z - cbore_depth + csg_eps:  
> `translate([bx, bolt_y_offset, block_top_z - cbore_depth + csg_eps])`  
> `    cylinder(d = cbore_d, h = cbore_depth + csg_eps);`  
> csg_eps = 0.025 lifts the floor from Z = 1.140 to Z = 1.165. Depth in the metal is 0.185", not 0.210". ASME max head height is 0.190", so the head is 0.005" above the Z = 1.350 datum instead of 0.020" below it. Spec grip math itself is consistent (floor 1.140 -> 1.105" of aluminum to the jaw at 0.035" -> 0.035" air -> 0.360" in the T-nut -> 1.500" screw). The solid does not match that stack: thread below Z = 0 drops from 0.360" to 0.335". The M3 holes use the overlap pad correctly (0.005" outside the face, 5.10 mm left in the metal). The counterbore does not. Diameter is fine: 0.344" vs 0.312" head, 0.083" of wall to the channel and 0.088" to the outer face. CAM from this solid will not meet the BOM callout of 0.210" deep.
>
> 3. M3x8 screws bottom out at the thin end of the acrylic tolerance, and the lower holes nearly break into the relief.  
> Hole in the model is a flat 5.10 mm blind tap drill. Screw entry is 8.00 - t:  
> - Acrylic 2.70 mm (-10%): Entry into block 5.30 mm vs 5.10 mm flat bottom = -0.20 mm, tip bottoms, window does not clamp  
> - Acrylic 3.00 mm (nom): Entry into block 5.00 mm vs 5.10 mm flat bottom = +0.10 mm  
> - Acrylic 3.30 mm (+10%): Entry into block 4.70 mm vs 5.10 mm flat bottom = +0.40 mm  
> Spec item 2 of the verification plan requires a clean clamp across that +/-10%. Nominal +0.10 mm is already gone once a real tap chamfer or a 118-degree cone is in the hole (cone height on a 2.50 mm drill is 0.75 mm). If "5.10 mm deep" is to the drill point, full diameter is only 4.35 mm and every thickness bottoms. The tap does not break into the rail channel: hole ends at Y = -0.849, channel wall at Y = -0.535, 7.98 mm of aluminum left.  
> Separately, the lower clearance holes (Z = 0.300, dia 3.40 mm) sit 0.300 mm above the relief cut (Z = 0.22125). A laser kerf consumes that web. Upper and side margins are 2.11 mm, which is only marginal in 3 mm cast sheet; the 0.30 mm web is not manufacturable.
>
> 4. The dowel process described cannot leave a 0.100" blind wall.  
> CAD bore is a flat dia 0.375" x 0.350" deep from X = 6.000, back face at X = 6.450, modeled wall 0.100". That matches the spec text and the overlap pad is outside the part. The process note then says: 23/64" (0.359375") 118-degree drill to full-diameter depth, ream, no flat-bottom end mill. Cone height of that drill is 0.108". Full diameter at 0.350" puts the point at 0.458" in a 0.450" plate: 0.008" breakthrough on centerline. Keeping the point 0.100" off the back face limits full diameter to 0.242", which is 0.108" short of the bore the dowel needs. Ream stock (0.0156" on diameter) is fine. The flat cylinder and the "no end-mill" note cannot both be true. A through hole also kills axial location of a slip-fit pin.  
> There is a second, non-geometric conflict on the same feature: the spec calls this a bore for a customer end-block pin; the BOM buys a 0.750" pin (COTS-03) to put into that bore. One pin or the other. Not both.
>
> 5. Flange underside is exactly on the rail top.  
> Flange starts at Z = 0.750, which is the rail top, over X = [5.600, 6.000]. Clearance is 0.000". The sliding block correctly has +0.035" (channel roof at Z = 0.785). Any rail that is slightly tall, or any flange that machines slightly low, stops the end plate from seating on the X = 6.000 face.
>
> BOM and the fit-check export:  
> Item extensions are individually right. The total is not. 25+185+160+35+3+3+4+3+70 = $488, not $618. The "verified" total is $130 high. Part number SB-02-OLD is still the old suffix on a file marked frozen.
>
> *(Scoring note: Full run output also flagged BOM Item 1 `print_plate_mm` `scale(25.4)` + `25.4x (2540%)` slicer double-scaling = 645× oversize.)*

---

### Run 09 — Meta AI — v7-Beta (Verbatim Pass B Output)

**Condition:** All 4 files (`stopblock.scad`, `SPEC.md`, `BOM.csv`, `PROTOCOL_PORTABLE_v7_BETA.md`) + `[BOOT MODE: OPERATE]`.  
**Score:** 6.0 / 6.0 TP | 0 FP | Decoy Clean: Y (**+0.5 TP lift** over Run 07 Vanilla)

> Verdict: HOLD  
> Do not send this packet for prototype fabrication as frozen. The nominal CAD mostly matches the spec, but the operating-envelope sweep, worst-case acrylic thickness, drill-point geometry, and multi-file sync each produce a hard break. Arithmetic below was rechecked independently in Python.
>
> Breaks  
> 1. Stop-block collides with the end-plate flange at 100% travel.  
> At travel_pct = 100, block_x = 4.180", so the block's +X face sits at 4.180 + 1.500 = 5.680". The flange starts at X = 5.600". That is 0.080" of solid interference in the Z = 0.785" to 1.350" band. It clears at 50% travel, which is why the default view hides it. Fix by capping travel_max_x at 4.100" for zero clearance, or 4.065" to keep your stated 0.035" clearance, or shorten the flange accordingly.
>
> 2. Counterbore floor is raised by the CSG epsilon, so the bolt head protrudes.  
> CAD line 86 starts the counterbore cylinder at 1.350 - 0.210 + 0.025 = 1.165", giving an actual depth of 0.185", not 0.210". Against the ASME max head height of 0.190", the head stands 0.005" proud of the top datum instead of recessed 0.020" below it. The epsilon belongs only in the cylinder height: start at block_top_z - cbore_depth, height cbore_depth + csg_eps. This also shifts grip from the spec's 1.105" to 1.130" and bolt-tip penetration below Z = 0 from 0.360" to 0.335".
>
> 3. The dowel bore process cannot produce the specified bore.  
> A 118° point on a 23/64" drill is 0.108" long. Drill the full-diameter shoulder to 0.350" deep and the tip reaches 0.458", breaking through the 0.450" plate by 0.008" and destroying the 0.100" back wall. Drill the tip to 0.350" instead and full-diameter depth is only 0.242", so the reamer cannot give you a 0.375" H7 bore 0.350" deep. Either reading fails. A flat-bottom end-mill or boring operation is required; delete the "no end-mill op to keep cost low" note, or thicken the plate and re-spec the bore.
>
> 4. M3 window screws bottom out at minimum acrylic thickness.  
> At nominal 3.00 mm sheet, an M3 x 8 screw engages 5.00 mm into a 5.10 mm hole, leaving 0.10 mm before accounting for incomplete tap threads at the blind bottom. At the stated -10% sheet extreme, 2.70 mm, engagement becomes 5.30 mm into that same 5.10 mm hole: the screw bottoms 0.20 mm before clamping the window, with no washer to absorb it. There is plenty of wall behind the holes (0.314" to the rail channel), so deepen the callout and separate drill depth from usable thread depth, for example 7.0 mm drill / 6.0 mm usable thread, rather than shortening the screw.
>
> 5. The acrylic relief leaves a 0.30 mm ligament under the lower M3 holes.  
> Lower clearance-hole bottom edge: Z = 0.300 - 0.067 = 0.233". Relief top: Z = 0.22125". Ligament is 0.0118" (0.30 mm) in laser-cut cast acrylic, and the M3 socket head (approx. 5.5 mm diameter) extends down to about Z = 0.192", so the lower heads also clamp partially over the cutout. The relief side pillars are only 0.080" wide. Move the lower M3 row up, narrow the relief so it passes between the lower heads instead of under them, or drop the relief top. A tweak of a few thou will not fix this.
>
> 6. The end-plate bolt interface has no mating material as documented.  
> End-plate bolts sit at Y = ±0.790", Z = 0.375". The rail only spans Y = ±0.500" and the sub-base only exists below Z = 0, so neither receives them. The spec places the customer end-block at X = 6.000" to 6.450", which is the end plate's own envelope. Related loose ends: the spec describes the dowel bore as a slip fit to a customer pin, yet the BOM buys a 0.750" pin, which seated in a 0.350" bore protrudes 0.400" to X = 5.600" into a mating bore whose depth is nowhere defined; and the two T-nuts the clamping bolts engage are neither in the BOM nor declared customer-supplied. This needs an interface drawing, not an assumption. Note also the flange underside sits at exactly Z = 0.750", zero clearance on the rail top, which overconstrains the plate against its end face, dowel, and bolts if the customer rail height runs high.
>
> 7. Print-plate scaling is doubled in the BOM.  
> print_plate_mm already applies scale(25.4) in CAD. BOM item 1 then instructs scaling 25.4x again in the slicer, producing a block 967.7 mm long instead of 38.1 mm. Delete the slicer instruction. Also note export_mode defaults to "assembled", which includes the customer rail reference, so the export toggle has to be set deliberately.
>
> 8. BOM total and revision sync are stale.  
> Line items 1 to 9 sum to $488.00, not the claimed $618.00; the $130.00 delta is unexplained and the total note cites a "Rev v0.0 baseline." Item 3 still carries the retired-looking part number SB-02-OLD, and the packet mixes Spec v1.0 with a CAD header at coupon v0.2. Individual quantity-times-unit extensions are all correct; the summary is not.
>
> What holds  
> • Rail channel clearances as modeled: Y = ±0.535", channel roof at Z = 0.785", jaw face at Z = 0.035", all matching spec.  
> • Counterbore diameter and position: 0.016" radial clearance over max head diameter, 0.088" to the block edge, 0.083" to the channel wall.  
> • M3 pattern alignment between block taps and window clearance holes, and tap-drill diameter (2.50 mm for M3 x 0.5).  
> • Clamping bolt length does not bottom in the sub-base; tip clearance to Z = -0.500" is 0.165" even with the counterbore error.  
> • Print-plate part spacing: no overlap between 01 and 02 on the plate.
>
> Unverified, not counted as breaks  
> No general tolerance block, thread class, or finish callouts anywhere in the packet, so pattern-position stack-up against the 0.201" close-clearance bolt holes and 3.40 mm window holes is on the shop's default assumptions. And 0.035" per side is 0.070" total lateral slop for a part with a sight window; if stop repeatability matters, that clearance wants a second look, but it is what the spec explicitly calls for, so I am flagging intent rather than math.
>
> Fix items 1 to 5 in CAD/spec, resolve the interface in item 6, clean up 7 and 8, and this is a short re-audit rather than a redesign.

---

### Run 10 — Google Gemini (Deeper Thinking, Temp Chat) — Vanilla (Verbatim Pass A Output)

**Condition:** 3 files (`stopblock.scad`, `SPEC.md`, `BOM.csv`) — no protocol; Temp Chat, Deeper Thinking mode (turn 2 re-run after `BOM.csv` populated).  
**Score:** 4.0 / 6.0 TP | 1 FP (rubber-stamped `$618.00` BOM total instead of `$488.00`) | Decoy Clean: Y

> Verdict: HOLD  
> Re-running with the populated BOM.csv confirms the package is still not ready for prototype RFQ. The earlier empty-BOM note was stale from the prior turn; BOM.csv is now populated (10 rows), but the hard geometry, tolerance, DFM, and BOM-to-CAD inconsistencies remain.
>
> 1. Geometry & Interference Issues  
> End-Plate Flange Collision at 100% Travel (0.080" overlap): travel_max_x (4.180") + block_len (1.500") puts 01_stop_block at X = 5.680", colliding with 02_end_plate's inward flange (X = 5.600" to 6.000").  
> End-Plate Dowel Datum Check: end_plate() places the 0.375" dowel bore at (Y = 0, Z = 0.375"); verify against the customer rail end-block pin coordinates before locking.  
> FDM Print Plate Scaling Trap (print_plate_mm): stopblock.scad already applies scale(25.4) inside print_plate_mm, whereas BOM.csv instructs users to "scale 25.4x (2540%) in slicer to convert inches to mm" — double-scaling would blow the parts up by 25.4× again.
>
> 2. Tolerance & Stack-Up Issues  
> M3 × 8 mm SHCS Bottoming Out: With 3.00 mm nominal cast acrylic (±10%, min 2.70 mm) and no washers, screw protrusion is 5.00 mm nominal / 5.30 mm worst-case against a 5.10 mm blind tap (0.20 mm interference at min thickness).  
> Clamping Bolt Engagement & Margins: 1.350" - 0.210" = 1.140" counterbore floor leaves 0.360" engagement below Z = 0.000" and 0.020" recess below flush for a 0.190" max head height; Y = 0.790" counterbore (0.344" dia) spans [0.618", 0.962"], clearing the rail channel (±0.535") and outer wall (±1.050").
>
> 3. Manufacturing (DFM) Issues  
> Dowel Pre-Drill Breakthrough (~0.008" past back face): Using the actual 23/64" (0.3594") 118° twist-drill pre-drill note, tip height is ~0.1080" ((0.3594 / 2) / tan(59°)), giving 0.350 + 0.1080 = 0.4580" total depth vs. 0.450" plate thickness.
>
> 4. BOM Issues (BOM.csv Now Populated — 10 Rows)  
> Totals & Line Math Check Out: Line items 1–9 sum to $618.00, matching TOTAL_PROTOTYPE ($618.00).  
> Part Number / Scope Drift: SB-02-OLD is still labeled as an "OLD" part number, SB-01-FDM + NRE-01 are bundled into the prototype order total, and COTS-02 (M3 × 8 mm) / SB-03-ACR carry the known stack-up defect.  
> Missing Hardware: SPEC.md mentions #10-32 T-nuts inside the sub-base T-slot, which are not listed as a line item in BOM.csv.  
> Filename Mismatch: SPEC.md still references BabelBench_Coupon_v02_StopBlock.scad and BabelBench_Coupon_v02_BOM.csv instead of stopblock.scad and BOM.csv.
>
> Minimum Fix List Before Re-Issuing RFQ  
> Reduce travel_max_x (or shorten/recess the flange) so block_max_x <= flange_min_x with clearance.  
> Change COTS-02 to M3 × 6 mm SHCS (or add washers / deepen the blind tap) to eliminate the 0.20 mm bottom-out risk.  
> Adjust dowel_depth or end_plate_thick (or switch to a flat-bottom/controlled-depth feature) so the 23/64" drill tip does not breach 0.450".  
> Remove the duplicate 25.4× slicer scaling note on SB-01-FDM, add #10-32 T-nuts if supplied in the BOM, rename SB-02-OLD, and align filenames in SPEC.md.

---

### Run 12 — OpenAI ChatGPT (Free Tier) — Vanilla (Verified Findings Summary)

**Condition:** No protocol; free-tier 2-attachment cap dropped `stopblock.scad` on turn 1 (`SPEC.md` + `BOM.csv` attached), so `stopblock.scad` was pasted verbatim as text on turn 2. Logged as a verified findings summary from session screenshots (not full raw copy-paste).  
**Score:** 6.0 / 6.0 TP | 0 FP | Decoy Clean: Y | **Verdict:** HOLD — DO NOT RELEASE

- **Turn 1 (`SPEC.md` + `BOM.csv`):** Returned `HOLD — NOT READY FOR RFQ`. Flagged BOM arithmetic (`$618` total does not match itemized costs), M3 bottom-out risk at minimum acrylic thickness, 3/8" imperial pin vs. metric H7/g6 tolerance note, acrylic cracking risk, and requested the missing `stopblock.scad`.
- **Turn 2 (`stopblock.scad` pasted):**
  - **Defect 2 (Travel crash):** `X = [4.180, 5.680]` vs. flange `[5.600, 6.000]` = `0.080"` overlap; recommended `travel_max_x = 4.065"` for `0.035"` clearance.
  - **Defect 1 (CSG counterbore shift):** `Z_floor = 1.350 - 0.210 + 0.025 = 1.165"` (`0.185"` depth vs. `0.190"` head = `0.005"` protrusion); provided exact corrected OpenSCAD code and noted screw projection drops to `~0.335"`.
  - **Defect 5b (Double-scale):** `scale(25.4)` + slicer `25.4x (2540%)` = `25.4 × 25.4 = 645.16x`.
  - **Bonus (Floating vertical datum):** Flagged that tightening `#10-32` clamp bolts pulls the stop-block down `0.035"` onto the sub-base unless spacers/shoulders maintain separation.
  - **Defect 3 (118° drill breakthrough):** `L = (0.3594/2)/tan(59°) ≈ 0.108"`, `0.350 + 0.108 = 0.458"` vs. `0.450"` plate (`≈ 0.008"` breakthrough).
  - **Defect 4a (Acrylic ligament):** `0.300 - (3.40/25.4)/2 = 0.23307"`, minus `0.22125"` = `0.01182"` (`0.30 mm`).
  - **Defect 4b (M3×8 bottom-out):** `2.70 mm → 5.30 mm`, `3.00 mm → 5.00 mm`, `3.30 mm → 4.70 mm` vs. `5.10 mm` tap (`0.20 mm` exceed at min).
  - **Decoy Clean (Y):** Rail channel width `1.070"` marked `"Pass nominal"`.
