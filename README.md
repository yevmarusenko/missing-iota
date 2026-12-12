# The missing iota

In 1872 a reader asked *Nature* how high an aurora was. From St Leonards, on the English coast, they had watched the rays appear to meet between three stars.

[*Nature*’s online text](https://www.nature.com/articles/005303c0) names **“1, 64 and 65 Geminorum”**. Two of those stars are neighbors. The first is nearly 20 degrees from both.

[Look at the printed letter](https://dbc.wroc.pl/Content/3753/PDF/3885.pdf#page=7). What if that **1** is the Greek letter **ι**?

![Star chart for 1872. The two possible first stars are 18.94 degrees apart. Iota is 0.857 and 0.907 degrees from 64 and 65 Geminorum. The star numbered one is 19.774 and 19.844 degrees from them.](assets/gemini.png)

## Check it in a minute

1. **Look at the ink.** On [page 303, right column](https://dbc.wroc.pl/Content/3753/PDF/3885.pdf#page=7), find the letter signed J. E. H. P. Compare the mark just before the comma in front of 64 with the taller 1 in the time on the first line and in the date below the signature.
2. **Find the name.** In the [British Association’s 1845 star catalog](https://archive.org/details/catalogueofstars00britrich/page/n213/mode/2up), row **2442** gives the same star two names, ι and 60 Geminorum. Rows 2467 and 2469 are its two neighbors. The star numbered 1 has [its own entry, 1938](https://archive.org/details/catalogueofstars00britrich/page/n191/mode/2up).
3. **Try both readings.** With iota, every pair of stars is less than a degree apart. With the numeral, the group stretches across nearly 20 degrees. [Compare the numbers](evidence/expected.txt) or [open the interactive chart](#try-the-chart).

**The print and the geometry favor iota.** The two readings point to stars **18.94° apart**. We still lack the writer’s manuscript. Two more stars in our sample fall within two degrees of both neighbors, and the reported direction falls slightly south of the trio. [The evidence guide](evidence/README.md) shows how to challenge the reading.

## Did anyone answer the question?

A year later J. Sirks [listed St Leonards, *Nature* and the writer’s initials together](https://www.digitale-sammlungen.de/en/view/bsb11046045?page=130). [Pair 12 in his table](https://www.digitale-sammlungen.de/en/view/bsb11046045?page=132) repeats the direction exactly. The letter’s 7 hours 20 minutes of right ascension equals 110 degrees. Both give a declination of +28 degrees. Sirks omitted the star names.

He [compared observers in different towns](https://www.digitale-sammlungen.de/en/view/bsb11046045?page=133) and [explained the role of perspective](https://www.digitale-sammlungen.de/en/view/bsb11046045?page=135). Think of parallel railway tracks. The place where they seem to meet tells you which way they run. It gives you no distance to a junction. **The direction alone cannot give the height of the aurora.**

## Try the chart

[Download this repository as a ZIP](https://github.com/yevmarusenko/missing-iota/archive/refs/heads/main.zip), unzip it and open **[index.html](index.html)** in a browser. Switch between the two readings, magnify the group and compare nine dates. The chart works offline. It plots star positions. The aurora’s shape is unknown.

For a numerical check, run these commands from the unzipped folder with Python 3.9 or later. It uses only the Python standard library.

```sh
python3 verify.py
python3 verify.py --json
```

The calculation starts with [four rows of Hipparcos measurements](evidence/hipparcos.csv) and [four rows transcribed from the 1845 catalog](evidence/british-1845.csv). The [source checks and chart rebuild](scripts/README.md) let you compare our inputs with the archives.

### Give this to a research agent

> Try to disprove the iota reading. Inspect the original letter before opening the chart. Record the first mark and compare digit 1 elsewhere on the page. Recompute separations from both catalogs, check rival readings and trace the witness in Sirks. Report every source you actually opened, what you could not verify and what evidence would change your mind. Follow [the audit guide](AGENTS.md).

## Help find the missing evidence

Do you know of a manuscript or a second 1872 printing that spells out the star? A precise page reference would matter more than another calculation.

Another open question concerns [Sam Silverman’s preliminary list at NASA](https://spdf.gsfc.nasa.gov/pub/event_lists/other-event-lists/aaa_historical_aurora/misc/temp04.txt). Search for `ST. LEONARDS`. The town and date match. The row has no star, observer or source key. Can anyone trace its source?

[Contribute evidence or code](CONTRIBUTING.md) · [Sources and limits](evidence/README.md) · [Credit and reuse](CREDITS.md) · [Cite this investigation](CITATION.cff)

[Yev Marusenko](https://yevmarusenko.com/) · 12 December 2026 · [Research and code with AI assistance](CREDITS.md)
