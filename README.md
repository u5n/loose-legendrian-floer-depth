# Quantitative Maurer–Cartan obstructions at a loose Legendrian end

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25501134.svg)](https://doi.org/10.5281/zenodo.25501134)
[![Paper PDF](https://img.shields.io/badge/Paper-PDF%20(44%20pp.)-1d4457.svg)](paper/main.pdf)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://www.apache.org/licenses/LICENSE-2.0)

**Haozun Huang** ([ORCID](https://orcid.org/0009-0001-3656-0400))

[Read the manuscript](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Notation and proof dependencies in Chinese](BLUEPRINT.md) · [Citation](CITATION.cff)

This research preprint establishes quantitative Maurer–Cartan depth obstructions for closed immersed Lagrangians containing an exact filling of a loose Legendrian inside a Darboux ball, together with sharp fixed-source double-point counts and integral free-algebra unit differentials. Its main Floer-theoretic estimates are conditional on the explicit finite geometric structures stated in the paper (`(V)`, `(G)`, and `(M)` for preassigned models); the sharp local double-point count and the free Chekanov–Eliashberg differential result (`Theorem D`) have an independent proof, and the general all-scale problem remains open.

## Proof and verification guide

| Manuscript | What to inspect | Related namespaces in `Immersed` |
|---|---|---|
| Sections 2–4 | Filtered comparison, the two copies and the reflected orientation | `Depth`, `Corners` |
| Sections 5–6 | Horizontal linearization, relative graph hypothesis `(G)` and parameter boundary | `Depth` |
| Section 7 | Local transfer and the polynomial ideal certificate | `Switch` |
| Section 8 | Flux, period and spectral-rounding action bounds | `Actions` |
| Sections 9–10 | Trace indices, optimal counts, the chord differential and finite lattices | `Filling`, `Corners` |
| Appendix A | Reversal at a node (`AFOOO`) and the arity counterexample (`Fukaya`) | `Corners` and Python function `residue_and_period` |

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
pdflatex main.tex
pdflatex main.tex
pdflatex main.tex
```

Alternatively, `tectonic main.tex` builds the manuscript in one command. All bibliography entries and four TikZ figures are self-contained inside `paper/main.tex`; no external figure files, bibliography processor, shell escape or repository files are required to compile the manuscript.

## Citation

```bibtex
@misc{Huang2026LooseLegendrianDepth,
  author       = {Haozun Huang},
  title        = {Quantitative Maurer--Cartan obstructions at a loose Legendrian end},
  year         = {2026},
  month        = dec,
  doi          = {10.5281/zenodo.25501134},
  url          = {https://doi.org/10.5281/zenodo.25501134},
  howpublished = {Zenodo preprint, accompanying code at \url{https://github.com/u5n/loose-legendrian-floer-depth}}
}
```
