# Passing through a collar at the orders that detect depth

## 1. The issue of the fixed source

Let $Q_F^0$ be the single structure on the original local complex from D4. Let $d_F=\sup_{b\in\mathfrak m C_F^1} v(\Delta_{Q_F^0}(b))$ where the superscript here and below denotes **unsuspended** degree. We first recall why its upper bound needs no uniform scale in the family of integrations.

Take a positive input $b$, with zero allowed, and a bound $B$ as in D3. Select a cut using $v_*=\min(v(b),g)$ as in (9) of D4. Include the graph problem through total order zero. Its negative area is bounded by $B$, so the number of external insertions and positive-energy nullary terms is bounded. Include the extra flag for a distinguished slot. Use the cut closure in D3, and choose one sufficiently small $s$ after taking this finite list. Any unknown higher coefficients in the image of $b$ may be set to zero beyond the working order. The evaluation of the graph identity through the required order is independent of this extension. The ordinary curvature on the graph is exactly that of $Q_N(s)$, at the fold of $U_{F*}(s)b$. Its diagonal one-form vanishes on the output test patch. The endpoint degree of absolute value one forces
$$
       v\big(\Delta_{Q_N(s)}(\Pi U_{F*}(s)b)\big)\le B.
$$
Indeed every scalar term has a multiplier of order at least $-B$ and a curvature slot. If the curvature vanished through $B$, the scalar identity would vanish through zero. The finite fold is strict, and (9) of D4 gives $v(\Delta_{Q_F^0}(b))\le B$. Using both strict arrows identifies the two fixed depths. At $b=0$ the nullary term has positive valuation, giving $0<d_F\le B$. The same proof gives $d_F\le L_P$ with 07 when applicable: keep the working cut at the original $B$ but use the sharper estimate for the outer scalar multipliers. D5 does not enter this argument. In particular there is no cohomology vanishing restriction here.

## 2. Geometric separation at a closed energy window

Assume the ordinary geometry and ordinary virtual data (V) of the manuscript for the closed target $X$. Assume
$$
                       C_{\rm esc}=(R^2-\rho^2)\tau>d_F .
$$
Choose a closed energy window $[0,D]$ with $d_F\le D<C_{\rm esc}$, for example $D=d_F$. It is essential that the coefficient at $D$ be retained. With $M_E\ge\max(B,D)$ choose the band of the manuscript's finite flux proposition, with $C_{\rm esc}-\eta_0>D$. Reserve a wider standard collar than the one on which the local complex terminates. Use the proposition with that wider short collar. The resulting finite almost complex structure is fixed before considering inputs.

Choose three radii strictly between $\rho$ and the end of this wider standard collar, in increasing order. Put all nontrivial inner evaluation supports strictly inside the first. Restrict the local complex at the second, or choose the three radii around the already fixed end of that complex. Use the third for the exclusion of exterior evaluations. All choices may have positive margins. A nonconstant stable tree meeting the third closed sub-ball and going past the core either stays in the core or crosses the band: if it were contained inside the Darboux region, Stokes at a regular intermediate cut and exactness would force the positive crossing flux to vanish. A tree wholly in the conical annulus is constant by exactness. The same cut computation applies to a tree with a sphere component. In the crossing case the area is greater than $D$ by the chosen flux estimate. A constant tree with switches lies at a double point, and there is no double point in the collar. A constant tree with external diagonal flags only has no switched edge: a nonempty forest of such edges has a leaf where it would impose a single jump around one constant disk.

It follows that, through $D$, every nontrivial disk operation after removing the diagonal de Rham terms comes either from the inner ball or from a compactified image entirely separated from the smaller collar. For an evaluation-only formulation it suffices to apply the same argument to any evaluation, without distinguishing the output. The sets are separated **on whole compactified images**. At a finite cut (V) supplies the support margins for all inputs and outputs. In a normalized face a nontrivial inner and a nontrivial exterior factor cannot meet in this window. No mixed identity of relative homology classes is needed.

Write $d_{\rm R}$ for the bar coderivation consisting of the diagonal differential and signed wedge, zero on the remaining slots. In the upper-bound window we obtain the decomposition
$$
             Q_X=d_{\rm R}+K_{\rm in}+K_{\rm out}.                    \tag{14}
$$
Each $K$ depends only on data in its own region and gives diagonal outputs supported away from the separating open collar. Point labels are confined to their own region. Each $K$ includes the zero-area polygons with switches on its side. A nullary term is allowed.

## 3. Locality and a replacement lemma

Here is the precise algebraic lemma. A multilinear Taylor component localized on a region depends only on restrictions there, takes value zero if any required slot restricts to zero there, and outputs diagonal forms supported in a smaller closed subset or point lines of that region. Use two disjoint open regions with such closed supports on opposite sides of the collar. The identity is global. For a local Taylor component on $F^+$ with those margins, denote by $\widehat K$ its extension to the closed source by restriction of inputs and extension of the result by zero. This is smooth including derivatives because the output vanishes on an open collar. This notation only extends the nontrivial localized components. No extension by zero of a general smooth form or of $d_{\rm R}$ is used.

**Lemma.** If (14) is square zero, then $d_{\rm R}+K_{\rm out}$ is square zero through the same cut. For any other inner solution of $(d_{\rm R}+K)^2=0$ with the indicated support, $d_{\rm R}+\widehat K+K_{\rm out}$ is square zero there. If $U$ is a local filtered isomorphism with identity unary part at energy zero and all Taylor corrections localized in the inner region, then the map with identity on the full complex and the extended Taylor corrections is an isomorphism of the two glued systems with identical $K_{\rm out}$.

