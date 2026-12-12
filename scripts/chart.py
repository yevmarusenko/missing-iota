"""Draw a genuine star field from the Hipparcos reduction used in our verification."""

import math, gzip, html, hashlib
from pathlib import Path
import numpy as np
import argparse, json
import epochs as sky
from verify import verify

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("catalog", type=Path, help="heasarc_hipnewcat.tdat.gz")
parser.add_argument("--out", type=Path, default=Path("sky.svg"))
args = parser.parse_args()
verify()
sky.run()
rows = [r for r in sky.read("epochs.csv") if r["year"].startswith("1872")]
stars = {r["flam"]: sky.unit(float(r["ra"]), float(r["dec"])) for r in rows}
assert len(stars) == 4
yr = float(rows[0]["year"])
h = args.catalog
digest = json.loads((sky.D / "sources.json").read_text())["hipparcos"]["sha256"]
if hashlib.sha256(h.read_bytes()).hexdigest() != digest:
    raise ValueError("Unexpected catalog version. Verify the source before rebuilding.")


def geom(ra0, dec0, x0, y0, scale):
    a, d = np.radians([ra0, dec0])
    east = np.array([-np.sin(a), np.cos(a), 0])
    north = np.array([-np.cos(a) * np.sin(d), -np.sin(a) * np.sin(d), np.cos(d)])
    center = sky.unit(ra0, dec0)

    def project(v):
        # Azimuthal equidistant. North up, east to the left at the center.
        dist = math.acos(max(-1, min(1, np.dot(v, center))))
        k = scale * 180 / math.pi * (dist / math.sin(dist) if dist else 1)
        return (x0 - k * np.dot(v, east), y0 - k * np.dot(v, north))

    return project


def load_background():
    with gzip.open(h, "rt", encoding="latin1") as f:
        for ln in f:
            if ln.startswith("line[1]"):
                keys = ln.split("=")[1].split()
            if ln.startswith("<DATA>"):
                break
        for ln in f:
            if not ln[0].isdigit():
                continue
            r = dict(zip(keys, ln.split("|")))
            if (
                not r["hip_mag"]
                or float(r["hip_mag"]) > 7.4
                or r["hip_number"] in {"28734", "36046", "36393", "36429"}
            ):
                continue
            if 80 < float(r["ra"]) < 121 and 15 < float(r["dec"]) < 37:
                yield sky.hip(r, yr), float(r["hip_mag"])


p = geom(99.6, 26.0, 800, 491, 60.0)
bkg = list(load_background())
names = {n: p(v) for n, v in stars.items()}

blue = "#112d42"
paper = "#fffefb"
skycolor = "#7ce4cd"
muted = "#496074"
ink = "#132c40"
out = [
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1170" width="1600" height="1170" role="img" aria-labelledby="title desc"><title id="title">One mark, two stars</title><desc id="desc">The two readings of the 1872 letter are nearly 19 degrees apart. Only iota lies within one degree of both 64 and 65 Geminorum.</desc>'
]


def add(s):
    out.append(s)


def rect(x, y, w, h, c):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')


def line(u, v, color, width=2, attr=""):
    add(
        f'<path d="M{u[0]:.2f} {u[1]:.2f}L{v[0]:.2f} {v[1]:.2f}" fill="none" stroke="{color}" stroke-width="{width}" {attr}/>'
    )


def circle(x, y, r, c, stroke="none", width=0, alpha=1):
    add(
        f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{c}" stroke="{stroke}" stroke-width="{width}" opacity="{alpha:.2f}"/>'
    )


def label(
    x,
    y,
    s,
    size=30,
    c=ink,
    weight=400,
    anchor="start",
    family="Arial, Helvetica, sans-serif",
    extra="",
):
    add(
        f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}" font-family="{family}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{html.escape(s)}</text>'
    )


rect(0, 0, 1600, 1170, paper)
label(
    70,
    67,
    "ST LEONARDS     /     4 FEBRUARY 1872",
    26,
    muted,
    700,
    extra='letter-spacing="3"',
)
label(1530, 67, "GEMINI", 26, muted, 700, "end", extra='letter-spacing="3"')
label(65, 157, "One mark, two stars", 91, ink, 400, family="Georgia, serif")
label(
    70, 221, "Did an aurora witness mean the number 1 or the Greek letter iota (ι)?", 42
)
rect(0, 266, 1600, 448, blue)
add(
    '<defs><clipPath id="panel"><rect x="0" y="266" width="1600" height="448"/></clipPath></defs><g clip-path="url(#panel)">'
)
for v, m in bkg:
    x, y = p(v)
    if -5 < x < 1605 and 259 < y < 720:
        circle(
            x,
            y,
            max(0.9, 1 + (0.70 * (7.4 - m))),
            "#dcecf6",
            alpha=min(0.93, 0.37 + 0.14 * (7.4 - m)),
        )
