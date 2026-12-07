---
title: "At Indus text lengths, published writing-vs-symbol discriminators do not discriminate"
---

# At Indus text lengths, the published writing-vs-symbol discriminators do not discriminate

*A length-matched calibration of the Rao (2009) / Lee (2010) / Sproat (2014) measures on real short-text writing systems, with every Indus statistic replicated on three independent editions.*

Code: <https://github.com/Frostbyrne/indus-discriminators> · All numbers below are produced by the scripts in `src/` and written to `results/`.

## The question

Is the Indus script writing (a record of language) or a non-linguistic symbol system? That debate has been argued with corpus statistics:

- **Rao et al. 2009 (*Science*):** the conditional entropy of Indus falls among linguistic systems.
- **Lee, Jonathan & Ziman 2010:** a two-parameter decision tree (Cr, Ur).
- **Sproat 2014 (*Language*):** a re-fitted Lee cutoff and a new *repetition ratio* (adjacent within-text repeats ÷ all within-text repeats; > 0.10 means non-linguistic). Under it, Indus comes out non-linguistic (reported value 0.575).

Indus texts are very short: a mean of about 4.5 signs. Sproat's comparison corpora were never released. Nobody has checked how these measures behave on **short texts in known writing systems**, matched to the Indus text-length distribution. We did.

## Method

- **Indus editions** (each read from its own source; not redistributed):
  - Koskenniemi & Parpola 1979, as digitized by K. Koskenniemi in 2026 (KP1979; 1,858 distinct undamaged lines)
  - Mahadevan 1977 (IM77; 1,849)
  - ICIT, Wells/Fuls (2,290)
  - In every edition, damaged and auxiliary signs are removed and exact duplicate texts dropped.
- **Reference systems:**
  - *Writing:* Sumerian and Akkadian seal legends, and Sumerian and Akkadian tablet lines (CDLI, CC0); Linear B tablet lines; Chinese Tang verse clauses.
  - *Proto-writing:* proto-cuneiform administrative lines.
  - *Non-linguistic:* chess opening lines (lichess, CC0); folk-tune melody bars (Nottingham Music Database).
- **Matching.**
  - For each Indus edition and each reference, we build 300 pseudo-corpora with *exactly* the edition's number of texts and its text-length distribution.
  - Each text is either a random contiguous window of the required length from a longer reference text ("window"), or a whole reference text of exactly that length where one exists ("exact", sampled without replacement).
  - Every pseudo-corpus is deduplicated, as the Indus corpora are.
  - Indus variability: 80% subsamples without replacement.
- **Measures:**
  - **Lee 2010** (definitions transcribed from the paper): F2 = H(digram) − H(unigram); Cr = Nd/Nu + 7·Sd/Td, with cutoff 4.89; Ur = F2 / log₂(Nd/Nu), with cutoffs 1.09 and 1.37.
  - **Sproat's repetition ratio**, in the operational form described in arXiv:2608.02999. Sproat's own paper is not machine-accessible, so this is a reconstruction.
  - **Conditional entropy** H(next sign | sign) over within-text bigrams.

## Results

KP1979 shown; IM77 and ICIT give the same conclusions (`results/matched_panel_*.json`). Values are medians over 300 pseudo-corpora in window matching. P(…) is the share of the 300 pseudo-corpora that a published cutoff assigns to that class.

| Reference (category) | Repetition ratio | P(ratio > 0.10, "non-linguistic") | Cr | Lee class | H(next\|prev) |
|---|---|---|---|---|---|
| Sumerian seal legends (writing) | 0.385 | **1.00** | 5.71 | syllables | 2.92 |
| Akkadian seal legends (writing) | 0.233 | **1.00** | 6.35 | syllables | 3.24 |
| Sumerian tablet lines (writing) | 0.328 | **1.00** | 8.33 | words | 3.49 |
| Akkadian tablet lines (writing) | 0.218 | **1.00** | 9.08 | words | 3.94 |
| Linear B lines (writing) | 0.184 | **1.00** | 14.41 | letters (!) | 4.13 |
| Chinese verse clauses (writing) | 0.672 | **1.00** | 8.53 | words | 2.56 |
| Proto-cuneiform lines (proto-writing) | 0.545 | 1.00 | 5.78 | words | 3.50 |
| Chess openings (non-linguistic) | 0.000\* | 0.00 | 5.62 | **syllables** | 3.25 |
| Folk-melody bars (non-linguistic) | 0.254 | 1.00 | 6.53 | **letters** | 2.93 |
| **Indus KP1979** | **0.612** | non-linguistic | **8.18** | syllables | **3.35** |
| **Indus IM77** | 0.652 | non-linguistic | 8.13 | syllables | 3.35 |
| **Indus ICIT** | 0.245 | non-linguistic | 7.04 | **words** | 3.93 |

\* With moves marked by side (`w:e4`, `b:e5`), chess cannot repeat a move adjacently. Without side marks, the ratio is 0.69: the measure flips with the encoding.