**Proof.** It suffices to project the coderivation identity to length one. Each mixed insertion of a nontrivial inner and a nontrivial outer operation vanishes by the input test. This includes either nullary possibility. Terms with $d_{\rm R}$ only are square zero. Insertion with $d_{\rm R}$ preserves the localization of the resulting commutator since the differential and wedge are local and point-sector zero. The remaining inner and outer errors are disjointly supported, so their sum vanishes only if each vanishes. The independent inner equation extends across the open collar by zero in every correction, proving the replacement assertion.

For the morphism relation on length one, composing a correction with a $K_{\rm out}$ insertion gives zero. Applying $K_{\rm out}$ to any partition using a correction also gives zero. What remains on both sides from $K_{\rm out}$ is exactly $K_{\rm out}$, from the single identity on the first side and the partition into single identity slots on the other. For its nullary term this is the empty partition. On the rest the identity is that of the local morphism on the first region and the trivial identity away from it. This also holds for a wedge acting on correction values and arbitrary other inputs, since the restriction of the latter suffices on their supports. The inverse extends by the same argument or by positive-complexity recursion. $\square$

In particular, by (V)(iii) the inner ordinary integrations of D3 may be used first on the identified ordinary parts at a finite cut and then extended, in exactly the sense that (V)(iii) permits prescriptions of the selected data. In the separated window one can instead keep the exterior integrations in (14) unchanged and use the indicated packet data for the inner components. The normalized products split by the separation proved in §2. The diagonal constants have identical de Rham normalization on both regions. This latter argument is at the level of the correspondences actually needed through $D$ and requires no global continuation of a changed perturbation beyond $D$.

## 4. The comparison square on precisely the needed Taylor coefficients

Take the same exterior terms in the two columns, and write $R$ for restriction to $F^+$, retaining the inner point lines. D4 and the lemma give a commuting square through the cut:
$$
\begin{array}{ccc}
 d_{\rm R}+\widehat{(Q_F^0-d_{\rm R})}+K_{\rm out}
   &\xrightarrow{\ \widehat U_F(s)\ }&
 d_{\rm R}+\widehat{(Q_F(s)-d_{\rm R})}+K_{\rm out}\\
 \downarrow R &&\downarrow R\\
 Q_F^0 &\xrightarrow{\ U_F(s)\ }& Q_F(s).
\end{array}                                                         \tag{15}
$$
Here $\widehat U$ includes the full identity as just defined. Both vertical arrows are strict to the cut. The comparison with a different presentation of the packet family uses §5 of D4, or the finite one-parameter comparison at small common scales followed by the scale isomorphisms. **The top left corner is a fixed full window only when the exterior data themselves are fixed there.** The bottom left is the same fixed algebra at every cut without any such qualification. The top right uses actual finite geometric systems. The top left uses the transported inner calculation and need not be a raw single-disk pushforward.

For the depth consequence, suppose a given closed algebra $\mathcal D_X$ has comparisons to the top right through the required finite orders as in (M). This includes a closed calculation whose restricted coefficients already agree with that column after the selected comparisons. For a positive input with $v(\Delta_{\mathcal D_X}(b))>d_F$, work through $D=d_F$, choosing the arities according to the positive input and nullary gaps, including the ordinary and comparison trees. If using a larger fixed $D$, one need only test the coefficient through $d_F$. The comparison maps the input to one with curvature zero through $d_F$. Move down the right side of (15), then along the inverse lower arrow. By (9) of D4 there results a positive local input with curvature zero through $d_F$. All unspecified terms of that input beyond the cut may be filled by zero. Local finiteness of Novikov series implies that zero through $d_F$ means order strictly greater than $d_F$, or infinity. This contradicts the definition of $d_F$. Therefore
$$
                      \mathfrak d(\mathcal D_X)\le d_F .              \tag{16}
$$
The same argument excludes a violation on the left column itself, independently of the outer coefficients. There is **no need to fix the exterior data coherently across unrelated tests** for the implication about a single $\mathcal D_X$ mapping into those tests. The fixed source algebra in (M) and the fixed local target are indispensable in that statement. For any $b$ with a positive valuation bound, the proof gives the exclusion directly in the raw finite system with the corresponding sufficient arity. A family of unrelated finite exterior tests alone does not define a new full algebra on $\Omega(L)$.

Thus the following issues have different logical status.

* The local forced calculation never needs a perturbation theory on the closed target.
* The closed estimate through the detection threshold uses only separated ordinary systems and the comparisons of (15). A supplied compatible exterior window gives an actual fixed window on the original closed cochains. Every full extension of that window has the same upper bound.
* Merely knowing that arbitrarily large **finite** exterior data exist does not prove that a prescribed infinite closed model has maps into them. No isomorphism for arbitrary black-box virtual correspondences, and no extension of a changed finite closed calculation to all higher mixed energies, follows from the replacement lemma. This is a comparison or ordinary-system issue and cannot be hidden by renaming an algebra.

This last distinction is relevant to the wording of Theorem A. If it is understood to range over arbitrary preassigned closed models without (M), this argument does not establish that reading. The local construction, the finite closed tests, and the implication for mapped models are separate mathematical statements.
