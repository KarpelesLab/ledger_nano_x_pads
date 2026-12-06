"""Write display.js for viewer3d.html: an approximate 3D model of the OLED display module, mounted over the
back of the board as in the Nano X, its flex plugged into the BTB connector.

Sizes are measured on the module (see DISPLAY.md, Mechanical): glass 32 x 14 x 1.25 mm, polariser 28.6 mm
wide, front glass 0.5 mm, flex 11.45 mm wide and 6.25 mm long past the glass, flush with the glass's top
edge, metal plate 4.5 x 9.15 mm, flush with the flex's bottom edge, so centred on the glass's height, with a
tab above it holding a round hole (img/display/front.jpg). The rest is inferred, so the placement is approximate
(about a millimetre):

  - the header sits behind the plate, centred on the glass's height, and lands on the centre of the board's BTB
    connector, which is centred on the board's width: so the display is centred on the board too;
  - the glass stands 1.5 mm off the board: Specimen B's implant fits a 1.3 mm modem module between them;
  - the controller die and the flex bond sit on the back of the front glass's uncovered strip, as seen through
    it under the microscope (img/display/glass_bond.jpg).

Directions are as in the photos of the module: seen from its front, which faces away from the board's back,
with the flex on the right. That is also how the back photo sees the board, so the module's u (along the
glass's width, from its left edge) runs along photo x, and v (down from its top edge) along photo y.
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nanox_data as d  # noqa: E402
from implants import BOT, xy  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
S = d.PX_PER_MM

GLASS_W, GLASS_H = 32.0, 14.0
POL_W = 28.6
FLEX_W, FLEX_LEN = 11.45, 6.25
PLATE_W, PLATE_H = 4.5, 9.15
# the plate: flush with the flex's bottom edge, its right edge .2 mm short of the flex's end (front.jpg)
PLATE_U1 = GLASS_W + FLEX_LEN - .2
PLATE_V0 = FLEX_W - PLATE_H
# where the header's centre sits on the module (u, v): behind the plate, centred on the glass's height (the plate
# flush with the flex's bottom edge is centred to within 0.13 mm, inside the measurements' error); and where it
# lands on the board: the BTB's centre, itself 0.14 mm from the board's centreline
HEADER = (PLATE_U1 - PLATE_W / 2, GLASS_H / 2)
BTB_CENTRE_PX = (4542, 1420)

# heights off the board's back face, mm: the stack from the board outwards
GAP = 1.5                      # board to the back glass
BACK_GLASS = .45               # slightly thinner than the front glass
OLED = .05
FRONT_GLASS = .5
POLARISER = .25                # the whole stack is 1.25 mm
MATED = .8                     # BM20 mated height: board to the flex over the header
FLEX_T, PLATE_T = .1, .15


def at(u, v):
    """Module mm to back-photo pixels."""
    ox = BTB_CENTRE_PX[0] / S - HEADER[0]
    oy = BTB_CENTRE_PX[1] / S - HEADER[1]
    return [(ox + u) * S, (oy + v) * S]


def rect(u0, v0, u1, v1):
    return [xy(*at(u, v)) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]


def z(h0, h1):
    """Heights off the board's back face to viewer z, low to high."""
    return sorted([round(BOT - h0, 3), round(BOT - h1, 3)])


