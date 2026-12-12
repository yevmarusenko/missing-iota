# Reading the evidence

[Back to the story](../README.md) · [Source addresses and checksums](sources.json) · [Verification commands](../scripts/README.md)

The observation took place on **4 February 1872**. The letter is dated **12 February**. It was published on **15 February**. Use the first date when searching for the display.

| Question | What we can check | What remains open |
|---|---|---|
| What does the online page say? | The [HTML](https://www.nature.com/articles/005303c0) displayed the numeral 1 in our check. | When or how the web reading arose. |
| What was printed? | The short stroke in the [scan, p. 303](https://dbc.wroc.pl/Content/3753/PDF/3885.pdf#page=7) looks like ι. The star group makes sense with that reading. | Damaged type, another mark or a mismatch with the manuscript. |
| Did another astronomer use the report? | [Sirks, p. 114](https://www.digitale-sammlungen.de/en/view/bsb11046045?page=130) names the initials, town and journal. His table repeats the direction. | He gives no spelling for the star and no personal reply has been established. |
| Does the NASA-hosted list contain a match? | [Line 4525](https://spdf.gsfc.nasa.gov/pub/event_lists/other-event-lists/aaa_historical_aurora/misc/temp04.txt) has the same place and date. | Source lineage. There is no unidentified-object flag. |

## 1 · Compare the type before looking up the stars

In [volume 5, issue 120](https://www.nature.com/nature/volumes/5/issues/120), five contributions on page 303 share a title. Use the right column and signature **J. E. H. P.** The [publisher’s PDF](https://www.nature.com/articles/005303c0.pdf) and [issue scan](https://dbc.wroc.pl/Content/3753/PDF/3885.pdf#page=7) show the same printing. The repeated numeral in page metadata is also one reading. Count neither as additional witnesses.

* The disputed mark looks short, leans right and has a small foot. Compare the numeral 1 in the first line and in the date. Check whether you can see a dot, an ascender or damage.
* [The previous page](https://dbc.wroc.pl/Content/3753/PDF/3885.pdf#page=6) uses Greek letters to name stars. [Page 315](https://dbc.wroc.pl/Content/3753/PDF/3885.pdf#page=19) has italic Latin i and l together in *Papilio* in the right column. Compare the dots and the tall l.
* [The 3 October issue](https://dbc.wroc.pl/Content/13989/PDF/15654.pdf#page=15) prints the word γνῶθι in the lower left of G. F. Rodwell’s article. Its last letter is iota. This comparison uses another volume and another subject. We found no confirmed second astronomical iota in the February issue.

The mark and the compact grouping point in the same direction. A second contemporary printing, the author’s chart or a manuscript with an explicit different name could change the interpretation. Nothing here attributes the difference to a particular person or transcription process.

## 2 · Use a star catalog older than the letter

In the [1845 British Association catalog](https://archive.org/details/catalogueofstars00britrich), the positions are for 1 January **1850**. Match entry numbers across facing pages. Carry the hour down from the last printed value and read a decimal comma as a point. The catalog uses north polar distance. Subtract it from 90° for declination. Multiply right ascension in hours by 15 for degrees.

| Star | Entry | Right ascension | North polar distance |
|---|---:|---|---|
| 1 Gem | [1938](https://archive.org/details/catalogueofstars00britrich/page/n191/mode/2up) | 5h 55m 00.27s | 66° 44′ 02.4″ |
| 60 Gem · ι | [2442](https://archive.org/details/catalogueofstars00britrich/page/n213/mode/2up) | 7h 16m 24.37s | 61° 54′ 32.1″ |
| 64 Gem | [2467](https://archive.org/details/catalogueofstars00britrich/page/n213/mode/2up) | 7h 19m 59.26s | 61° 34′ 38.6″ |
| 65 Gem | [2469](https://archive.org/details/catalogueofstars00britrich/page/n213/mode/2up) | 7h 20m 28.71s | 61° 46′ 45.2″ |

Using just [those four transcribed rows](british-1845.csv), the greatest separation in the three-star group is 0.907° with iota and 19.845° with the numeral. The previous modern result was known before this lookup. The calculation is independent of modern astrometry. Our selection of the rows was informed by it.

A second check adds 22 times the printed sum of annual precession and proper motion in each coordinate. Right ascension rates are seconds of time per year. Polar distance rates are arcseconds per year. This linear approximation takes the catalog to January 1872 and agrees to within 0.002° with all four modern distances to the reported point. It omits secular changes and the extra month.

## 3 · Repeat with Hipparcos

Use [van Leeuwen’s 2007 Hipparcos reduction](https://heasarc.gsfc.nasa.gov/w3browse/all/hipnewcat.html) or check the names in SIMBAD. Coordinates in the [input](hipparcos.csv) are ICRS degrees at epoch J1991.25. Proper motions are east and north in milliarcseconds per year. The east term already includes the cosine of declination.

| Name | HIP | To 64 | To 65 | To the reported direction |
|---|---:|---:|---:|---:|
| [ι Gem](https://simbad.harvard.edu/simbad/sim-id?Ident=iot+Gem) | 36046 | 0.857° | 0.907° | 0.493° |
| [1 Gem](https://simbad.harvard.edu/simbad/sim-id?Ident=1+Gem) | 28734 | 19.774° | 19.844° | 19.412° |
| [64 Gem](https://simbad.harvard.edu/simbad/sim-id?Ident=64+Gem) | 36393 | 0° | 0.228° | 0.485° |
| [65 Gem](https://simbad.harvard.edu/simbad/sim-id?Ident=65+Gem) | 36429 | 0.228° | 0° | 0.446° |

For a distance between two stars, turn each sky direction into a unit vector. Add elapsed years times the tangent motion in radians, then normalize. The angle is twice the arcsine of half the distance between the two unit vectors. Rotating the whole sky preserves these angles. The [offline check](../verify.py) uses that property to test every pair against [precessed positions](epochs.csv) at nine dates from 1800 to 2000. The two readings themselves are 18.938° apart in 1872.

The direction in the letter needs a reference frame. We used mean equator and equinox of date via the IAU 2006 precession and bias matrix in [ERFA](https://github.com/liberfa/erfa), with 22 UT as an approximate time to set a fractional year. We omit perspective acceleration, orbital motion, parallax, aberration, nutation and refraction. HIP 28734 is cataloged as multiple. The angular scale of the discrepancy is large compared with fine positional corrections.

**A useful mismatch.** The nominal 110°, +28° falls just south of all three preferred stars. It is outside the exact triangle. Half a minute of right ascension and half a degree of declination would allow about 0.51° of displacement from rounding alone. This is a sensitivity check, not a measured error bar. The writer’s clock convention, chart and coordinate epoch are unknown. A single chart could have supplied both the names and the coordinates.

## 4 · Let other stars compete

[HYG v4.1](https://github.com/astronexus/HYG-Database/blob/main/hyg/README.md) has [81 rows](hyg-subset.csv) with constellation Gem and a Flamsteed number or Bayer designation. We kept multiple entries, excluded 64 and 65, advanced positions from J2000 and [ranked 79 alternatives](comparison.csv) by the larger of the two gaps. Three have both gaps below two degrees.

| Candidate | Larger gap |
|---|---:|
| 60 Gem · ι | 0.907° |
| 59 Gem | 1.197° |
| 69 Gem · υ | 1.903° |

The Latin l corresponds to 85 Gem. Its gaps are 10.190° and 9.966°. It fails the compactness test. The two-degree threshold was chosen after the initial comparison and describes this sample only. It supplies no chance probability. HYG and Hipparcos share sources. A lost mark or an incomplete catalog could add more alternatives.

## 5 · Follow the question into 1873

In J. Sirks, [*Ueber die Krone des Nordlichtes*](https://doi.org/10.1002/andp.18732250510), [page 113](https://www.digitale-sammlungen.de/en/view/bsb11046045?page=129) identifies the display. [Page 114](https://www.digitale-sammlungen.de/en/view/bsb11046045?page=130) gives St Leonards at 50°51′ N, 0°33′ E, the printed location rounded to minutes, with the journal and initials. [Page 116, pair 12](https://www.digitale-sammlungen.de/en/view/bsb11046045?page=132) has the same direction, 110° and +28°. Sirks gives no DOI or star names. The identification of the particular letter rests on this combination of details.

The second report in the pair is from Louvain. [Terby, pp. 491–492](https://archive.org/details/comptesrendusheb74acad/page/492/mode/2up), describes the 10:15 pm phase over ω Cancri. At the listed longitudes, local mean time would put the British and Belgian accounts at 21:57:48 and 21:56:12 Greenwich time. Their midpoint agrees with Sirks’s 21:57. The convention remains uncertain. The Belgian sightline cannot confirm the character in the English letter.

[Page 117](https://www.digitale-sammlungen.de/en/view/bsb11046045?page=133) and [page 119](https://www.digitale-sammlungen.de/en/view/bsb11046045?page=135) address the perspective problem. Two reported directions to an apparent meeting point do not automatically locate the same physical feature.

**A separate table check.** The opening on page 117 associates larger right ascensions generally with the west. Compare the longitudes on page 114 with [page 115](https://www.digitale-sammlungen.de/en/view/bsb11046045?page=131) and page 116. In [our transcription](sirks-pairs.csv) the eastern site has the larger value in 10 of 12 two-site groups. Only 8 and 9 favor the west. We excluded the four-site group 5. Peckeloh’s longitude carries a question mark in print. The author discusses both coordinates and some exceptions. A simple swap of east and west would still leave a small declination discrepancy in group 6. This observation needs a separate textual check. It does not determine the reading in the letter.

## 6 · Keep the archive claim narrow

The [OpenAlex letter](https://api.openalex.org/works/W4205505224?select=id,doi,title,cited_by_count) and [Sirks](https://api.openalex.org/works/W2046685193?select=id,doi,title,referenced_works,referenced_works_count) records showed zero incoming citations to the former and zero indexed references for the latter on 12 December 2026. The [Crossref and Semantic Scholar counts](index-fields.json) agreed. Those counters describe database coverage. The printed attribution is stronger evidence. There is no claim to priority.

Sam Silverman’s [preliminary records](https://spdf.gsfc.nasa.gov/pub/event_lists/other-event-lists/aaa_historical_aurora/auroral_ge_misc.html) at NASA SPDF include [a fixed-width file](https://spdf.gsfc.nasa.gov/pub/event_lists/other-event-lists/aaa_historical_aurora/misc/temp04.txt). Search for `ST. LEONARDS`. It occurs once, on physical line 4525, nonblank record 2263. The locality fills columns 18–37 and the region begins at 38. The closing parenthesis is missing where the field ends. Among 9,317 nonblank rows, 214 for 4 February include a repeated Stonyhurst row.

We [mapped nine addresses by hand](letters.csv) and found [ten candidate links](candidate-links.csv), including a route, a broad county match, corrections and the duplicate. This is a search for possible sources. There is no observer, hour or source identifier for the St Leonards record. [Silverman’s 2008 paper](https://www.sciencedirect.com/science/article/pii/S1364682608000989) covers a larger set. The [catalog notes](https://spdf.gsfc.nasa.gov/pub/event_lists/other-event-lists/aaa_historical_aurora/cat_ancient_auroral_obs_666bce_1951/) did not settle the connection. A source ledger could.

## Where the search stopped

We checked available text in [Galle](https://www.digitale-sammlungen.de/en/view/bsb11046042?page=151), [Fritz’s 1873 catalog](https://www.dlib.si/details/URN:NBN:SI:DOC-LZ9FJJEL) and [Fritz’s 1881 summary](https://www.e-rara.ch/zut/download/pdf/703323#page=53) without finding another explicit spelling. OCR is especially weak for Greek letters. A blank result in these searches does not establish absence. Please [send a precise reference](../CONTRIBUTING.md) if you find one.