for i, (x, y) in names.items():
    circle(x, y, 13 if i == "60" else 7, blue, blue, 0)
    circle(x, y, 8 if i == "60" else 5.3, skycolor if i == "60" else "white")
u, z = names["60"], names["1"]


def between(a, b, r):
    x, y = np.subtract(b, a)
    return a + np.array([x, y]) * r / np.hypot(x, y)


line(between(u, z, 21), between(z, u, 24), "#90b4c8", 2, 'stroke-dasharray="8 8"')
circle(*u, 16, "none", skycolor, 2.5)
circle(*z, 16, "none", "white", 2.5)
add("</g>")
line((u[0], u[1] + 20), (u[0], u[1] + 65), skycolor, 2)
label(
    u[0] - 10,
    u[1] + 112,
    "ι Geminorum",
    46,
    skycolor,
    700,
    family="Georgia,serif",
    extra='paint-order="stroke" stroke="#112d42" stroke-width="5"',
)
label(u[0] - 10, u[1] + 155, "Iota · also called 60 Gem", 28, "#d9eaf2")
label(
    z[0] + 12,
    z[1] - 140,
    "1 Geminorum",
    46,
    "white",
    700,
    "end",
    family="Georgia,serif",
    extra='paint-order="stroke" stroke="#112d42" stroke-width="5"',
)
label(z[0] + 12, z[1] - 98, "One", 28, "#d9eaf2", 400, "end")
line((z[0], z[1] - 76), (z[0], z[1] - 20), "white", 2)
a = names["64"]
b = names["65"]
line((a[0] - 6, a[1] - 6), (a[0] - 36, a[1] - 23), "#cbdde7", 2)
line((b[0] - 6, b[1] + 6), (b[0] - 29, b[1] + 39), "#cbdde7", 2)
label(a[0] - 43, a[1] - 14, "64", 31, "white", 700, "end")
label(b[0] - 36, b[1] + 55, "65", 31, "white", 700, "end")
sep = sky.gap(stars["1"], stars["60"])
xc = (u[0] + z[0]) / 2
yc = (u[1] + z[1]) / 2
rect(xc - 110, yc - 35, 220, 70, blue)
label(xc, yc + 16, f"{sep:.2f}°", 49, "white", 700, "middle")
label(70, 670, "North up  ·  East left", 26, "#d9eaf2")
line((1240, 320), (1480, 320), "white", 2)
for x in range(1240, 1481, 60):
    line((x, 312), (x, 328), "white", 2)
label(1496, 329, "4°", 27, "white")
label(70, 799, "Distance across the sky", 42, ink, 700)
label(1110, 800, "To 64 Gem", 33, muted, 600, "end")
label(1530, 800, "To 65 Gem", 33, muted, 600, "end")
for y in [829, 921, 1013]:
    line((70, y), (1530, y), "#c5d0d6", 2)
for n, y, s in [("60", 891, "ι Geminorum  (iota)"), ("1", 981, "1 Geminorum  (one)")]:
    label(70, y, s, 44, ink, 500, family="Georgia,serif")
    for r, x in [("64", 1110), ("65", 1530)]:
        gap = sky.gap(stars[n], stars[r])
        label(
            x,
            y,
            f"{gap:.3f}°",
            44,
            ink,
            600,
            "end",
            extra='style="font-variant-numeric:tabular-nums"',
        )
label(
    70,
    1076,
    "Of these two, only iota lies within 1° of both 64 and 65 Geminorum.",
    38,
    ink,
    400,
)
label(
    70,
    1133,
    "Nature 5, 303 (1872)   ·   ESA Hipparcos, van Leeuwen (2007) via HEASARC   ·   Positions calculated for 1872",
    25,
    muted,
)
add("</svg>")
args.out.write_text("\n".join(out), encoding="utf-8")
print("Wrote", args.out)
