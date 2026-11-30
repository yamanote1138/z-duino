# /// script
# requires-python = ">=3.10"
# dependencies = ["manifold3d", "numpy"]
# ///
"""Builds the beam holder STLs: run with `uv run hardware/beam-holder/beam_holder.py`."""

import struct
from pathlib import Path

import numpy as np
from manifold3d import Manifold

OUT = Path(__file__).parent / "stl"
SEG = 48  # segments per circle

# Track and loco (mm, from the table)
PLATE_T = 0.8  # plate thickness, the track rises by this
RAILHEAD = 6.0  # roadbed bottom to railhead
BEAM_ABOVE_RAIL = 8.5  # above the trucks, below the cab windows
AX = PLATE_T + RAILHEAD + BEAM_ABOVE_RAIL  # beam height above the table
FRONT = 10.0  # track center to each cabinet's front face (roadbed half-width is 8)

# 3 mm LED
BODY_R = 1.5
RIM_R = 1.9
RIM_T = 1.0
LED_LEN = 5.3  # rim bottom to dome tip
TIP_BACK = 0.3  # dome tip sits this far behind the front face
RIM_FLAT = 1.55  # rim flat, from the LED axis
LEG_PITCH = 2.54
BEND = 3.0  # legs run straight back this far before bending down

# Cabinet
W = 6.0  # along the track
D = 10.5  # front to back
WALL = 0.8
FLOOR_BOT = 10.3
FLOOR_TOP = 11.5
WALL_TOP = 18.6
LEG = 1.2
WINDOW_R = 1.65
HOLE_R = 0.5

# Roof
CAP_T = 1.0
CAP_OVER = 0.4
RIM_DEPTH = 1.0
RIM_W = 0.8
BUMP_R = 0.3
DIMPLE_R = 0.35

# Plate and wire slot
PLATE_X = 6.0  # half-length along the track
PLATE_Y0, PLATE_Y1 = -23.0, 24.0
SLOT_HALF = 1.0

RIM_BACK = TIP_BACK + LED_LEN
HOLE_D = RIM_BACK + BEND
LEG_TIP = AX - 6.8  # where trimmed legs end, about 2 mm under the floor


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def rod_y(r, y0, y1, x=0.0, z=0.0):
    """Cylinder along +y."""
    return Manifold.cylinder(y1 - y0, r, r, SEG).rotate([-90, 0, 0]).translate([x, y0, z])


def rod_z(r, z0, z1, x=0.0, y=0.0):
    return Manifold.cylinder(z1 - z0, r, r, SEG).translate([x, y, z0])


def union(parts):
    out = parts[0]
    for p in parts[1:]:
        out = out + p
    return out


def cabinet():
    """One cabinet in local coords: x along the track, y back from the front face, z up from the table."""
    hw = W / 2
    inner = hw - WALL
    legs = [box(sx, sx + LEG, sy, sy + LEG, PLATE_T - 0.1, FLOOR_BOT + 0.01)
            for sx in (-hw, hw - LEG) for sy in (0, D - LEG)]
    shell = box(-hw, hw, 0, D, FLOOR_BOT, WALL_TOP) - box(-inner, inner, WALL, D - WALL, FLOOR_TOP, WALL_TOP + 1)
    shell = shell - rod_y(WINDOW_R, -1, WALL + 1, z=AX)
    for sx in (-1, 1):
        shell = shell - rod_z(HOLE_R, FLOOR_BOT - 1, FLOOR_TOP + 1, x=sx * LEG_PITCH / 2, y=HOLE_D)
        shell = shell - Manifold.sphere(DIMPLE_R, SEG).translate([sx * inner, D / 2, WALL_TOP - RIM_DEPTH / 2])
    # cradle: saddle for the body, keyed pocket for the rim
    cradle = box(-inner, inner, WALL - 0.01, RIM_BACK + 0.6, FLOOR_TOP - 0.01, AX)
    cradle = cradle - rod_y(BODY_R + 0.1, 0, RIM_BACK + 1, z=AX)
    pocket = rod_y(RIM_R + 0.1, RIM_BACK - RIM_T - 0.05, RIM_BACK + 0.15, z=AX)
    pocket = pocket ^ box(-RIM_FLAT - 0.1, 5, -5, 20, 0, 30)
    cradle = cradle - pocket
    # cable conduit up the back: two fins with a web, open to the rear
    fins = [box(x0, x0 + 0.6, D - 0.01, D + 2.0, PLATE_T - 0.1, FLOOR_BOT + 0.01) for x0 in (-1.15, 0.55)]
    web = box(-1.15, 1.15, D - 0.01, D + 0.4, PLATE_T - 0.1, FLOOR_BOT - 1.5)
    return union(legs + [shell, cradle, web] + fins)


