# Prescribed ordinary virtual chains and ordered switch equations

These working notes document the derivations behind [Section 7 and Appendix B](../paper/main.pdf) of version 2. The [proof map](../BLUEPRINT.md) matches the local numbering to the final statements. In the earlier notes, (G) denotes the original all-arity request. In the manuscript, Hypotheses 2.1, 2.2, 5.3 and 7.5 specify (V), (M), the input-free protection (G₀) and the reference data (R).

## What the endpoint requires

The curvature calculation uses (G₀). Equality of every ordinary operation leaves the perturbed germs on marked faces undetermined. For genuine Fredholm reductions with the regular constant systems fixed, comparison in full generality remains open. The earlier R and D notes under [reference](reference/) give supporting calculations under their own hypotheses. The manuscript states explicitly which analytic inputs it assumes.

| Question | Finding | Limit |
|---|---|---|
| Can the marked endpoint always be kept unperturbed for preassigned ordinary data? | [12, Theorem 12.1](12-prescribed-corner.md) gives an incompatible corner on a real four-marked constant disk. A compactly supported interior forcing moves one input, and every de Rham operation stays unchanged at every small scale. | This is a counterexample if (V) fixes the operations and (G) protects all marked constant problems. It disappears when (V) already fixes their unperturbed data, or when only the input-free endpoint is protected. |
| What is needed by the curvature calculation? | [12, Proposition 12.2](12-prescribed-corner.md) retains the prescribed perturbations under the ordinary embedding hypothesis of 04 and protects only the input-free test. The other endpoint terms vanish by support. | The original relative and analytic inputs of 03–04 remain. |
| How much of 08 can be recovered? | [13, Theorem 13.1](13-equation-ideal.md) reconstructs the columns and the kernel and cokernel isomorphisms from the embedded equation ideal. One redundant equation is allowed in the comparison by an oriented quotient argument. | The ideal and actual trial charts are extra information. Two redundant equations can produce a singular convex average. Check whole matched charts. |
| When does 09 follow without comparing local linearizations? | [15, Theorem 15.1](15-isolated-degrees.md) classifies isolated index-zero nullary germs by the signed degree of each disk, then completes their prescription over higher products. [Corollary 15.2](15-isolated-degrees.md) identifies a single-action case where these are all ordinary factors seen by the input-free test and the prescribed depth is exactly the action. | The other endpoints of the completion are free. Neither isolation nor degree normalization is a consequence of support. |
| What breaks if virtual normalization is omitted altogether? | [11](11-one-corner-disk.md) gives a geometric one-corner disk existence proof independent of virtual counts. [14](14-presentation-test.md) changes the virtual weights on actual disk spaces, even with pure diagonal constants fixed. This obstructs the input-free extension. | The extra square changes the Fredholm problem. This is a control on the presentation axioms, **not** a genuine Floer counterexample. |

For the normalized question the most economical test is to check the signed degree on each isolated nullary space first, including whether the spaces are actually isolated. Then inspect the equation ideals and the induced cokernel comparisons on the other strata. A proof for arbitrary fixed endpoints still needs the missing geometric comparison on these strata. All constructive comparisons below use sufficiently small members of the given CF germs, with the finite cut chosen first.

## Two comparison constructions

The two original constructions supply relative graph data, each at a fixed finite, lower-closed list and for sufficiently small members of prescribed CF germs. Both use the selected Euclidean framed construction and the relative extension in [03 §2](03-relative-comparison.md). They do not turn a previously fixed perturbation at an unknown scale into an admissible one.

| Available ordinary input | Construction | Main check |
|---|---|---|
| Realizations and section factorizations on the individual finite charts, with compatible tangent and cokernel identifications at true zeros | [08, Theorem 3](08-comparison-on-charts.md) produces a common atlas, then [04](04-graph-prescription.md) replaces ordinary factors | The extra matching obstruction in (31) survives even when all component cokernels agree. Its filtration makes the induced difference nilpotent. |
| An ordinary unperturbed family on the common footprint times an interval, submersive with the output, with the prescribed normalized products | [09, Theorem 4](09-ordinary-families.md) assigns a smooth parameter independently to each cut piece | The product in (33) is unchanged by deep refinements. On a genuine outer face every detached descendant has parameter exactly one. |

In 08, old chart changes act only on their given domains. The new chart uses two variables per active anchor. The first carries the source coefficient. The second recovers the old chart point even if the trial map alone forgets part of it. On collar transitions they taper separately. The linear example in §6 and the scalar test in §8 isolate failures of the two tempting shortcuts.

The second criterion is genuinely broader as a criterion on presentations. Sections $x^3$ and $x^5$ have the same oriented point count but incompatible local section algebras. They admit the required family. A corresponding stabilization on a maximal finite disk problem is in 09 §6. See 15 for the corresponding isolated-disk argument.

## Algebra and the transfer boundary

[07, Theorems 1–2](07-locally-finite-lifting.md) give a new proof of the single-relation test using **locally finite** series throughout. The construction permits singular initial roots. When the active degree repeats, the next-to-leading homogeneous power survives along the chosen root. Unrolling from one fixed equation forces the tail exponents into a locally finite additive monoid. The additive group may be dense. For initial degree $d$ and coefficient exponent group $\Gamma$, the root exponents lie in $(1/d!)\Gamma$. The characteristic-$p$ example in §7 shows why the surviving coefficient matters.

