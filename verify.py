#!/usr/bin/env python3
"""Read-only verification of the Missing Iota evidence tables. Python 3.9+."""

import argparse
import csv
import json
import math
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
EVIDENCE = BASE / "evidence"
HIP = {1: 28734, 60: 36046, 64: 36393, 65: 36429}
PAIRS = ((60, 64), (60, 65), (1, 64), (1, 65), (1, 60), (64, 65))
YEARS = (1800, 1825, 1850, 1860, 1870, 1872.096966, 1875, 1900, 2000)
DATE = YEARS[5]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def table(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def unit(ra_deg, dec_deg):
    a, d = map(math.radians, (ra_deg, dec_deg))
    return math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)


def gap(a, b):
    """Spherical separation from chord length. Stable for small angles."""
    chord = math.dist(a, b)
    require(math.isfinite(chord) and chord <= 2.0000001, "Invalid sky positions")
    return math.degrees(2 * math.asin(min(1.0, chord / 2)))


def motion(ra, dec, east_mas, north_mas, dt):
    """Linear proper motion on the tangent plane, followed by normalization."""
    a, d = map(math.radians, (ra, dec))
    east = (-math.sin(a), math.cos(a), 0)
    north = (-math.cos(a) * math.sin(d), -math.sin(a) * math.sin(d), math.cos(d))
    factor = math.radians(dt / 3_600_000)
    vector = [
        x + factor * (east_mas * y + north_mas * z)
        for x, y, z in zip(unit(ra, dec), east, north)
    ]
    return tuple(x / math.hypot(*vector) for x in vector)


def british(row, years=0):
    """Convert hours and north polar distance. Optional fixed annual rates."""

    def f(key):
        return float(row[key])

    ds = years * (f("ra_precession_s_per_year") + f("ra_motion_s_per_year"))
    dn = years * (f("npd_precession_arcsec_per_year") + f("npd_motion_arcsec_per_year"))
    ra = 15 * (f("ra_h") + f("ra_m") / 60 + (f("ra_s") + ds) / 3600)
    dec = 90 - f("npd_deg") - f("npd_arcmin") / 60 - (f("npd_arcsec") + dn) / 3600
    return unit(ra, dec)


def hip_position(row, year):
    return motion(
        float(row["ra"]),
        float(row["dec"]),
        float(row["pm_ra"]),
        float(row["pm_dec"]),
        year - 1991.25,
    )


def check_alternatives(folder):
    rows = table(folder / "hyg-subset.csv")
    require(len(rows) == 81, "Unexpected HYG sample")

    def position(row):
        return motion(
            float(row["ra"]) * 15,
            float(row["dec"]),
            float(row["pmra"] or 0),
            float(row["pmdec"] or 0),
            DATE - 2000,
        )

    anchors = [position(r) for r in rows if r["flam"] in ("64", "65")]
    require(len(anchors) == 2, "Missing HYG anchors")
    results = []
    for r in rows:
        if r["flam"] in ("64", "65"):
            continue
        point = position(r)
        results.append((max(gap(point, v) for v in anchors), r["hip"], r["flam"]))
    results.sort()
    saved = table(folder / "comparison.csv")
    require(len(saved) == len(results), "Wrong comparison count")
    for (angle, hip, star), r in zip(results, saved):
        require(
            (hip, star) == (r["hip"], r["flam"])
            and abs(float(r["larger_gap"]) - angle) < 0.000002,
            "HYG ranking changed",
        )
    return [star for angle, hip, star in results if angle < 2]


