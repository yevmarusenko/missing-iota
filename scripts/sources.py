#!/usr/bin/env python3
"""Compare public files against the evidence. Never executes retrieved content."""

import argparse
import csv
import gzip
import hashlib
import io
import json
import sys
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify import HIP, EVIDENCE, table, require

REF = json.loads((EVIDENCE / "sources.json").read_text(encoding="utf-8"))
ALLOWED = {
    "heasarc.gsfc.nasa.gov",
    "spdf.gsfc.nasa.gov",
    "raw.githubusercontent.com",
    "www.nature.com",
    "api.openalex.org",
}
LIMIT = 50_000_000


def get(url):
    src = urlparse(url)
    require(src.scheme == "https" and src.netloc in ALLOWED, "Unknown host")
    rq = Request(
        url, headers={"User-Agent": "Missing-Iota/1.0 (public astronomy source check)"}
    )
    with urlopen(rq, timeout=55) as f:
        require(urlparse(f.url).scheme == "https", "No insecure redirects")
        data = f.read(LIMIT + 1)
    require(len(data) <= LIMIT, "Unexpected response size")
    return data


def silverman(data):
    raw = data.decode("ascii").splitlines()
    records = [(n, v) for n, v in enumerate(raw, 1) if v.strip()]
    day = [
        (n, j, v)
        for j, (n, v) in enumerate(records, 1)
        if v[:17].split() == ["1872", "2", "4"]
    ]
    require(
        (len(records), len(day), len({v for n, j, v in day})) == (9317, 214, 213),
        "Day or file counts changed",
    )
    require(sum("ST. LEONARDS" in v for n, v in records) == 1, "Place count changed")
    letters = table(EVIDENCE / "letters.csv")
    saved = table(EVIDENCE / "candidate-links.csv")
    require(len(letters) == 9 and len(saved) == 10, "Unexpected comparison count")
    results = []
    for entry in letters:
        for n, j, v in day:
            if v[17:37].strip() == entry["archive_label"]:
                results.append(
                    dict(
                        date="1872-02-04",
                        line=str(n),
                        record=str(j),
                        region=v[37:52].strip(),
                        doi="10.1038/" + entry["article"],
                        **entry,
                    )
                )
    require(saved == results, "Recheck the issue and the fixed-width rows")
    focus = [r for r in results if r["article"] == "005303c0"]
    require(len(focus) == 1 and focus[0]["line"] == "4525", "Recheck target row")
    return "St Leonards at line 4525. Date and locality only."


def hipparcos(data):
    # The hash is checked before decompression.
    observed = {}
    with gzip.open(io.BytesIO(data), "rt", encoding="latin1") as f:
        for line in f:
            if line.startswith("line[1]"):
                keys = line.split("=")[1].split()
            if line.startswith("<DATA>"):
                break
        for line in f:
            values = line.split("|")
            if values[0].isdigit() and int(values[0]) in HIP.values():
                observed[int(values[0])] = dict(zip(keys, values))
    for r in table(EVIDENCE / "hipparcos.csv"):
        raw = observed[HIP[int(r["flam"])]]
        require(
            all(raw[k] == v for k, v in r.items() if k != "flam"), "HIP rows differ"
        )
    return "Four Hipparcos rows agree field by field."


def hyg(data):
    input_rows = csv.DictReader(io.StringIO(data.decode("utf-8")))
    subset = table(EVIDENCE / "hyg-subset.csv")
    actual = [
        {k: r[k] for k in subset[0]}
        for r in input_rows
        if r["con"] == "Gem" and (r["flam"] or r["bayer"])
    ]
    require(actual == subset, "HYG sample changed")
    return "All 81 selected Gemini entries agree."


def openalex():
    a, b = [json.loads(get(REF["openalex"][k])) for k in ("letter", "sirks")]
    for row, ident in [(a, "letter"), (b, "sirks")]:
        require(row["doi"].lower().endswith(REF[ident]["doi"].lower()), "DOI mismatch")
    return {
        "letter_cited_by_count": a.get("cited_by_count"),
        "sirks_referenced_works_count": b.get("referenced_works_count"),
        "letter_in_sirks_list": a["id"] in b.get("referenced_works", []),
    }


def check(name, file=None):
    if name == "openalex":
        require(not file, "The index query uses two live endpoints")
        return openalex()
    if name == "letter":
        data = file.read_bytes() if file else get(REF["letter"]["url"])
        return {
            "original_numeric_string_present": REF["letter"]["text_as_seen"].encode()
            in data,
            "inspect_in_browser": True,
        }
    src = REF[name]
    data = file.read_bytes() if file else get(src["table"])
    digest = hashlib.sha256(data).hexdigest()
    require(
        digest == src["sha256"],
        f"{name} source changed or unavailable, SHA-256 {digest}",
    )
    return {
        "sha256": digest,
        "check": {"silverman": silverman, "hipparcos": hipparcos, "hyg": hyg}[name](
            data
        ),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "source", choices=["letter", "openalex", "silverman", "hipparcos", "hyg"]
    )
    parser.add_argument(
        "--file", type=Path, help="Use an already downloaded input instead of HTTPS"
    )
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.source, args.file), indent=2))
    except (OSError, ValueError, KeyError, UnicodeError) as e:
        print(f"Source unavailable or changed. Check manually. {e}", file=sys.stderr)
        sys.exit(1)
