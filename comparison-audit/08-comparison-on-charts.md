# Ordinary comparison using the given finite-dimensional charts

## 1. Question and result

In 02 the individual obstruction maps and their inclusions had to be defined even on configurations satisfying neither old equation. The hypothesis on inclusions is strong. This note constructs the arrows needed in 04 using factorization data **on the original charts only**. It is a sufficient criterion for ordinary comparison. It does not follow from axioms for pushforwards alone.

Use the fixed finite Euclidean disk hierarchy, the ordered outer collars and the spin conventions in 02–04. At each index use the same space of intrinsic configurations and the same unperturbed problem. Write $D(u)=0$ for the problem in a local fixed-core description, with slice, trace, matching and any other unchanged rows included when differentiating. A source acts only in the allowed vertical rows. At a true solution $u$ denote the linearization by $L_u$. All tangent and cokernel identifications use the same trivializations and are invariant under the fixed-core changes. At a corner use the deepest stratum first and the specified independent free normal coordinates. Work with trivial isotropy. Require the actual normalized face and evaluation identifications in 03. Equality of numerical operations alone is insufficient. Keep the regular pure diagonal constant problems fixed.

**Theorem 3.** Let $A$ and $P$ be two systems satisfying the chart conditions of §2 on the same hierarchy. Then there is a single ordinary oriented Kuranishi system $C$ with product-compatible KK-embeddings
$$
                       A\longrightarrow C\longleftarrow P .            \tag{24}
$$
One can use any finite number of systems. Neither their obstruction ranks nor their realizing forms need to be independent. No extension of an old coordinate change to the new equations is required. If the actual perturbed endpoints instead receive $A$ and $P$ by embeddings as in 02, compose the resulting zigzag. In both cases 03–05 apply with their stated hypotheses on CF germs, smallness and the selected framed construction.

