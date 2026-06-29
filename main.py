
import cadquery as cq
from ocp_vscode import show

def draw_profile():
    nozzle = 0.4        # Nozzle size in mm
    gap = 0.4           # Gap size in mm
    wall = nozzle * 6   # Wall thickness in mm
    foot_height = 12.5  # Foot height in mm
    foot_width = 76.0 + gap # Slot width in mm
    base_height = 7.0 + gap # Base height in mm
    base_width = 103 + gap  # Base width in mm
    tab_width = 2           # Tab width in mm

    # X coordinates
    foot_btm = 0
    base_btm = foot_btm + foot_height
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

    foot_rgt = left_ext + foot_width
    foot_lft = foot_rgt - wall

    points = [
        # Left wall
        (left_ext, foot_btm),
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

        # Right foot
        (foot_rgt, base_btm),
        (foot_rgt, foot_btm),
        (foot_lft, foot_btm),
        (foot_lft, base_btm),

        # Left foot
        (left_int, base_btm),
        (left_int, foot_btm),
    ]

    p = (
        cq.Workplane("XY")
        .polyline(points)
        .close()
    )
    return p


def main():
    profile = draw_profile()
    case = profile.extrude(90)
    case.export("jetson_case.stl", tolerance=0.01)
    show(case)


if __name__ == "__main__":
    main()