def verify(folder=EVIDENCE):
    h = table(folder / "hipparcos.csv")
    require(
        len(h) == 4 and {int(r["flam"]): int(r["hip_number"]) for r in h} == HIP,
        "Unexpected star identifiers",
    )
    old = table(folder / "british-1845.csv")
    require(
        [r["number"] for r in old] == ["1938", "2442", "2467", "2469"],
        "Check the four British Association rows",
    )
    require(
        [r["name"] for r in old] == ["1 Gem", "60 Gem (ι)", "64 Gem", "65 Gem"],
        "Check the names on the 1845 rows",
    )
    historic = dict(zip(HIP, map(british, old)))
    directions = table(folder / "epochs.csv")
    require(len(directions) == 36, "Incomplete date grid")
    reported = unit(15 * (7 + 20 / 60), 28)
    for year in YEARS:
        native = {int(r["flam"]): hip_position(r, year) for r in h}
        saved = {int(r["flam"]): r for r in directions if float(r["year"]) == year}
        require(saved.keys() == HIP.keys(), f"Incomplete reference year {year}")
        points = {k: unit(float(r["ra"]), float(r["dec"])) for k, r in saved.items()}
        for k, v in points.items():
            for field, ref in (
                ("to_report", reported),
                ("to_64", points[64]),
                ("to_65", points[65]),
            ):
                require(
                    abs(gap(v, ref) - float(saved[k][field])) < 0.000003,
                    f"Table mismatch for {year} / {k} / {field}",
                )
        for a, b in PAIRS:
            require(
                abs(gap(native[a], native[b]) - gap(points[a], points[b])) < 0.000003,
                f"Rotated and unrotated gaps disagree for {year}, {a}, {b}",
            )
        for k in (64, 65):
            require(
                gap(native[60], native[k]) < 0.92 and gap(native[1], native[k]) > 19.77,
                f"Epoch check failed for {year} / {k}",
            )
        if year == DATE:
            current = native
            nominal = {str(n): round(gap(v, reported), 6) for n, v in points.items()}
            for k, r in zip(HIP, old):
                require(
                    abs(gap(british(r, 22), reported) - nominal[str(k)]) < 0.002,
                    "Historical annual rates disagree",
                )
    comparisons = [
        {
            "a": a,
            "b": b,
            "british_1850_deg": round(gap(historic[a], historic[b]), 6),
            "hipparcos_1872_deg": round(gap(current[a], current[b]), 6),
        }
        for a, b in PAIRS
    ]
    require(
        [round(q["hipparcos_1872_deg"], 3) for q in comparisons]
        == [0.857, 0.907, 19.774, 19.844, 18.938, 0.228],
        "Chart values disagree",
    )
    require(
        [round(q["british_1850_deg"], 3) for q in comparisons]
        == [0.856, 0.907, 19.773, 19.845, 18.938, 0.229],
        "Historical distances changed",
    )
    rivals = check_alternatives(folder)
    require(rivals == ["60", "59", "69"], "Two-degree comparison set changed")
    return {
        "case": "10.1038/005303c0",
        "geometry": "pass",
        "epochs_checked": len(YEARS),
        "distances": comparisons,
        "to_reported_direction_1872_deg": nominal,
        "hyg_within_two_degrees": rivals,
        "glyph": "requires visual inspection",
        "sirks_attribution": "requires visual inspection",
        "silverman_source": "unresolved",
        "height": "undetermined",
    }


def report(result):
    lines = ["Star pair         1850 table     1872 Hipparcos   (degrees)"]
    for row in result["distances"]:
        pair = f"{row['a']:>2} to {row['b']:>2}"
        lines.append(
            f"{pair:16}{row['british_1850_deg']:>12.3f}{row['hipparcos_1872_deg']:>17.3f}"
        )
    lines.extend(
        [
            "PASS  Geometry checked at nine reference dates.",
            "Within two degrees of both stars in the HYG sample: 60, 59, 69.",
            "Inspect the type and the Sirks tables by eye. The origin of the Silverman row is unresolved.",
        ]
    )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="machine-readable results")
    args = parser.parse_args()
    try:
        result = verify()
        print(json.dumps(result, indent=2) if args.json else report(result))
        return 0
    except (ValueError, KeyError, OSError, TypeError) as e:
        print(
            json.dumps({"geometry": "fail", "error": str(e)})
            if args.json
            else f"FAIL  {e}",
            file=sys.stderr,
        )
        return 1


if __name__ == "__main__":
    sys.exit(main())
