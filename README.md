# Quantitative Maurer–Cartan obstructions at a loose Legendrian end

**Haozun Huang** · [ORCID](https://orcid.org/0009-0001-3656-0400) · [Version 2.0.0](https://github.com/u5n/loose-legendrian-floer-depth/releases/tag/v2.0.0)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25534599.svg)](https://doi.org/10.5281/zenodo.25534599)

[Manuscript PDF](paper/main.pdf) · [Standalone LaTeX](paper/main.tex) · [Theorems and notation](BLUEPRINT.md) · [Citation](CITATION.cff)

How accurately can a positive-valuation input solve the immersed Maurer–Cartan equation near an exact filling of a loose Legendrian? We measure this by the supremal valuation of the curvature. For a graded spin immersion of even dimension at least six, Theorem A bounds the local depth by $K_\Lambda\rho^2$ under finite disk hypotheses. A collar estimate transfers the bound to a closed target. Theorem C gives separate tests with no radius ratio. Theorem D gives sharp fixed-source intersection counts independently of the virtual disk hypotheses.

## Reading the comparison results

Start with **Theorem E on page 5**. In the graph problem, only the constant endpoint with zero external inputs needs to remain unperturbed. Prescription of ordinary operations alone does not determine the perturbation at a marked corner.

* **Section 7** distinguishes the genuine marked-disk obstruction from a change of virtual degree on actual torus disk spaces. The latter tests abstract presentations. It changes the Fredholm problem. The general comparison question with genuine reductions and fixed regular constants remains open.
* **Corollary 7.11** gives depth $A$ on the exact closure under (V), fixed regular constants, reference data (R), and the single-action, degree-two and degree-normalization conditions. It requires no comparison of the prescribed higher operations. Lemma 7.2 gives disk existence independently of virtual counts.
* **Appendix B** treats completed word algebras, a finite-cycle criterion and failure of a signed charge condition under an action-preserving isomorphism.

Section 11 addresses a specific stabilization step in three withdrawn Hodge preprints. It leaves other constructions and the rational Hodge conjecture open.

## Reproduce the checks

From the repository root, with Python 3.10 or newer, run

```sh
python -B verify.py
```

This offline entry point uses the standard library. It verifies the [release fingerprints](SHA256SUMS), checks that the two Lean developments assemble to the exact solution source, runs finite regression tests and invokes the [comparison audit](comparison-audit/README.md). For the compiled paper, Lean proofs and release metadata use

```sh
python -B verify.py --paper --lean --metadata
```

The extra checks use PyMuPDF, Lean and Lake 4.36.0, and PyYAML. Set `LEAN` or supply `--lean-exe PATH` if needed. The [Palomar project](palomar/README.md) contains 70 proved declarations, with 12 principal statements selected for Comparator. The separate [preflight](PALOMAR_PREFLIGHT.md) describes the local evidence, trust limits and optional v0.4 schema check. The proofs concern finite algebra and combinatorics. They assume the relevant geometric inequalities and identities.

[Document fingerprints](sources.lock.json) cover the cited PDFs and a background collection. With PyMuPDF and requests installed, `python -B verify.py --all-sources --pdf-dir PATH` checks cached files named `<key>.pdf`. Omit `--pdf-dir` to fetch the recorded URLs, or use `--sources` for the paper subset. A changed remote PDF requires inspection before updating a digest.

To rebuild the manuscript without overwriting the archived PDF, create an empty build directory outside this checkout. From `paper/` run `pdflatex -no-shell-escape -halt-on-error -output-directory=PATH main.tex` three times with the same output path. The release fingerprints identify the supplied bytes. TeX distributions and build dates can change PDF bytes.

## Project files and attribution

[Depth.lean](proof/Depth.lean) contains 39 proofs and [Check.lean](comparison-audit/Check.lean) another 31. [The audit index](comparison-audit/README.md) links detailed derivations and finite certificate examples. The source and companion suite use [Apache-2.0](LICENSE). Third-party works retain their own terms.

**Suggested citation**

Huang, Haozun (2026). *Quantitative Maurer–Cartan obstructions at a loose Legendrian end*. Version 2.0.0. Zenodo. [doi:10.5281/zenodo.25534599](https://doi.org/10.5281/zenodo.25534599).

The [v2 release](https://github.com/u5n/loose-legendrian-floer-depth/tree/v2.0.0) corresponds to commit [b433ba2](https://github.com/u5n/loose-legendrian-floer-depth/commit/b433ba26480eb3cd307ab6fac3e23b46b152c6ee). The [first version](https://doi.org/10.5281/zenodo.25501134) remains available. Use the [concept DOI](https://doi.org/10.5281/zenodo.25501133) to refer to the series as a whole.

The manuscript and [formalization disclosure](palomar/formalization.yaml) describe the contributions of OpenAI Codex and the scope of the checks.