The finite argument below uses the definitions of chart and KK-embedding in [FOOO I, Definitions 3.8 and 3.20](https://arxiv.org/pdf/1503.07631v1#page=24). It does not use the extra factorization property of a thickening. A useful comparison is [FOOO, Construction II, Definition 9.11 and Proposition 9.15](https://arxiv.org/pdf/1808.06106v2#page=45), which use inclusions of obstruction bundle data. The two constructions have different input conditions.

## 2. Explicit local input

Write $(V_p,E_p,s_p)$ for an old chart, in either system. Trivialize the finite-rank bundle locally. All conditions are germs near the true solutions and may be checked after open restriction.

1. There is a realization $u_p(v)$ of chart points by actual configurations, giving the prescribed underlying object at a zero. A chart change $(\phi_{pq},j_{pq})$ preserves this configuration on its domain and satisfies $s_p\phi_{pq}=j_{pq}s_q$. Evaluations are those of this configuration and the two old systems have the same evaluation convention. The lifted domains, branch labels, unsmoothed lengths and product formulas are part of the configuration. On the pure bands use the lower realizations with the independent free normals. The intrinsic equality forgets the auxiliary slice data.
2. On $V_p$ there are smooth linear maps $B_p(v)$ from $E_p$ to allowed interior vertical sources with
   $$
                     D(u_p(v))=B_p(v)s_p(v).                         \tag{25}
   $$
   Use the usual common-core trivializations for these forms, supported away from nodes and the boundary, on compactly contained patches. This is one equality on the finite chart. We do **not** require $B_pj_{pq}=B_q$ on old chart points. No $B_p$ on a space of maps is input.
3. At each true solution in the chart, the derivatives in (25) give the commuting square with horizontal maps $ds_p,L_u$ and vertical maps $du_p,B_p$. Require induced isomorphisms
   $$
              \ker ds_p\xrightarrow{du_p}\ker L_u,\qquad
              \operatorname{coker}ds_p\xrightarrow{[B_p]}
                                      \operatorname{coker} L_u .     \tag{26}
   $$
   They preserve the given determinant orientation. The cokernel identifications agree under chart changes **at true zeros**. Thus $[B_p j_{pq}]=[B_q]$ as maps to the Fredholm cokernel at those zeros. On each pure product require that the old map to the **matched** cokernel agree with that induced by the product of the old factor realizations, under the usual identification obtained by keeping or eliminating the matching rows. This holds in particular if the old sources at true product centers are the direct sums of the factor sources. Section 6 explains why equality only after projecting to the separate factor cokernels would not suffice. The definitions include the boundary faces or, equivalently here, the deepest-stratum versions with independent free collar normals. For the usual finite reductions by a surjective augmented equation (26) follows by projecting the kernel equation to the auxiliary coefficients. Cokernel compatibility holds, for example, when the old obstruction changes realize the same inclusion at zeros. Neither statement follows from virtual dimension alone.
4. Use the fixed-core local calculus of R3 §§2–6 and R4 §2 for the simultaneous problems. Specifically, there are intrinsic domain coordinates and interior measurements (moments against smooth test densities on persistent compact parts) smooth on the original charts. Their differentials detect every nonzero intrinsic vector of $\ker L_u$ on the stratum including the retained domain directions. Such measurements separate true configurations locally and allow nested bumps with a support buffer as in R4 §2. All local coefficient families, reexpressed by the moment procedure of §3, give smooth fixed-core equations with the stated Fredholm linearization, including under recutting and simultaneous stabilization. The ambient recutting assertion here is the one for the actual Euclidean equations with smooth compactly supported interior sources. We impose it as a separate analytic input. In a smooth fixed Banach chart, separating continuous linear functionals suffice for the measurement condition. In the disk application a variation with fixed domain annihilated by all interior test densities vanishes on all thick interiors. The end is determined by the traces and the end equation of R3. We require the measured domain coordinates to include any residual variation of the domain. No differentiability of translation on an open Sobolev ball is invoked.
5. Use the stratumwise output submersions of the old charts, and the finite lower-closed hierarchy of 02. Work after the common product collar operation of 03 §1a if necessary. Local recipes on unsmoothed cuts mean restrictions of the actual configurations before imposing any new equation. All choices can be transported on identical separated copies when the initial realizations are so identified.

These hypotheses concern ordinary charts. The framed problem, any homotopy between the systems and mixed obstruction space inclusions do not appear in them.

## 3. Recovering the original chart point with auxiliary coordinates

Fix an anchor chart $V_a$ centered at a true point. Choose a finite vector $m_a$ of the measurements of §2(4) so the map
$$
                 v\longmapsto (m_a(u_a(v)),s_a(v))                  \tag{27}
$$
has injective derivative at the center. Indeed the derivative of $s_a$ first restricts a possible kernel vector to $\ker ds_a$. The measurements separate that finite-dimensional kernel by (26). Select finitely many by successively decreasing the kernel dimension. At a corner retain all independent free boundary coordinates, or first perform the construction on the stratum and append these coordinates on the product band.

Project onto a nonsingular square minor and invert in local coordinates. This gives a smooth left inverse $R_a$ of (27) near that center, after shrinking. At a corner use the smooth extension of the local coordinate functions to an open Euclidean neighborhood for this inverse, restricting back on the old quadrant. The same applies to the finitely parameterized smooth source in the fixed-core coordinates. Retaining the normal coordinates in the minor permits inversion on each stratum. Only an inverse on the image is asserted. Define
$$
            \widetilde B_a(u,z)
                 =B_a\big(R_a(m_a(u),z)\big)                        \tag{28}
$$
in the fixed interior trivializations, returning the resulting source to the current configuration. At $(u,z)=(u_a(v),s_a(v))$ this is exactly $B_a(v)$. The symbol $z$ is a **new independent variable** in the target problem. One cannot, in general, recover $v$ from $u_a(v)$ alone.

Each new formula is saved once on its patch, including the choice of inverse and the source coordinates. It is used unchanged wherever the corresponding label recurs. Formula (28) supplies an extension of one local family, with no equality between two such extensions assumed. Old coordinate changes will occur only inside maps **from** the old charts.

## 4. One ordinary space away from the outer bands

For each old system independently, choose finitely many anchor charts as in §3 with smaller neighborhoods covering the relevant compact part. Take a measurement partition $\chi_a\ge0$ of sum one there and on a neighborhood of the true set in the comparison configurations. For instance normalize finitely many bump functions by their positive sum. For each anchor choose a second cutoff $\eta_a$ equal to one on a neighborhood of the support of $\chi_a$, supported strictly inside the closed activation region of $a$, itself inside the anchor patch. All supports and margins in this statement can first be chosen around the true set. The inequalities persist on the finitely many local configurations in use after restriction. At a center $p$ take the union of active labels from both systems, retaining their system labels even for identical functions. Every nearby center $q$ has a sublist because activations are closed. All active anchors of a given system at $p$ have old chart changes from that system's $p$-chart.

Use a pair $(r_a,z_a)\in E_a\oplus E_a$ at each active label. The proposed new chart and section are
$$
       D(u)=\sum_a\widetilde B_a(u,z_a)\,r_a,\qquad
                      s_C=(r_a,z_a)_a .                            \tag{29}
$$
For each old system separately, embed its chart by $u=u_p(v)$ and the bundle map
$$
   e\longmapsto
   \big(\chi_a(u)j_{ap}(v)e,\ \eta_a(u)j_{ap}(v)e\big)_a            \tag{30}
$$
on its own labels, zero on every other system. The point coordinates in (29) are (30) at $e=s_p(v)$. A source with $\chi_a\ne0$ then has $z_a=s_a(\phi_{ap}(v))$. Its contribution to the equation is
$$
     \chi_a(u)\,B_a(\phi_{ap}(v))s_a(\phi_{ap}(v))
                      =\chi_a(u)D(u)
$$
by (25). If $\chi_a=0$ its contribution is zero whatever its auxiliary variable. Summation gives (29). At least one nonzero weight multiplies a bundle injection, so (30) is a fiberwise injection.

At a true zero the linearized equation of (29) is $L_u\dot u=\sum B_a\dot r_a$. Variations of the source maps have been multiplied by $r_a=0$. Projection of the sum to $\operatorname{coker}L_u$ is onto by (26) for any active contributing anchor. Thus the enlarged equation is regular and gives a finite chart by the implicit function theorem. Its zero footprint is the old one. Its virtual dimension is unchanged, since the added coefficient dimension is also the added section rank. The tangent kernel of its section identifies with $\ker L_u$. Its obstruction cokernel identifies with $\operatorname{coker}L_u$ by
$$
        (\dot r,\dot z)\longmapsto[\textstyle\sum B_a\dot r_a].
$$
The kernel of this displayed map consists precisely of coefficient variations admitting a lift to a solution of the linearized equation, proving the identification. At a zero, (30) induces on cokernels $\sum\chi_a[B_a j_{ap}]=[B_p]$ by (26). On tangent kernels it induces $du_p$. This checks both isomorphisms without differentiating an old obstruction inclusion away from its own domain.

The tangent map of the proposed embedding is injective. A kernel vector first satisfies $ds_p=0$ since (30) is injective, then vanishes by (26). Restrict locally to get a smooth embedding on a neighborhood of the center, using the constant rank theorem. In the two complexes of tangent and obstruction spaces the vertical arrows are now injections inducing isomorphisms on kernel and cokernel. The quotient two-term complex is acyclic by the exact sequence of complexes, precisely the normal derivative isomorphism of I (3.1). The same argument on the stratum gives the corner version, with preserved normals. The evaluation on (29) is the actual configuration evaluation, hence is submersive on strata at zeros by restriction to the embedded old chart. Shrink about these points. Orient (29) using its two kernel and cokernel identifications. This agrees with stabilization of the operator determinant, since the two copies of each added coefficient space occur once in the tangent stabilization and once dually in the section rank. Use matched quotient orientations before permutations. Equation (26) then proves orientation preservation of each embedding.

## 5. Changes, domains and the old cocycle

For nearby centers use the intrinsic map and extend by zero in missing pairs $(r_a,z_a)$. Equality of the formulas in (29) for all retained labels, including their recovered coordinates, gives the target equation. Recovering both lists is simultaneous by R3. A new coefficient with zero $r_a$ contributes zero. The target chart near the image is given by its augmented equation, and setting the missing pairs to zero gives the original local chart there. Restrict to the open change domains about the true representatives. The normal derivative is an isomorphism by the same two-complex argument, or by solving any prescribed added coefficient variation with the smaller surjective augmented system. At a true common point all zero extensions commute. In fact they commute on the entire common domain because the intrinsic object and each retained pair are unchanged, including in a third chart.

For the embedding of an old system, shrink its $p$-chart into the domains of **all** active changes to its anchors. There are finitely many at $p$. For a smaller center $q$ in this footprint, each retained anchor $a$ satisfies
$$
        j_{ap}(\phi_{pq}(v))j_{pq}(v)=j_{aq}(v)
$$
on the common domain by the old cocycle. Here $q$ is in the footprint of the change to $a$ since the $p$-chart was restricted inside that change domain. Restrict the $q$-chart and the changes by the open preimages of the domains in use. This retains the zero representatives. The cutoffs use the same intrinsic configuration, so (30) commutes for each retained anchor. If the $p$-list contains an anchor absent at $q$, both cutoffs for that anchor vanish on a neighborhood of $q$. Restrict the change there. In particular its entire **bundle** contribution vanishes. This proves naturality on the weak change domains. The argument never composes two old changes on a map solving (29) outside the old charts.

## 6. A hazard at a product

The intrinsic equation on a genuinely cut product includes matching. Cokernels of the factor operators alone need not detect this row. Here is the linear argument required in the induction.

Let $V_j$ denote the old factor tangent spaces and $X_j$ the configuration tangents at a true center. Put $s'=\bigoplus ds_j$, $L=\bigoplus L_j$, $D'=\bigoplus du_j$. Write $M:X=\bigoplus X_j\to Y$ for the derivative of all matches and $M_V=MD'$ on $V=\bigoplus V_j$. The latter is onto by solving for each child output on the old charts away from the vertical output root. Thus $M$ is onto as well. All these assertions apply on the indicated strata. Write $L^m=L|_{\ker M}$ and $s^m=s'|_{\ker M_V}$. Equivalently one can keep $M$ as a separate equation, since it is surjective. There is an exact sequence
$$
 0\longrightarrow Y/M(\ker L)
  \xrightarrow{\partial}\operatorname{coker}L^m
  \longrightarrow\bigoplus_j\operatorname{coker}L_j\longrightarrow0.
 \tag{31}
$$
For $y\in Y$ choose $Mx=y$ and put $\partial[y]=[Lx]$. Changing $x$ by an element of $\ker M$ does not affect the class, nor does adding an element of $M(\ker L)$ to $y$. If $Lx=Lx'$ with $Mx'=0$ then $y=M(x-x')$ comes from $\ker L$. This proves injectivity. Projection to the ordinary cokernel is onto, and any class in its kernel is represented by $Lx$, proving exactness. The same sequence holds for $s',M_V$. Since $D'$ identifies the kernels and preserves all evaluations, the two left terms agree.

Suppose $B_j^0$ are the actual old obstruction realizations at the product center and $B_j^1$ are effective factor maps constructed on the preceding levels. Each obeys $B_j^b ds_j=L_jdu_j$ for $b=0,1$. Both therefore induce the **same** map between the left terms of (31). Indeed a representative $s'v$ maps to $LD'v$ with $MD'v=M_Vv$ in either case. On the right terms they induce the respective sums of the individual cokernel maps. In particular, if the old maps are isomorphisms and on each factor
$$
                  ([B_j^0])^{-1}[B_j^1]=1+N_j
                 \quad\text{with }N_j\text{ nilpotent},             \tag{32}
$$
then the product comparison is $1+N$ with $N$ nilpotent. To see this, the old product map is an isomorphism by (31). After using it to identify the middle spaces, $N$ vanishes on the left term and induces $\bigoplus N_j$ on the quotient. If all $N_j^h=0$, then $N^h$ lands in the left term and $N^{h+1}=0$. It follows that $1+\sigma N$ is an orientation-preserving isomorphism for every real $\sigma$ by the finite geometric inverse and the path from $\sigma=0$.

**Failure of the stronger equality.** Take a single nontrivial linear factor with $V=X=\mathbb R$, obstruction and equation space $\mathbb R^2$, $s'v=Lv=(v,0)$, $D'=1$, $M=M_V=1$. The other branch can be a point with constant evaluation. The two maps on the obstruction space
$$
                     I,\qquad \begin{pmatrix}1&1\\0&1\end{pmatrix}
$$
agree on the unmatched cokernel, preserve the complex and are oriented. After matching the tangent is zero and both obstruction directions survive. The maps on the matched cokernel differ. Their difference squares to zero. In particular one cannot simply identify matched cokernels with sums of factor cokernels.

## 7. Construction on all the ordinary spaces

Induct in increasing ordinary complexity. At the current level take $3w$ smaller than every lower pure product width and the available widths of the old products at this level. Use the same unsmoothed coordinates, normalization and occurrence convention as R4. At a true center cut **all** edges with $d_e\le2w$, where $d_e$ is distance from the outer face. When there is at least one such edge, inherit the list of target pairs from the lower problems with their actual occurrences. There is only one list, independent of which old system is being embedded. When there is no cut there is no inherited list.

Choose a smooth function $\sigma$ equal to one when some $d_e\le5w/4$ and zero when all are at least $3w/2$, for instance $1-\prod_e(1-h(d_e))$ with those two thresholds for $h$. Choose $\theta$ by the same rule, equal to one when some $d_e\le3w/2$, zero if all are at least $7w/4$. These are smooth on the collar, extended by zero away from it. Use new anchors on the compact region where every $d_e\ge5w/4$, with activations strictly outside the band where some $d_e\le w$. Arrange the new partitions of §4 on a neighborhood of this compact set. The products $(1-\sigma)\chi_a$ extend by zero across the region where no new partition is needed, with a buffer.

Use exactly equation (29) with the inherited and new columns together. Inherited formulas (28) are read on the truly cut configurations as in R3. They are fixed functions of those configurations and their own $z$ variables. They never ask for an old chart inverse on a solution of the enlarged equation. For each old system the embedding on a chart is the following single bundle map, evaluated on its section for the chart map.

* For inherited pairs use the lower product embedding, multiply **every** $r$ component by $\sigma$ and **every** $z$ component by $\theta$.
* For each new anchor use (30) with $\chi_a$ replaced by $(1-\sigma)\chi_a$ and with $\eta_a$ unchanged. Use zero on the other systems' new labels.

If $\sigma>0$, all inherited $z$ components are unchanged and the product realization gives exactly $\sigma D(u)$ in the vertical equation. The matching and unaffected rows are zero. If $\sigma=0$, none of the inherited sources contributes. The new anchors give precisely $(1-\sigma)D(u)$. Thus we have a map to (29). For the bundle injection, a positive new weight gives an injection through an old chart change. If $\sigma=1$ the inherited map is the full product injection. Multiplying $z$ by $\sigma$ in the first rule would have spoiled recovery on the transition. Keeping $z$ forever would have spoiled zero extension when the last cut disappears.

**Normal derivative at a mixed center.** At a true zero the effective coefficient map from the old obstruction bundle to vertical sources is the sum of the columns of (29) applied to the $r$ part of the bundle map just defined. Write it $B^1$. Its chain equation is $B^1 ds_p=L_u du_p$ by differentiating the point identity. For new anchors its induced map to the cokernel is $(1-\sigma)[B_p]$ by (26). For the inherited part use the product of the lower effective maps, multiplied once by $\sigma$. By induction (32) holds for the lower maps. The old comparison on the product is the one of $B_p$ by §2(3). The total map relative to $[B_p]$ is therefore
$$
           (1-\sigma)I+\sigma(I+N)=I+\sigma N ,
$$
where $N$ is nilpotent by (31). The case with no inherited part is §4. This proves (32) at the current stage and surjectivity onto the full cokernel, including the matching rows. The implicit function, normal quotient, orientation and evaluation arguments of §4 apply. The proof uses a convex combination of these two specific maps. Two arbitrary oriented invertible linear maps can average to zero.

**Multiple cuts and chart changes.** For a nearby $q$ the active cuts form a subset of the cuts at $p$. Restrict so every cut at $p$ persists below $3w$. If at least one remains active at $q$, refine its factors by the omitted ones. Each omitted edge is inside a pure band on the lower levels. The old products, lower target columns and both parts of the lower bundle maps are the fully refined products there by induction. Consequently the current-stage weights $\sigma,\theta$ are the same functions of the same intrinsic coordinates on both sides, and the same occurrences are used. For a newly active whole-space formula the old anchor cocycle of §5 applies. If the last cut disappears, $\sigma$ and $\theta$ both vanish on a buffer before disappearance. Every inherited contribution to the bundle map is then zero. This proves the mixed squares, with the open restrictions of §5. Sublist changes on the target itself use zero extension. It is immaterial whether the old bundle maps vanish on a general new configuration, since those bundle maps are used only with old chart arguments.

For a triple, refine all retained cuts first at the largest list. Extra cuts are retained only in pure bands of the lower systems. The two zero extensions agree as maps on each occurrence, including the auxiliary pairs. A lower label here refers to the actual cut factor on which its formula was defined, which need not be one vertex. For a specified outer face $d_e\le w$, there are no new anchors, both multipliers are one, and refining all the other cuts on either side gives the identical lower product with the independent normal. This proves the product assertion on an open band after shrinking. At normalized corners the same rule retains each occurrence separately and commutes with permutations forgetting cut order. A permutation of paired auxiliary blocks acts on the stabilized kernel and the obstruction determinant together, with cancelling signs. The original normal order is unchanged.

The finite induction proves (24). It requires the old product realizations on the actual old charts. In particular it does not require a lower cutoff or a lower transition map of an old system to act on a map failing its defining equation.

## 8. Scope tests

* **A chart requiring the auxiliary variable.** For the regular scalar problem $D(u)=u$ take $V=\mathbb R$, $s(v)=v$ and $u(v)=v^2$. The source is $B(v)=v$. The linear complexes at zero are both acyclic. The sign of $v$ cannot be recovered from $u$ alone. In (29) use $\widetilde B(u,z)=z$ and the map $r=z=v$. Then $u=zr=v^2$ and the normal quotient is regular. This tests the local equations only.
* **On-chart factorization need not give column compatibility.** Let the true locus have a free coordinate $t$, let $D=(x^2,y^2)$ and use the same section and identity trial maps and chart changes in both patches. Take $B_1=I$ and $B_2$ with rows $(1+y^2,-x^2)$ and $(0,1)$. Then $B_2s=s$, and the maps coincide at all true zeros, but $B_2j\ne B_1$ at generic chart points. The supplied realization fails the column equality of 02. Formula (30) works as given without choosing new old realizations.
* **Why the true cokernel check is retained.** At a point with zero tangent and a two-dimensional ineffective obstruction, identity and negative identity have the same orientation and can both realize the zero section. Their equal-weight average is singular. Equality on the corresponding cokernel, or another proved invertibility mechanism, is a real requirement of this construction.
* **Missing input in (V).** A signed integral supplies neither (25) nor (26). Even the pointwise rank of the kernel of an arbitrary presentation is not fixed by all its pushforwards. The next note gives elementary examples and a second comparison criterion that handles some of these failures.