def model():
    out = []
    glass = "#a9c2c8"
    h = GAP
    out.append(dict(t="slab", poly=rect(0, 0, POL_W, GLASS_H), z=z(h, h + BACK_GLASS), color=glass, opacity=.35,
                    title="Back glass", notes="Seals the OLED layer onto the front glass; it stops short of the strip "
                    "where the controller and the flex sit"))
    h += BACK_GLASS
    out.append(dict(t="slab", poly=rect(.4, .4, POL_W - .4, GLASS_H - .4), z=z(h, h + OLED), color="#1c1d24",
                    title="OLED layer", notes="128 x 64 monochrome pixels between the two glasses"))
    h += OLED
    front = h
    out.append(dict(t="slab", poly=rect(0, 0, GLASS_W, GLASS_H), z=z(h, h + FRONT_GLASS), color=glass, opacity=.35,
                    title="Front glass", notes="32 x 14 mm, 0.5 mm thick; the panel's substrate, carrying the controller "
                    "die and the flex on its uncovered strip"))
    h += FRONT_GLASS
    out.append(dict(t="slab", poly=rect(0, 0, POL_W, GLASS_H), z=z(h, h + POLARISER), color="#0b0c10",
                    title="OLED display (SSD1312, 128 x 64)", notes="The Nano X's screen: a 32 x 14 mm passive-matrix "
                    "OLED glass, 1.25 mm thick with its polariser, facing out of the back of the board. "
                    "Placement approximate, see DISPLAY.md"))
    # under the front glass's uncovered strip: the controller die, then the flex bonded beside it
    out.append(dict(t="slab", poly=rect(POL_W + .8, 4, POL_W + 1.9, 10), z=z(front - .3, front), color="#30323a",
                    title="SSD1312 controller", notes="The display controller, a bare die bonded to the glass "
                    "(chip on glass), seen through the front glass"))
    out.append(dict(t="slab", poly=rect(POL_W + 2.2, 0, GLASS_W, FLEX_W), z=z(front - FLEX_T, front), color="#2a2418",
                    title="Display flex", notes="Bonded to the glass beside the controller with about 30 fingers"))
    # the flex steps down from the glass to the header in the BTB connector, then runs on under the plate
    flex_title = "Display flex"
    flex_notes = ("11.45 mm wide, carries the Hirose BM20B(0.8)-16DP header that plugs into the board's BTB "
                  "receptacle; see DISPLAY.md for the pinout")
    top_h = front - FLEX_T / 2
    low_h = MATED + FLEX_T / 2
    end = GLASS_W + FLEX_LEN
    path = [(GLASS_W, top_h), (GLASS_W + .5, top_h - .15), (GLASS_W + 1.2, (top_h + low_h) / 2),
            (GLASS_W + 1.9, low_h + .15), (GLASS_W + 2.4, low_h), (end, low_h)]
    _, y0 = xy(*at(0, 0))
    _, y1 = xy(*at(0, FLEX_W))
    out.append(dict(t="ribbon", along="x", y=sorted([y0, y1]),
                    path=[[round(xy(*at(u, 0))[0], 3), round(BOT - hh, 3)] for u, hh in path],
                    color="#2a2418", title=flex_title, notes=flex_notes))
    # the metal plate that stiffens the flex over the header, and the tab above it with its round hole: from
    # front.jpg, the tab spans the flex's top 2.3 mm, about 1 mm further towards the glass than the plate
    pu0 = PLATE_U1 - PLATE_W
    pz = z(MATED + FLEX_T, MATED + FLEX_T + PLATE_T)
    out.append(dict(t="slab", poly=rect(pu0, PLATE_V0, PLATE_U1, FLEX_W), z=pz, color="#c9c9c6", metal=True,
                    title="Stiffener plate", notes="Metal plate on the flex, behind the connector header; "
                    "4.5 x 9.15 mm, flush with the flex's bottom edge"))
    hole_c = (pu0 + PLATE_W / 2 - .3, 1.0)
    hole = [xy(*at(hole_c[0] + .6 * math.cos(a), hole_c[1] + .6 * math.sin(a))) for a in (k * math.pi / 8 for k in range(16))]
    out.append(dict(t="slab", poly=rect(pu0 - 1.0, 0, PLATE_U1 - .4, PLATE_V0), holes=[hole], z=pz, color="#c9c9c6",
                    metal=True, title="Stiffener plate", notes="Tab of the plate above the connector, with a round "
                    "hole"))
    return out


def main():
    data = {"name": "Display module", "parts": model(),
            "summary": "The OLED display module over the back of the board, its flex plugged into the BTB connector. "
                       "Sizes measured on the module; its placement is approximate"}
    path = os.path.join(HERE, "display.js")
    with open(path, "w") as f:
        f.write("// Approximate 3D model of the Nano X's OLED display module, for viewer3d.html.\n")
        f.write("// Generated by display.py from the module's measurements; see that file for what is inferred.\n")
        f.write("window.DISPLAY_MODULE = " + json.dumps(data, separators=(",", ":"), ensure_ascii=False) + ";\n")
    print("wrote", path, len(data["parts"]), "parts")


if __name__ == "__main__":
    main()