One consequence is elimination for the **closed** ideal generated by one relation in the completed free algebra whose word support is finite through every exponent bound. If the initial polynomial involves $X_i$, the intersection with the whole completed algebra omitting $X_i$ is zero. This includes relations with self-overlapping leading words. The coefficient algebra input is the one-variable result discussed in [Kolesnikov, Makar-Limanov and Shestakov, pp. 3–5](https://www.imath.kyiv.ua/~sigma/2014/115/sigma14-115.pdf#page=3). The earlier Hahn proof remains available in [01](01-single-relation.md).

[10, Theorem 5](10-finite-cycles.md) gives a direct criterion for one fixed exact model. A bounded bar contraction of the specified functional type exists precisely when a quotient by weight and charge violations has no **finite** degree-zero cycle with empty coefficient one. This permits a different comparison at each finite cut. For depth alone it avoids the all-order isomorphism of [05](05-fixed-models.md). The restricted version simultaneously solves the ordered equations on every word, giving (36) in the completed algebra. With one degree-two point output and $H^2(F)=0$, this recovers the signed inequalities of [06 §§5–7](06-ordered-audit.md), including mixed words with diagonal degree-one inputs.

**Counterexample to a stronger transfer claim.** In 10 §5 two curved algebras have identical depth and are filtered isomorphic with identity leading unary part and exact actions. Both satisfy the ordinary vertex charge estimates. With $\alpha>d$ only one admits the charged contraction, for any finite budget $B>A$. The obstruction is the explicit cycle (38). At $d=0$ the ordinary ideal test already fails in the second presentation. This is an algebraic counterexample to transfer without charge control. It leaves the charge-preserving comparisons of 03 intact.

## Dependency ledger

| Result | External or preceding inputs | What must be checked in a new application |
|---|---|---|
| Locally finite lifting | The one-variable property of the coefficient algebra, stated explicitly in 07 | Central characteristic-zero field, positive functional degree, local finiteness through each bound |
| Common chart | [Earlier analytic notes](reference/R3-stabilization.md), the ordinary equations, [FOOO I](https://arxiv.org/abs/1503.07631v1) chart definitions | Conditions 08 §2, especially matched cokernel compatibility at actual zeros and smooth recovered interior sources |
| Relative graph | [R1](reference/R1-determinant.md), [R2](reference/R2-stokes.md), [R4](reference/R4-relative.md), [FOOO I](https://arxiv.org/abs/1503.07631v1) and [II §17](https://arxiv.org/pdf/1704.01848v1#page=59) via 03–04 | Common lifted footprints, admissible collars, oriented ordered products and submersions. Smoothness of a generic homotopy of counts is insufficient. |
| Finite cycles | Exact action on a fixed complex, positivity and the reduced space described in [R5](reference/R5-bar.md) | For §3A preserve signed charges. For §3B preserve the reduced space and obtain enough orders for the uncharged test. A general (M) arrow need not do both. |

[02](02-ordinary-reductions.md) remains the simpler construction when the old inclusions extend to configurations satisfying neither equation. [03 §§3–5](03-relative-comparison.md) gives ordinary transport between independent sufficiently small endpoint scales. [05](05-fixed-models.md) gives the stronger conclusion of an actual all-order transferred isomorphism for two fixed models under its cofinal comparison hypotheses. No priority claim is made for these notes.

## Reproduce the finite checks

At the repository root, use Python 3.10 or newer. The second command also needs Lean 4.36.0 on the search path.

```sh
python -B comparison-audit/check.py --local
python -B comparison-audit/check.py --local --lean
python -B comparison-audit/check.py --instance comparison-audit/cycle.json
```

[check.py](check.py) uses the Python standard library. Omit `--local` to skip the cross-directory source fingerprints in [inputs.json](inputs.json). The file [Check.lean](Check.lean) uses Lean 4.36.0 and Std. [SHA256SUMS](SHA256SUMS) excludes itself and the [execution log](validation.txt).

In the exact rational solver each letter is one character with a pair of weight and cost. Each relation specifies `A`, `beta` and a map `terms` from input word to coefficient. The empty string denotes the empty word. Absent terms are assumed zero. Fractions may be written as strings. The solver independently substitutes every returned primal or dual certificate.

| Input setting | Question answered |
|---|---|
| No shift or length cap | Is there a witness for 06 (14) with (15)? |
| Positive `delta`, as in [example.json](example.json) | Does the shifted finite test in 06 §5 work with positive input costs and zero output charge in the shift? |
| `raw_length`, as in [cycle.json](cycle.json) | Do the **original** marked-slot equations hold through that length, including negative context weights? A failed test gives a finite cycle. |

Use `strict` to impose $S<B$. The last two settings are mutually exclusive. The example cycle has rows $1,X,\ldots,X^5$, each with dual weight one. All fifteen columns cancel. The scalar right side pairs to one. Enumeration is exponential in the length cutoff.

The additional tests in 11–15 cover the flag inequality, rational boundary interpolation, model integrals, planar trees, filtered matrices, mass averages, cut restrictions and sampled angular windings. Six new Lean lemmas check the rank and flag bounds, preservation of a nonzero value by injection, the positive scalar average and two weighted identities. They do not verify the geometric degree, identify a Fredholm cycle or prove existence of coherent perturbations.

The earlier checks cover finite rational identities, explicit Newton steps, matrix calculations, signs, tree rules, whole-word morphism identities and small certificates. The Lean proofs include the abstract nilpotent extension step, rational support propagation and the finite telescoping calculation. They do not formalize the moduli theory, the coefficient division ring, the full lifting theorem or the analytic hypotheses.
