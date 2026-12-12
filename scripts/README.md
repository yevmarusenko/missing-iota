# Reproduce the result

Run commands from the repository root. Use a fresh copy if testing changes. All default checks are local. The optional archive commands read public data and require internet access.

## No packages required

```sh
python3 -B verify.py
python3 -B verify.py --json
python3 -B -m unittest discover -s tests -v
```

Compare the output with [the displayed table](../evidence/expected.txt) and [the machine-readable record](../evidence/expected.json). The geometry test fails with a nonzero exit code when a required input disagrees. It leaves the shape of the letter, the printed attribution, the Silverman source and height open to human judgment. The [SHA-256 list](../evidence/checksums.sha256) covers the data, both versions of the figure and the interactive chart. Checksums establish file identity only.

## Look up the original data

[The source manifest](../evidence/sources.json) lists literal URLs, file fingerprints, dates and page locators. You can use these directly in a browser, API client or research agent. To run the public checks one at a time, use the commands below. No token is stored or required by the script. A host can limit access.

```sh
python3 scripts/sources.py hipparcos
python3 scripts/sources.py hyg
python3 scripts/sources.py silverman
python3 scripts/sources.py letter
python3 scripts/sources.py openalex
```

| Check | Source | Result to inspect |
|---|---|---|
| hipparcos | [NASA HEASARC compressed table](https://heasarc.gsfc.nasa.gov/FTP/heasarc/dbase/dump/heasarc_hipnewcat.tdat.gz) | All fields used from HIP 28734, 36046, 36393 and 36429 |
| hyg | [HYG v4.1](https://raw.githubusercontent.com/astronexus/HYG-Database/main/hyg/CURRENT/hygdata_v41.csv) | All 81 rows selected before comparing 79 candidates |
| silverman | [NASA SPDF file](https://spdf.gsfc.nasa.gov/pub/event_lists/other-event-lists/aaa_historical_aurora/misc/temp04.txt) | Fixed-width date and place matches, duplicate count and line 4525 |
| letter | [Nature HTML](https://www.nature.com/articles/005303c0) | Whether the numeral string is still present in source. Read the [printed page](https://dbc.wroc.pl/Content/3753/PDF/3885.pdf#page=7) separately. |
| openalex | [Letter](https://api.openalex.org/works/W4205505224?select=id,doi,title,cited_by_count) and [Sirks](https://api.openalex.org/works/W2046685193?select=id,doi,title,referenced_works,referenced_works_count) | Current counts, DOI matches and presence of the letter in the indexed references |

For a saved file add `--file PATH` to the first four commands. The first three compare SHA-256 before parsing. A new catalog version, line endings or even different gzip metadata can change a digest. Preserve the difference and inspect the actual data. Do not treat a blocked website as negative evidence.

For easier reading of the rotated Sirks tables the library supplies [upright p. 114](https://api.digitale-sammlungen.de/iiif/image/v2/bsb11046045_00130/290,238,1035,2010/680,/90/default.jpg) and [upright p. 116](https://api.digitale-sammlungen.de/iiif/image/v2/bsb11046045_00132/335,229,960,1980/680,/90/default.jpg) through the [IIIF service](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb11046045/manifest). Find the twelfth group. For an independent citation check compare [Crossref’s letter record](https://api.crossref.org/works/10.1038/005303c0) with [the Sirks record](https://api.crossref.org/works/10.1002/andp.18732250510) and the [saved index fields](../evidence/index-fields.json).

## Recompute mean sky positions and rebuild the chart

This optional step uses NumPy and PyERFA. Tested with Python 3.11, NumPy 2.4.6 and PyERFA 2.0.1.5. The offline checks above do not need these packages. Save the unmodified compressed Hipparcos table under `downloads` using its original name.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements.txt
.venv/bin/python scripts/epochs.py
.venv/bin/python scripts/chart.py downloads/heasarc_hipnewcat.tdat.gz --out sky.svg
```

On Windows use `.venv\Scripts\python.exe`. The first program recomputes all 36 epoch rows, the 79 comparisons and the angular separation of the two readings. The second verifies the catalog checksum, recalculates the positions and draws a [vector chart](../assets/gemini.svg). It uses an azimuthal equidistant projection with north up and east left at the center. The background includes Hipparcos stars down to magnitude 7.4. Emphasis on the four named stars indicates their role in the question. The figure is a sky diagram, with a browser-rendered PNG for the README. Fonts may differ across machines.

[The interactive page](../index.html) contains only the four named directions at each date and a marker for the quoted coordinates. Its local script calculates the angular distances again from those directions. The tests check that embedded coordinates agree with the CSV. The reference date control changes the catalog epoch, never the date on which the aurora occurred.