def base():
    rec = cabinet().translate([0, FRONT, 0])
    emi = cabinet().translate([0, FRONT, 0]).rotate([0, 0, 180])
    plate = box(-PLATE_X, PLATE_X, PLATE_Y0, PLATE_Y1, 0, PLATE_T)
    plate = plate - box(-SLOT_HALF, SLOT_HALF, -(FRONT + D + 1.8), PLATE_Y1 + 1, -1, 2)
    return plate + emi + rec


def roof(gap):
    """Roof as printed: upside down, stepped top on the bed, rim and tab pointing up."""
    hw = W / 2
    inner = hw - WALL - gap
    cap = box(-hw - CAP_OVER, hw + CAP_OVER, -CAP_OVER, D + CAP_OVER, 0, CAP_T)
    cap = cap + box(-hw, hw, 0, D, -0.4, 0.01)  # stepped top
    rim = box(-inner, inner, WALL + gap, D - WALL - gap, CAP_T - 0.01, CAP_T + RIM_DEPTH)
    rim = rim - box(-inner + RIM_W, inner - RIM_W, WALL + gap + RIM_W, D - WALL - gap - RIM_W, 0, 10)
    bumps = [Manifold.sphere(BUMP_R, SEG).translate([sx * inner, D / 2, CAP_T + RIM_DEPTH / 2]) for sx in (-1, 1)]
    # tab rests on the LED body so it can't lift out of its holes
    tab_len = WALL_TOP - (AX + BODY_R) - 0.05
    tab = box(-0.6, 0.6, 2.0, 3.0, CAP_T - 0.01, CAP_T + tab_len)
    return union([cap, rim, tab] + bumps)


def gauge():
    """Bending gauge: LED in the groove, rim on the stop, bend legs over the edge, trim flush with the bottom."""
    h = AX - LEG_TIP
    g = box(-RIM_BACK - 1.5, BEND, -4, 4, 0, h)
    body = Manifold.cylinder(LED_LEN + 2, BODY_R + 0.1, BODY_R + 0.1, SEG).rotate([0, 90, 0]).translate([-RIM_BACK - 2, 0, h])
    rim = Manifold.cylinder(RIM_T + 0.1, RIM_R + 0.1, RIM_R + 0.1, SEG).rotate([0, 90, 0]).translate([-RIM_T - 0.05, 0, h])
    ledge = box(0.05, BEND + 1, -4.1, 4.1, h - 0.25, h + 1)
    return g - body - rim - ledge


def write_stl(m, path):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3]
    v = v - [0, 0, v[:, 2].min()]
    t = np.asarray(mesh.tri_verts)
    with open(path, "wb") as f:
        f.write(b"z-duino beam holder".ljust(80, b" "))
        f.write(struct.pack("<I", len(t)))
        for a, b, c in t:
            p0, p1, p2 = v[a], v[b], v[c]
            n = np.cross(p1 - p0, p2 - p0)
            l = np.linalg.norm(n)
            n = n / l if l else n
            f.write(struct.pack("<12fH", *n, *p0, *p1, *p2, 0))
    bb = v.max(0) - v.min(0)
    print(f"{path.name}: {len(t)} triangles, {bb[0]:.1f} x {bb[1]:.1f} x {bb[2]:.1f} mm, genus {m.genus()}")


ROOF_GAP = 0.10  # most FDM PLA prints click at this; try 0.15 if it jams


def plate_set():
    """Base plus two roofs beside it, one print."""
    r = roof(ROOF_GAP).translate([0, 0, 0.4])
    x = PLATE_X + 3 + W / 2 + CAP_OVER
    return base() + r.translate([x, -16, 0]) + r.translate([x, 2, 0])


def main():
    OUT.mkdir(exist_ok=True)
    write_stl(plate_set(), OUT / "beam-holder.stl")
    write_stl(gauge(), OUT / "led-bend-gauge.stl")


if __name__ == "__main__":
    main()
