# Version 2 proof map

The [manuscript](paper/main.pdf) controls the notation and statements. Section 2 fixes the grading, signs, Novikov lattice and finite cuts. The diagram below records logical dependencies. Arrows out of a hypothesis denote use of that input.

```text
(V) -> two-ended cap and fold (3–4) -> depth of the exact closure
                                     |
(G₀) -> framed disk and Stokes (5–6) +-> A, local estimate -> B, switch ideal (8)
                                          |                      |
                                          +-> collar (9)         +-> leading term
local nonzero curvature + (V) ----------------> C, all-scale tests (9)
fixed source and boundary germ ---------------> D, sharp counts (10)
B + C(i) + trace construction ----------------> Corollary 11.1
(R) + suitable ordinary comparison -----------> (G₀) by Section 7
(R) + normalized nullary data + (V) ----------> Corollary 7.11 with single action
```

## Claims and their limits

| Result | Conclusion | Essential conditions |
|---|---|---|
| A | $0<\mathrm{depth}(\mathcal A_F)=\mathrm{depth}(\mathcal A_N)\le B$. The closed depth is at most the local depth if $(R^2-\rho^2)\tau>\mathrm{depth}(\mathcal A_F)$. | The geometry of §1, (V), (G₀). To transfer to a preassigned model require (M) pointing into the calculation model. |
| B | $T^B$ belongs to the commuting switch ideal in the quotient retaining order $B$. A unique degree-two switch gives exact local depth $A$ and the leading term in (1.3). | The local hypotheses of A and $H^1(F)=H^2(F)=0$ over the coefficient field. Cancellation is tested after collecting coefficients. |
| C | Closed depth is at most $A$ at any collar ratio. | (V), the conical geometry, a nonzero local nullary component of order $A$ and one of the stated signed-action, period or spectral tests. No general exclusion for arbitrary collars follows. |
| D | With $k$ required loose sections the smallest possible count is $2\max(k,j)-j$. The single-even-point spin case gives an integral unit differential. | The fixed-source hypotheses in §1 and §10. The count and the free algebra calculation use no virtual disk package. |
| E | Endpoint prescription, degree classification, chart recognition and ordered algebra. | Each part has its own hypotheses in the table below. |

## From the comparison notes to the proof

| Derivation | Final location | Decisive point |
|---|---|---|
| [12](comparison-audit/12-prescribed-corner.md) | Hypothesis 5.3, Proposition 6.1, Proposition 7.1 | A four-marked disk distinguishes perturbation germs even when every de Rham operation agrees. Support kills the unwanted positive-arity endpoint terms. |
| [11](comparison-audit/11-one-corner-disk.md) | Lemma 7.2 | Rescaling a forced disk yields a genuine one-jump disk of area at most $\pi D^2$. Existence alone gives no signed multiplicity. |
| [14](comparison-audit/14-presentation-test.md) | Definition 7.3 and Proposition 7.4 | Starting with the stated collared system, the extra square has degree zero. The true footprints survive while positive-area operations vanish. This changes Fredholm kernel and cokernel. |
| [09](comparison-audit/09-ordinary-families.md) | Hypothesis 7.5, Lemma 7.6 and Theorem 7.7 | The reference supplies oriented framed charts and analytic extension inputs. A common-footprint family supplies prescribed ordinary faces by the path formula (7.3). |
| [08](comparison-audit/08-comparison-on-charts.md) | Proposition 7.8 | Trial maps, allowed columns and matching-compatible identifications yield a common atlas. The matching term in (7.6) matters. |
| [13](comparison-audit/13-equation-ideal.md) | Proposition 7.9 | In the stated smooth embedded trial setting, (7.7) and $d_p\le1$ suffice with the orientation requirement. At redundancy two the averaging argument can fail. This example does not preclude every possible comparison. |
| [15](comparison-audit/15-isolated-degrees.md) | Theorem 7.10 and Corollary 7.11 | For isolated, boundaryless, index-zero nullary disks with point outputs and trivial isotropy, the diskwise signed degree test (7.8) classifies the unperturbed family. Other endpoints are free in the completion. Total degrees per output suffice for the numerical statement only. |
| [07](comparison-audit/07-locally-finite-lifting.md) | Theorem B.1 and Corollary B.2 | Functional Newton lifting, with the specified coefficient algebra, gives a zero intersection for a closed one-relation ideal. |
| [10](comparison-audit/10-finite-cycles.md) | Theorem B.3 and Example B.4 | A finite degree-zero cycle with empty coefficient one obstructs the bounded functional on the retained quotient. Exact action alone need not preserve charged support. |

The reference assumption (R) includes a collared oriented **unperturbed** framed atlas, its face identifications and the stated extension framework. For the single-action depth calculation, the reference identity at zero input detects some nonzero point coefficient. Agreement of the nullary degrees transports that coefficient. Nonpositive degree-one weights and strictly positive input valuation prevent cancellation. This avoids any graph comparison of the prescribed higher operations. It does not construct the reference atlas from (V).

## Notation

| Symbol | Fixed meaning |
|---|---|
| $n=2m\ge6$, $L\looparrowright X$ | Source dimension and graded spin immersion in the closed target |
| $F,\Lambda,\rho,R,\tau$ | Exact filling, loose link, inner and outer radii, least positive chord or orbit time |
| $h,x=(p,q),w(x)$ | Primitive on the filling, ordered input jump, $h(q)-h(p)$ |
| $y,A,U,E$ | Degree-two output, its positive weight, total input weight, disk area. In the exact problem $E=w(y)-U$. |
| $N_\rho,q_N,\Pi$ | Two-copy exact closure, fold to the short-collared filling, pullback of inputs |
| $\mathcal A_F,\mathcal A_N,\mathcal A_X$ | Local, auxiliary and closed calculation models |
| $T,v,b,\Delta$ | Novikov parameter, valuation, degree-one positive input and its full curvature |
| $B,D$ | Uniform bound $K_\Lambda\rho^2$ and a planar projection radius |
| $(V),(M)$ | Ordinary disk package and filtered model comparison, Hypotheses 2.1 and 2.2 |
| $(G_0),(G)$ | Input-free endpoint protection and its all-arity strengthening in §5 |
| $(V_{\rm pres}),(R)$ | Presentation requirements and analytic reference data in §7 |
| $\mathcal F,u_p,s_p,I_s,d_p$ | Geometric equation, trial, finite section, section ideal and redundancy |
| $\mathrm{wt},\chi,\varepsilon,q$ | Word weight, additive charge, empty projection and quotient differential in Appendix B |

## Editorial decisions

The two-copy sign, restriction and support argument occurs once in §4. The only parameter boundary calculation is in §6. Appendix A isolates the two convention checks. Appendix B separates ordered algebra from the commutative switch theorem. The one-arc compactness variant is outside the proof. The [working notes](comparison-audit/README.md) preserve alternate derivations and audit examples without adding them as assumptions to the main results.

The open implication is the passage from arbitrary genuine ordinary data with fixed regular diagonal constants to the relative graph data. The torus construction addresses the weaker presentation axioms. Neither the finite regressions nor the Lean statements certify that analytic passage.
