"""Cross-check four stars from Hipparcos using ERFA / IAU 2006.
The HYG comparison uses its own J2000 coordinates and proper motions.
Requires numpy, pyerfa. Run from any directory."""

import csv, sys
from pathlib import Path
import erfa, numpy as np

D = Path(__file__).resolve().parents[1] / "evidence"
sys.path.insert(0, str(D.parent))


def read(fn):
    with (D / fn).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def propagate(ra, dec, ma, md, epoch, year):
    a, d = np.deg2rad([ra, dec])
    east = np.array([-np.sin(a), np.cos(a), 0])
    north = np.array([-np.cos(a) * np.sin(d), -np.sin(a) * np.sin(d), np.cos(d)])
    v = erfa.s2c(a, d) + (year - epoch) * np.deg2rad(1 / 3600000) * (
        ma * east + md * north
    )
    rot = erfa.pmat06(*erfa.epj2jd(year))
    return erfa.rxp(rot, v / np.linalg.norm(v))


def hip(row, y):
    return propagate(
        *(float(row[k]) for k in ("ra", "dec", "pm_ra", "pm_dec")), 1991.25, y
    )


def hyg(row, y):
    return propagate(
        15 * float(row["ra"]),
        float(row["dec"]),
        float(row["pmra"] or 0),
        float(row["pmdec"] or 0),
        2000,
        y,
    )


def coord(v):
    return np.rad2deg(erfa.c2s(v))


def gap(v, u):
    return float(np.rad2deg(erfa.sepp(v, u)))


def num(v):
    return round(float(v), 6)


def unit(a, d):
    return erfa.s2c(*np.deg2rad([a, d]))


def run():
    target = unit(110, 28)
    date = erfa.epj(2400000.5, erfa.cal2jd(1872, 2, 4)[1] + 22 / 24)
    years = [1800, 1825, 1850, 1860, 1870, date, 1875, 1900, 2000]
    data = read("hipparcos.csv")
    result = []
    for y in years:
        p = {r["flam"]: hip(r, y) for r in data}
        for k, v in p.items():
            a, d = coord(v)
            result.append(
                dict(
                    year=num(y),
                    flam=k,
                    ra=num(a),
                    dec=num(d),
                    to_report=num(gap(v, target)),
                    to_64=num(gap(v, p["64"])),
                    to_65=num(gap(v, p["65"])),
                )
            )
        assert max(gap(p["60"], p[k]) for k in ["64", "65"]) < 2
        assert min(gap(p["1"], p[k]) for k in ["64", "65"]) > 10
        if y == date:
            print("Approximate epoch", date)
            print("gap between readings", gap(p["1"], p["60"]))
            assert all(coord(v)[1] > 28 for k, v in p.items() if k != "1")
    for k, r in zip(result, read("epochs.csv")):
        if any(str(k[n]) != r[n] for n in k):
            raise ValueError(f"Recomputed epoch differs: {k}")
    print("All 36 mean directions match to the printed precision.")
    data = read("hyg-subset.csv")
    ref = {r["flam"]: hyg(r, date) for r in data if r["flam"] in ["64", "65"]}
    pairs = []
    for r in data:
        if r["flam"] in ("64", "65"):
            continue
        v = hyg(r, date)
        d, e = gap(v, ref["64"]), gap(v, ref["65"])
        pairs.append(
            dict(
                hip=r["hip"],
                hr=r["hr"],
                flam=r["flam"],
                bayer=r["bayer"],
                mag=r["mag"],
                to_report=num(gap(target, v)),
                to_64=num(d),
                to_65=num(e),
                larger_gap=num(max(d, e)),
            )
        )
    pairs.sort(key=lambda r: r["larger_gap"])
    for k, r in zip(pairs, read("comparison.csv")):
        if any(str(k[n]) != r[n] for n in k):
            raise ValueError(f"Recomputed HYG direction differs: {k}")
    print("All 79 HYG rankings and directions match.")


if __name__ == "__main__":
    from verify import verify

    verify()
    run()
