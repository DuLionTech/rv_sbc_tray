
import cadquery as cq
from ocp_vscode import show

nozzle = 0.4        # Nozzle size in mm
gap = 0.4           # Gap size in mm
wall = nozzle * 6   # Wall thickness in mm
slot_height = 12.5  # slot height in mm
slot_width = 76.0 + gap # Slot width in mm
base_height = 7.0 + gap # Base height in mm
base_width = 103 + gap  # Base width in mm
base_length = 90.0      # Base length in mm
tab_width = 2           # Tab width in mm

def draw_profile():
    # X coordinates
    slot_btm = 0
    base_btm = slot_btm + slot_height
    base_top = base_btm + wall
    berm_top = base_top + wall
    tab_btm = berm_top + base_height
    tab_top = tab_btm + wall

    # Y coordinates
    left_ext = 0
    left_int = left_ext + wall
    left_tab = left_int + tab_width
    right_int = left_int + base_width
    right_tab = right_int - tab_width
    right_ext = right_int + wall

    slot_rgt = left_ext + slot_width
    slot_lft = slot_rgt - wall

    points = [
        # Left wall
        (left_ext, slot_btm),
        (left_ext, tab_top),
        (left_tab, tab_top),
        (left_tab, tab_btm),
        (left_int, tab_btm),

        # Left berm
        (left_int, berm_top),
        (left_tab, berm_top),
        (left_tab, base_top),

        # Right berm
        (right_tab, base_top),
        (right_tab, berm_top),
        (right_int, berm_top),

        # Right side
        (right_int, base_top),
        (right_int, tab_btm),
        (right_tab, tab_btm),
        (right_tab, tab_top),
        (right_ext, tab_top),
        (right_ext, base_btm),

        # Right slot
        (slot_rgt, base_btm),
        (slot_rgt, slot_btm),
        (slot_lft, slot_btm),
        (slot_lft, base_btm),

        # Left slot
        (left_int, base_btm),
        (left_int, slot_btm),
    ]

    p = (
        cq.Workplane("XY")
        .polyline(points)
        .close()
    )
    return p

def cut_vents(case, x_count, x_off, x_width):
    z_count = 10

    vent_size = wall * 2
    xz_inc = vent_size + wall

    x_off += (x_width - (x_count * xz_inc) - wall) / 2 + vent_size # >X edge of first vent
    z_off = (base_length - (z_count * xz_inc) - wall) / 2 + vent_size # >Z edge of first row
    y_off = slot_height + wall # >Y edge of vent

    print (f"Vent size: {vent_size}, xz_inc: {xz_inc}, base_length: {base_length}, z_off: {z_off}")

    vent = cq.Workplane("XZ").rect(vent_size, vent_size).extrude(wall)
    grid = cq.Workplane("XZ")
    for z in range(z_count):
        for x in range(x_count):
            next_vent = vent.translate((x_off + (x * xz_inc), y_off, z_off + (z * xz_inc)))
            grid = grid.union(next_vent) if (x > 0 or z > 0) else next_vent

    return case.cut(grid)


def main():
    profile = draw_profile()
    case = profile.extrude(base_length)
    case = cut_vents(case, 9, 0, slot_width)
    case = cut_vents(case, 3, slot_width, 2 * wall + base_width - slot_width)
    case.export("jetson_case.stl", tolerance=0.01)
    show(case)


if __name__ == "__main__":
    main()
