// ============================================================================
// THE BABEL BENCH — PUBLIC TEST COUPON v0.2
// Assembly: Linear Rail Sliding Stop-Block (3-Part Mechanical Assembly)
// Units: Inches (M3 window fasteners converted from mm)
// License: CC BY-NC-SA 4.0 (Source-Available / Free for Non-Commercial Use)
// ============================================================================

$fn = 64;

// --- Export & View Controls ---
export_mode = "assembled"; // "assembled" | "print_plate_mm" | "01_stop_block" | "02_end_plate" | "03_sight_window"
travel_pct  = 50;          // 0 to 100% travel along guide rail
csg_eps     = 0.025;       // Boolean overlap pad

// --- Rail Reference Envelope ---
rail_len    = 6.000;
rail_w      = 1.000;
rail_h      = 0.750;
subbase_h   = 0.500;

// --- 01_stop_block (6061-T6 Aluminum) ---
block_len       = 1.500;
block_w         = 2.100;
block_top_z     = 1.350;
jaw_clr         = 0.035;
travel_min_x    = 0.750;
travel_max_x    = 4.180;
block_x         = travel_min_x + (travel_pct / 100.0) * (travel_max_x - travel_min_x);

// Clamping Fasteners (#10-32 SHCS)
cbore_d         = 0.344;
cbore_depth     = 0.210;
bolt_thru_d     = 0.201;
bolt_x_offsets  = [0.350, 1.150];
bolt_y_offset   = 0.790;

// --- 02_end_plate (6061-T6 Aluminum) ---
end_plate_thick = 0.450;
end_plate_w     = 2.100;
end_plate_h     = 1.350;
flange_inward_x = 0.400;
dowel_d         = 0.375;
dowel_depth     = 0.350;
dowel_z         = 0.375;
ep_bolt_y       = [-0.790, 0.790];
ep_bolt_z       = 0.375;

// --- 03_sight_window (3.00 mm Clear Cast Acrylic) ---
mm_to_in        = 1.0 / 25.4;
acrylic_t_mm    = 3.00;
acrylic_t       = acrylic_t_mm * mm_to_in;
win_len         = 1.300;
win_h           = 1.100;
m3_clr_d        = 3.40 * mm_to_in;
m3_tap_d        = 2.50 * mm_to_in;
m3_tap_depth    = 5.10 * mm_to_in;
m3_x_local      = [0.250, 1.250];
m3_z_local      = [0.300, 1.100];
relief_cut_z    = 0.22125;

// --- Modules ---

module rail_reference() {
    color("SlateGray", 0.45) {
        translate([0, -1.250, -subbase_h])
            cube([rail_len, 2.500, subbase_h]);
        translate([0, -rail_w/2, 0])
            cube([rail_len, rail_w, rail_h]);
    }
}

module stop_block() {
    color("SteelBlue")
    difference() {
        translate([0, -block_w/2, jaw_clr])
            cube([block_len, block_w, block_top_z - jaw_clr]);

        // Rail channel
        translate([-0.01, -(rail_w/2 + jaw_clr), -0.01])
            cube([block_len + 0.02, rail_w + 2*jaw_clr, rail_h + jaw_clr + 0.01]);

        // Clamping bolt holes & counterbores
        for (bx = bolt_x_offsets) {
            translate([bx, bolt_y_offset, jaw_clr - 0.01])
                cylinder(d = bolt_thru_d, h = block_top_z + 0.02);
            translate([bx, bolt_y_offset, block_top_z - cbore_depth + csg_eps])
                cylinder(d = cbore_d, h = cbore_depth + csg_eps);
        }

        // Blind M3 tapped holes on -Y face
        for (mx = m3_x_local) {
            for (mz = m3_z_local) {
                translate([mx, -block_w/2 - 0.005, mz])
                    rotate([-90, 0, 0])
                        cylinder(d = m3_tap_d, h = m3_tap_depth + 0.005);
            }
        }
    }
}

module end_plate() {
    color("Silver")
    difference() {
        union() {
            translate([rail_len, -end_plate_w/2, 0])
                cube([end_plate_thick, end_plate_w, end_plate_h]);
            translate([rail_len - flange_inward_x, -end_plate_w/2, rail_h])
                cube([flange_inward_x, end_plate_w, end_plate_h - rail_h]);
        }

        // Blind alignment dowel bore
        translate([rail_len - 0.005, 0, dowel_z])
            rotate([0, 90, 0])
                cylinder(d = dowel_d, h = dowel_depth + 0.005);

        // Two #10-32 mounting bolt clearance holes
        for (ey = ep_bolt_y) {
            translate([rail_len - 0.005, ey, ep_bolt_z])
                rotate([0, 90, 0])
                    cylinder(d = bolt_thru_d, h = end_plate_thick + 0.01);
        }
    }
}

module sight_window() {
    color("LightCyan", 0.55)
    difference() {
        translate([0.100, -block_w/2 - acrylic_t, 0.150])
            cube([win_len, acrylic_t, win_h]);

        // Lower inspection relief cutout
        translate([0.180, -block_w/2 - acrylic_t - 0.01, 0.145])
            cube([win_len - 0.160, acrylic_t + 0.02, relief_cut_z - 0.145]);

        // M3 mounting clearance holes
        for (mx = m3_x_local) {
            for (mz = m3_z_local) {
                translate([mx, -block_w/2 - acrylic_t - 0.01, mz])
                    rotate([-90, 0, 0])
                        cylinder(d = m3_clr_d, h = acrylic_t + 0.02);
            }
        }
    }
}

// --- Top-Level Dispatch ---
if (export_mode == "assembled") {
    rail_reference();
    translate([block_x, 0, 0]) {
        stop_block();
        sight_window();
    }
    end_plate();
} else if (export_mode == "01_stop_block") {
    stop_block();
} else if (export_mode == "02_end_plate") {
    translate([-rail_len, 0, 0]) end_plate();
} else if (export_mode == "03_sight_window") {
    sight_window();
} else if (export_mode == "print_plate_mm") {
    scale(25.4) {
        translate([0, 0, -jaw_clr]) stop_block();
        translate([2.200, 0, 0]) translate([-rail_len + flange_inward_x, 0, 0]) end_plate();
    }
}
