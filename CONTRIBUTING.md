# Contributing to The missing iota

A useful contribution can be a single line in a book.

* **Historical source.** A manuscript, corrected issue, second contemporary printing or a chart that spells out the first name. A different reading is especially welcome.
* **Catalog link.** A ledger or annotated reference that identifies the source of Silverman’s St Leonards record.
* **Reproduction.** Recompute the geometry independently or find an alternative star, transcription or convention that changes the result.
* **Code.** Improve an input check, add a focused test or fix an accessibility problem in the offline chart.

## Send evidence

If you have access, [open an evidence issue](https://github.com/yevmarusenko/missing-iota/issues/new?template=evidence.md). State the claim being tested, exact page or row, stable URL, date accessed, what you see and the strongest reason to doubt your reading. Include a prior publication if you find one. Link to the holding institution. Leave out restricted scans, personal data, credentials and private correspondence.

## Propose a change

Work in a branch of your own copy where available. Explain the finding, cite its origin and identify the files affected. Keep downloaded originals outside version control. Include permission and attribution information for anything you propose adding. State that you have the right to submit the contribution and allow inclusion in this project.

Run these checks from the project root. A changed conclusion deserves an explanation before anyone updates expected results.

```sh
python3 -B verify.py
python3 -B -m unittest discover -s tests -v
```

For a visual change, check the chart offline at phone and desktop widths, both readings, each zoom level and a keyboard-only path. Explain what changed in words.

## Who approves changes?

**@yevmarusenko reviews and decides what enters the main branch.** Opening an issue or pull request proposes a change. It never grants write access. No code here merges submissions automatically. The owner makes the final release decision. See [credit and reuse](CREDITS.md) before redistributing material.
