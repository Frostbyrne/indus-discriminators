# indus-discriminators

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25011780.svg)](https://doi.org/10.5281/zenodo.25011780)

**At Indus text lengths, the published writing-vs-nonlinguistic discriminators do not discriminate.** This repository runs a length-matched calibration of the Rao 2009 (conditional entropy), Lee 2010 (Cr/Ur decision tree) and Sproat 2014 (repetition ratio) measures on short texts in real writing systems and in non-linguistic systems. Every Indus statistic is replicated on three independent editions (Koskenniemi–Parpola 1979, Mahadevan 1977, ICIT).

Write-up: **https://frostbyrne.github.io/indus-discriminators/**

## Headline results

All results use 300 length-matched pseudo-corpora per system, matched to each Indus edition's text count and length distribution.

- **Sproat's repetition ratio** (above 0.10 means "non-linguistic") calls **every** length-matched writing system non-linguistic in 300 of 300 draws: Sumerian and Akkadian seal legends and tablet lines, Linear B, and Chinese. On long texts it behaves as published, so the 0.10 cutoff is a long-text boundary.
- **Lee's decision tree** calls **chess openings and folk-tune melodies writing** ("syllables" and "letters"). It also calls Linear B, a syllabary, "letters".
- **Conditional entropy** places Indus inside the writing range, but chess and melodies also fall inside that range.
- **The Indus answers depend on the edition.** ICIT gives a repetition ratio of 0.25, while KP1979 and IM77 give 0.61–0.65. Much of the gap comes from one doubled sign, written as two signs in KP1979 and IM77.

None of these measures settles the Indus question in either direction at this text length.

## Reproduce
```
./fetch_data.sh            # fetches all sources from pinned URLs (nothing redistributed here)
python3 src/cdli_seals.py data/raw/cdli/atf.atf data/cdli_seals.json
python3 src/cdli_lines.py data/raw/cdli/atf.atf data/cdli_lines.json
python3 src/load_corpora.py
python3 src/matched_panel.py 300 window && python3 src/matched_panel.py 300 exact
python3 src/rep_length_curve.py
```
The code is MIT-licensed and the results are CC0. The source corpora keep their own terms; the Indus corpora carry no data license, so they are fetched rather than redistributed.
