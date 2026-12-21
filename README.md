# Quantitative Maurer–Cartan obstructions at a loose Legendrian end

[Read the manuscript](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Notation and proof dependencies in Chinese](BLUEPRINT.md)

This is a research manuscript for mathematical review. Its main quantitative estimates are conditional on the finite geometric structures stated in the paper. The sharp local double-point count and the result about the free Chekanov–Eliashberg differential have a separate proof. The general all-scale problem remains open.

## Proof and verification guide

| Manuscript | What to inspect | Related namespaces in `Immersed` |
|---|---|---|
| Sections 2–4 | Filtered comparison, the two copies and the reflected orientation | `Depth`, `Corners` |
| Sections 5–6 | Horizontal linearization, relative graph hypothesis and parameter boundary | `Depth` |
| Section 7 | Local transfer and the polynomial identity | `Switch` |
| Section 8 | Flux, period and action bounds | `Actions` |
| Sections 9–10 | Trace indices, optimal counts, the chord differential and finite lattices | `Filling`, `Corners` |
| Appendix A | Reversal at a node and the arity counterexample | `Corners` and Python function `residue_and_period` |

## Reproduce the finite checks

Run commands at the repository root. Python 3.10 or newer suffices for the offline numerical and combinatorial tests.

```sh
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --paper --all-sources
```

Lean 4.36.0 with `Std` was used for [the single module](proof/Depth.lean). Specify `--lean-exe PATH` or set `LEAN` to override the executable. The script checks the axiom report for every one of the 39 declarations introduced with `theorem`. The module treats finite inequalities, initial terms, words, sign arithmetic, trees, counting and a finite-basis argument. It takes the relevant numerical inequalities and algebraic certificates as inputs.

The script also tests the symplectic splitting, angle matching, signed frame determinants through dimension 514, and deliberately incorrect sewing and orientation choices. Neither program constructs a virtual chain, proves transversality, computes disk counts, verifies a geometric Floer comparison or formalizes the manuscript.

The optional `--paper` check uses `PyMuPDF` to audit labels and citations, internal destinations, embedded fonts and bibliographic links in the supplied PDF. It does not rebuild the source. The source download checks use `requests` and `PyMuPDF`. Install them with `python -m pip install requests pymupdf`. [The source lock](sources.lock.json) stores 45 distinct digests with 132 page anchors. `--sources` checks the paper subset. `--all-sources` includes related background retained for provenance. Supply `--pdf-dir DIR` to use local `<key>.pdf` files instead of downloading. Version drift at an unversioned URL produces a digest failure. The checks establish byte identity and the presence of text, not the meaning of any theorem. The journal reference for the associative Freiheitssatz is cited by DOI separately.

## Build the paper

```sh
cd paper
tectonic main.tex
```

The supplied PDF was built with Tectonic 0.17. A conventional LaTeX build should run `pdflatex main.tex` repeatedly until cross-references stabilize. The bibliography is in the source. No external figures, bibliography processor, shell escape or repository files are needed to compile the manuscript.

The intended venues are Hexagon and arXiv, with `math.SG` primary and `math.AG` proposed for cross-listing. No author identity or affiliation has been supplied. The manuscript has no author byline and includes an AI-use disclosure. Authorship, mathematical responsibility, licensing and final submission metadata require review by the submitting researchers. No submission or external publication has been made.