1. **Sproat's repetition ratio calls every length-matched writing system non-linguistic**, in 300 of 300 pseudo-corpora, under both matching modes and against all three Indus editions. On *long* texts the same reconstruction behaves as published: it falls below 0.10 for English words from 3-word windows, for Linear B from about 6–8 signs, for English letters from about 15, and for Chinese characters only at about 100 (`results/rep_length_curve.json`). The 0.10 boundary is a long-text boundary. At the Indus mean length of about 4.5, the ranges for writing (0.18–0.67) and for non-linguistic systems overlap completely.
2. **Lee's decision tree calls both non-linguistic systems writing.** Every corpus, including chess and folk melodies, has Cr ≥ 4.89, so the tree labels chess "syllables" and melodies "letters". It also mislabels Linear B, a syllabary, as "letters". The Cr ranges for writing (5.7–14.4) and non-linguistic systems (5.6–6.5) overlap.
3. **Conditional entropy puts Indus inside the writing range, but chess and melodies are inside it too.** The range runs from 2.56 (Chinese) to 4.13 (Linear B). Rao et al.'s observation holds: Indus lies among writing systems. It is not diagnostic at this length, which supports Sproat's 2010 critique.
4. **Edition choice changes the answers.** ICIT gives a repetition ratio of 0.245 (80% subsample interval 0.20–0.29), against 0.61–0.65 for KP1979 and IM77. It also gives Lee class "words" rather than "syllables", and conditional entropy 3.93 rather than 3.35. A large part of the difference is one doubled sign: KP 268 (= Parpola 272) and IM77 245 are written as two adjacent signs in those editions, and account for 44 and 40 adjacent repeats. ICIT shows no such pair, consistent with its sign list coding the doubled form as one sign; we have not verified that mapping sign by sign.

**Conclusion.** At the text lengths the Indus corpus offers, none of the three published statistics separates real writing from non-linguistic symbol systems. Sproat's classification of Indus as non-linguistic rests on a cutoff that also classifies length-matched Sumerian, Akkadian, Linear B and Chinese as non-linguistic. Lee's tree, which classified Pictish as writing, also classifies chess and folk tunes as writing. These measures cannot settle the Indus question in either direction. Future tests need length-matched calibration on known short-text writing systems, such as the one released here.

**A correction already made.** An earlier draft reported that exact-length matching put whole Sumerian seal legends below Lee's cutoff. An independent code review traced that to sampling with replacement from small pools, which duplicated texts. With sampling without replacement and deduplication the effect disappears, so the claim is withdrawn.

## Limitations

- **Encodings are ours.** Signs are taken as transliteration readings for cuneiform, Unicode characters for Linear B and Chinese, SAN moves for chess, and pitches for music. These are reasonable but not unique choices, and the chess case shows that encoding can flip a measure.
- **Two non-linguistic systems.** The claim that the measures fail on writing does not depend on them, but the false-"writing" direction rests on two cases.
- **Sproat's measure is reconstructed**, from the operational description in arXiv:2608.02999, because his paper is not machine-accessible. The Indus value we obtain (0.61–0.65 in KP1979 and IM77) is close to the published 0.575. Note that ICIT gives 0.245.
- **Unlicensed sources.** None of the Indus corpora carries a data license, so this repository fetches them from pinned URLs and does not redistribute them.

## Reproduce

```
./fetch_data.sh
python3 src/cdli_seals.py data/raw/cdli/atf.atf data/cdli_seals.json
python3 src/cdli_lines.py data/raw/cdli/atf.atf data/cdli_lines.json
python3 src/load_corpora.py
python3 src/matched_panel.py 300 window; python3 src/matched_panel.py 300 exact
python3 src/rep_length_curve.py
```

## References

- Rao, R. P. N. et al. 2009, "Entropic evidence for linguistic structure in the Indus script", *Science* 324:1165.
- Lee, R., Jonathan, P. & Ziman, P. 2010, "Pictish symbols revealed as a written language through application of Shannon entropy", *Proc. R. Soc. A* 466:2545.
- Sproat, R. 2010, "Ancient symbols, computational linguistics, and the reviewing practices of the general science journals", *Computational Linguistics* 36(3).
- Sproat, R. 2014, "A statistical comparison of written language and nonlinguistic symbol systems", *Language* 90(2):457–481.
- Farmer, S., Sproat, R. & Witzel, M. 2004, *EJVS* 11(2).
- Raghavendra 2026, arXiv:2608.02999; Nair 2026, arXiv:2604.17828.
- Data:
  - Koskenniemi digitization, <https://github.com/koskenni/indus>
  - IM77 export, <https://github.com/paragorth/Indus->
  - ICIT export, <https://github.com/yajnadevam/lipi>
  - CDLI, <https://github.com/cdli-gh/data>
  - Linear B, <https://github.com/mwenge/linearb.xyz>
  - lichess openings, <https://github.com/lichess-org/chess-openings>
  - chinese-poetry, <https://github.com/chinese-poetry/chinese-poetry>
  - Nottingham Music Database, <https://github.com/jukedeck/nottingham-dataset>
- Related 2026 work: open-indus, <https://github.com/HarshInvader/open-indus>

*Prepared with AI assistance (Claude). Corrections welcome via issues.*
