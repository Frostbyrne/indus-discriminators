#!/bin/bash
# Fetch all source corpora (pinned where possible). Nothing here is redistributed by this repository.
set -e
mkdir -p data/raw/other/nottingham data/raw/cdli
cd data/raw
K=https://raw.githubusercontent.com/koskenni/indus/HEAD/digitized
for f in corpus_inscriptions.tsv corpus_signs_long.tsv sign_list.tsv concordance_1979_1994.tsv README.md; do curl -sfL -o $f $K/$f; done
curl -sfL -o icit_inscriptions.csv https://raw.githubusercontent.com/yajnadevam/lipi/HEAD/src/assets/data/inscriptions.csv
for f in IM77_README.md im77_corpus_lines.csv; do curl -sfL -o $f https://raw.githubusercontent.com/paragorth/Indus-/d62ec82/data/im77/$f; done
curl -sfL -o cdli/atf.atf https://media.githubusercontent.com/media/cdli-gh/data/master/cdliatf_unblocked.atf
cd other
curl -sfL -o linearb.js https://raw.githubusercontent.com/mwenge/linearb.xyz/HEAD/LinearBInscriptions.js
for f in a b c d e; do curl -sfL -o chess_$f.tsv https://raw.githubusercontent.com/lichess-org/chess-openings/master/$f.tsv; done
for i in 0 1000 2000 3000 4000 5000; do curl -sfL -o tang_$i.json "https://raw.githubusercontent.com/chinese-poetry/chinese-poetry/master/%E5%85%A8%E5%94%90%E8%AF%97/poet.tang.$i.json"; done
for f in ashover hpps jigs morris playford reelsa-c reelsd-g reelsh-l reelsm-q reelsr-t reelsu-z slip waltzes xmas; do curl -sfL -o nottingham/$f.abc https://raw.githubusercontent.com/jukedeck/nottingham-dataset/master/ABC_cleaned/$f.abc; done
curl -sfL -o english_pg1232.txt https://www.gutenberg.org/cache/epub/1232/pg1232.txt
echo fetched
