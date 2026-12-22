# Control experiment with altered virtual weights on actual compactifications

## 1. The logical distinction

There are two readings of the noun “virtual disk data” in [the earlier draft](https://github.com/u5n/loose-legendrian-floer-depth/blob/a70cf089028d7b504935788c343f09ec8d024e7f/paper/main.tex#L625). We isolate exactly the one tested by this construction.

* In the **presentation reading**, take compact oriented Kuranishi structures on the actual lifted stable-disk spaces, of the prescribed virtual dimension, with the orientations, evaluations, products, relative choices and perturbations specified in (V)(i)–(iii). This is stronger than asking only for an algebra satisfying Stokes. In particular the entire unperturbed moduli space, including all its normalized corners, must be presented. Denote this list by $V_{\rm pres}$.
* For the **Fredholm reading** require that the structures represent the virtual problem of the given Cauchy–Riemann section. One usual implementation is by finite reductions with their tangent and obstruction identifications. It is this interpretation that matters if the answer is to be a theorem about actual Floer counts. An abstract Kuranishi structure on a space is not automatically such a reduction. Compare [FOOO I, Definitions 3.8 and 3.20](https://arxiv.org/pdf/1503.07631v1#page=24) with [FOOO, Construction II, §9](https://arxiv.org/pdf/1808.06106v2#page=45) and [Pardon, implicit atlases and virtual cycles](https://arxiv.org/abs/1309.2370).

**Theorem 14.1.** On the genuine ordinary disk compactifications of 11 §4, starting from an ordinary product system as specified there, there are presentations satisfying $V_{\rm pres}$ for which the relative graph assertion (G) is impossible already with no external inputs. They preserve the true solution spaces, the underlying disk evaluations and all normalized products. Their transverse perturbed fibers over the old perturbations are nonempty for sufficiently small parameters. Every positive-area operator nevertheless vanishes. The zero-area calculations, including switched polygons, are unchanged.

**Scope.** The extra section used in the proof has local degree zero. Its orientation line is canonically trivial but it changes the virtual problem. The construction therefore disproves a derivation from the listed presentation properties alone. It does **not** furnish a counterexample among genuine Fredholm virtual cycles. This distinction applies even though the spaces are genuine disk spaces and the new charts satisfy the Kuranishi normal derivative rule between their own charts.

## 2. A rule for cutting and merging ordinary disks

Use the selected finite reductions and partitions of R4. Fix a finite lower-closed list, with a common collar width smaller than all ordinary product widths. One can also use a common additional outer collar as in 03 §1a on an already compatible hierarchy. Choose $c>0$ so that $4c$ lies in the genuine product bands. There are no nonconstant sphere bubbles here. Every factor has nonnegative integer mass $m=E/A$ where $A$ is the sole positive crossing action in 11. Mass adds under cuts. Retain zero-mass factors as ordinary factors throughout. They will carry no auxiliary variables.

At a center cut all outer edges with inward distance $d_e\le 2c$. The resulting finite tree of pieces is denoted by $\mathcal T$, with edge set $I$ and vertex masses $m_v$. Each piece may itself be a disk tree. Work on an open representative where all these cuts persist with $d_e<3c$ and the original data are actual products. Take a smooth function $\theta_e=h(d_e)$ in $[0,1]$, equal to one through $c/2$ and zero from $c$ on. The distances are free coordinates on the chart, so this is a function there, including on nonsolutions. The total mass and the separate masses are fixed on this local product by the sectors and the class labels. Write $V_+$ for the vertices of positive mass, and equip
$$
          H_{\mathcal T}=\mathbb R^{V_+},\qquad
          \langle x,y\rangle_m=\sum_{v\in V_+}m_v x_v y_v
$$
with the displayed inner product. If $V_+$ is empty all auxiliary spaces below are zero.

For $J\subset I$, cut just $J$, contracting all edges outside $J$. For each resulting block $U$ of positive mass, replace the entries on $U$ by the common number
$$
                \frac{\sum_{v\in U\cap V_+}m_vx_v}
                     {\sum_{v\in U\cap V_+}m_v}.
$$
This defines the orthogonal projection $\Pi_J$ onto vectors constant on the positive vertices of each block. No division by zero is used. A path through a zero-mass vertex still connects the two sides unless a separating edge has been cut. Define
$$
 P_\theta=\sum_{J\subset I}
      \left(\prod_{e\in J}\theta_e\right)
      \left(\prod_{e\notin J}(1-\theta_e)\right)\Pi_J ,
         \qquad L_\theta=1-P_\theta .                                \tag{40a}
$$
Entries of $P_\theta$ are nonnegative, its row sums are one, and it preserves weighted sums. It is self-adjoint in the mass inner product. It need not be a projection at intermediate parameters.

**Face rule.** If $\theta_e=1$, every contributing partition cuts $e$. Restrictions to either side give the separate $P$ operators because summation over the edge choices on the other side has total weight one. For any set of such edges the result is a direct sum indexed by the actual separated pieces.

**Contraction rule.** If all edges in $K$ have $\theta_e=0$, let $\mathcal T'$ contract $K$ and sum masses. Let $J_K:H_{\mathcal T'}\to H_{\mathcal T}$ repeat each block value on all its positive vertices. This is an isometry. Its adjoint $J_K^*$ takes mass averages. Then
$$
  P_\theta=J_K P_{\theta'} J_K^*,\quad
  L_\theta J_K=J_K L_{\theta'},\quad
  L_\theta|_{\ker J_K^*}=1 .                                         \tag{41}
$$
Indeed every partition with positive coefficient contracts $K$, and its final mass average is independent of whether averaging was first performed inside the contracted blocks. The weights for the remaining edges are identical. For iterated contractions the repetition maps compose by literal repetition and the adjoints by associativity of mass averaging. These rules commute with cutting a disjoint edge even if it is adjacent to one of the contracted edges. They are equivariant under any simultaneous permutation of the occurrences and masses. No ordering of elementary units of energy is needed.

## 3. A full Kuranishi structure

In a chart of the original system append $H_{\mathcal T}\oplus H_{\mathcal T}$ to its tangent coordinates with variables $(x,b)$ and append the same space to its obstruction bundle. Use the old section with the new components
$$
                F_\theta(x,b)=\big(x^{\odot2}+L_\theta x,\ b\big),    \tag{42}
$$
where the square is coordinatewise. Keep the old evaluations, including all branch and image data. The variables are taken in small open cubes about zero. Summing the first equation with weights $m_v$ gives $\sum m_v x_v^2=0$. Thus the old zero footprint with $x=b=0$ is the entire zero footprint. The virtual dimension is unchanged.

For a change from a nearby center $q$ into the chart at $p$, restrict domains as in 04 §2. The cut set at $q$ is a subset of the one at $p$. The dropped edges have distance greater than $2c$ at $q$, and stay above $c$ on the restricted change domain. The remaining new smooth collar functions agree there. Refine the old chart at $q$ to the full list at $p$ inside the old pure product bands. On the new variables and the new obstruction block use $J_K\oplus J_K$, with $K$ the dropped set. Equation (41) and $(J_Kx)^{\odot2}=J_K(x^{\odot2})$ give equality of sections on the entire change domain. For triples refine to the largest list and apply the composition rule for repetitions. Thus the weak cocycle holds on common domains. These changes use the original coordinate changes on the old variables, even at simultaneous transitions at several thresholds.

At a true zero the derivative of the first auxiliary component is $L_\theta$ on the $x$ variables. Derivatives of $\theta$ have coefficient $x=0$. The new quotient derivative under a change is the identity on both copies of $\ker J_K^*$ by (41). Together with the old quotient isomorphism this proves the normal derivative axiom. This check compares the **new charts to one another**. It does not prove a Kuranishi embedding of the old system into the new one.

The orientation of the auxiliary graded determinant is the canonical pairing of the determinant of the added variables and the dual of the identical obstruction determinant. Use the same order in both places. Each added block has even dimension. On a change its complementary pair has normal derivative identity. Permuting product factors acts on both copies, so the orientations agree with the old spin line and cap conventions, with unchanged ordered normals. This is an identification of determinant lines only. No extra cap sign or reversed geometric lift is used.

On a pure band $d_e<c/2$ the section is the direct sum of the factor sections by the face rule. Repeated cutting works in every order and the inherited changes restrict to those products. In particular no new boundary occurs at $c$ or $2c$. The underlying compact space, free normal coordinates, finite hierarchy and output submersions on the charts have not changed.

## 4. A compatible transverse perturbation with nonempty fibers

Use the same small parameter $\epsilon>0$ as for the old CF system, with an upper bound chosen after the finite list. The old equations and noises do not depend on $(x,b)$. For every positive piece of mass $m$ add a pair of noise coordinates $(w_v,w'_v)$ in $(-1/2,1/2)^2$. Use the product of two probability densities of averages of $m$ independent real variables with a fixed smooth probability bump compactly supported in $(-1/4,1/4)$. The densities are smooth by convolution. Take the product over all positive pieces. The prime coordinate makes each block even. It does not appear in the perturbed equation
$$
    F^\epsilon_\theta=
     \big(x^{\odot2}+L_\theta x-\epsilon(\mathbf1+P_\theta w),\ b\big).
                                                                    \tag{49}
$$
It approaches (42) in compact $C^1$. On a contraction use $J_K^*$ on both noise vectors. The resulting law in each coarse block is the average of its total mass of independent samples. Disjoint blocks use disjoint samples. This proves equality of the pushed-forward top density with the coarse density, using the projection orientation and even pairs. Formula (41) gives equality of (49) on the whole embedded chart with the repetition of the coarse equation at the projected noises. This is precisely the projection requirement of [FOOO I, Definition 7.5](https://arxiv.org/pdf/1503.07631v1#page=66). It also commutes with every face product. Repeated projections are the same mass averages as in §2.

At a perturbed zero, $b=0$ and
$$
       \sum m_v x_v^2=\epsilon\sum m_v(1+w_v).
$$
For total mass $M>0$ every coordinate therefore has absolute value at most $\sqrt{3M\epsilon/2}$. Require this to be less than $1/4$ and strictly inside the chosen coordinate cubes. Consider a vector $h$ annihilating the joint derivative of the first equation in the $x,w$ variables in the mass inner product. The noise derivative gives $P_\theta h=0$. Self-adjointness and the $x$ derivative then give $(1+2\operatorname{diag}x)h=0$, hence $h=0$. The $b$ equation is regular. This proves transversality and submersivity to the old perturbed chart, including on each stratum. It makes no claim of regularity at each individual fixed noise.

For each fixed noise the cube $[0,2\sqrt\epsilon]^{V_+}$ contains a solution. On a lower face the corresponding first component is strictly negative, since the row of $P_\theta$ averages nonnegative coordinates. On an upper face it is strictly positive since the row average does not exceed the maximum and $4\epsilon>3\epsilon/2$. Apply the fixed point theorem to the map that subtracts the first component vector and then projects coordinatewise to the cube. A fixed point cannot lie on its faces by these strict signs. In its interior the equation holds.

There is also no off-image branch at a change. With $Q=J_KJ_K^*$ put $x_\perp=(1-Q)x$. Project the equation to $\ker Q$. Since $P_\theta$ has image in $\operatorname{im}Q$ and $(Qx)^{\odot2}$ is in that image,
$$
         x_\perp=-(1-Q)\big(x^{\odot2}-(Qx)^{\odot2}\big).
$$
In the mass norm the right side has norm at most $2\|x\|_\infty\|x_\perp\|_m$ by stochasticity of $Q$. Thus $x=Qx$. The normal derivative at these repeated solutions in the complement has positive determinant, by deformation of the perturbation of identity of norm less than one to zero. The repeated subspace is invariant under the diagonal derivative there. This gives the coarse graph with the projected noises exactly, including its integration orientation.

## 5. The signed integrations

Fix an old perturbed point, including its old noises and every normal distance. The auxiliary joint zero space over it has dimension the noise dimension. Its integration of the noise density is zero. Here is the degree calculation. At a regular value of the projection to noise, the signed multiplicity, up to a common orientation sign, is the degree on the coordinate cube of the square system with $b=0$ at target $\epsilon(\mathbf1+P_\theta w)$. Indeed the vertical Jacobian at a regular noise is invertible, and its determinant compares the graph orientation to the noise orientation. Join the target by a straight segment to $-\epsilon\mathbf1$. Throughout the segment any solution remains strictly inside the cube by the same weighted sum bound. A negative total target is impossible. The degree is therefore zero. The projection is proper over compact subsets of the noise box by the bound. The change of variables formula for a smooth map of equal-dimensional oriented manifolds, or its degree formula on regular values followed by Sard, gives the assertion. At critical points the pulled-back top density is zero. If the auxiliary dimension is zero the integral is one instead.

For clarity we detail the localization used here. Start with the finite reductions, compact closures and intrinsic partitions of the old system as in R4 §§2, 4–5. Refine the reductions around the cut lists of §2. Such a refinement uses the continuous free negative normals and their nested support margins. On a compact intersection about a true point use all cuts there and shrink. Any extra cut in another representative is in the inactive band there, after restricting to representatives in which the stated cut persists and any *omitted* cut stays above $c$. This follows by the $2c$ threshold and the strict gap between $c$ and $2c$. One may choose the refinement as follows. About each center restrict so included cuts stay below $3c$ and excluded cuts stay above $2c$. On a common domain take the union of all included cuts. They are distinct occurrences of the same unsmoothed tree, each in the old product region. A cut in that union absent from one of the lists is inactive there. Apply the contraction computation on this union. The old comparison is independent of the added coordinates. On the auxiliary side the joint solutions on the finer chart are exactly repeated coarse solutions over the linear noise projection, with normalized density after pushforward. Thus on overlaps integrals of old pullbacks with localization functions depending only on the old point agree. Products of such functions and their differentials are also old pullbacks.

Choose the partitions on the old configurations with this refinement and pull them back. They still sum to one. A cube cutoff, if used for compact support, can be one everywhere on the perturbed support by the uniform bound. Compactness at an artificial reduction boundary, and coverage of the full normalized matched products, follow by the old compactness argument since the new coordinates tend uniformly to zero and the added noise supports are compact. In particular a missed intersection in a sequence of shrinking scales would limit to an old true intersection in one of the smaller comparison neighborhoods. One can therefore integrate first on the auxiliary fibers in each finite reduction. Every evaluation and every localization function used in the integral is pulled back from the old chart. Only the full vertical component of the auxiliary noise form contributes to this integration. The degree computation gives zero whenever $M>0$. All $M=0$ computations are literally the old ones.

The new systems have signed Stokes and product integration. On an actual product the perturbed equations and density split. There are no additional faces from the change of lists by the preceding overlap argument. In local Stokes the partition derivatives cancel on the common comparisons, with the original permutation signs by even stabilization. One may also check the ordinary identities directly. At positive total area every composition has a positive-area factor. At zero total area only the original zero-area identities occur. All sectors, evaluations, gaps and support estimates are inherited. In the example the two ordinary problems agree everywhere, so one can make the same choices first on the identified parts and use the identical construction throughout, with the original choices at untouched faces. More generally this rule transports under identifications preserving cuts, masses and the original data. For compatible finite orders use the same extra outer collar on every level as in 03 §1a, choose $4c$ inside its width once, and shrink only the upper scale bound at a higher finite cut.

## 6. Obstruction already at arity zero

Suppose (G), or even $G_0$ of 12, held for these prescribed ordinary factors. Use the winding-one family with diagonal output and **no inputs**. Take the angular one-form and a top form supported in the protected patch, both normalized to integral one. At $t=0$ the tested input-free constant disk contributes a signed unit. At the other end Green's formula excludes any solutions. On an output-side ordinary tree meeting this support there can be no positive area or switch by separation. A tree of $d$ constant disks with just the output and the attachment has $2(d-1)+2<3d$ flags and is impossible. The same exclusion holds on the prescribed finite reductions for sufficiently small scales. An input-side ordinary subtree integrates to its nullary insertion by composition. This insertion vanishes at every positive area by §5, and at zero area by instability. These are all boundary terms, since the spheres are constant and the unperturbed forcing is zero near the boundary. Stokes gives a signed unit equal to zero. Only a finite list is needed, by the bound on the negative vertical area. This proves Theorem 14.1.

The hypotheses of 08 and 09 that would give the relative graph cannot both be taken for granted. In fact neither comparison to the chosen framed ordinary system can satisfy the full input to the respective theorem here, since each would give the impossible relative conclusion. There is also a local obstruction to an embedding zigzag: at a true solution of the unsplit one-output problem of 11 the extra square adds both a kernel and a cokernel dimension, which are invariant under such embeddings by 09 §1.

## 7. Why the distinction survives orientation and products

The one-corner disk of 11 has one positive piece. Its extra equation reduces to $(x^2,b)$ with zero local degree. A stabilization of the actual Fredholm reduction by an acyclic summand cannot do this. Even if the ordinary operator is never observed, the differential of the extra equation already witnesses the change of deformation problem. Consequently this example must not be used to claim vanishing of a genuine Floer count or failure of comparison for honest Fredholm cycles.

For comparison there is a positive family on the very same collar construction. Replace the square by a smooth scalar germ $g$ with $g(0)=0$ and $xg(x)>0$ for all small nonzero $x$. Use a smooth interval cutoff $\gamma$ from zero to one, constant on end bands. Replace the first component by
$$
        (1-\gamma)x+\gamma g(x)+L_\theta x .
$$
The mass inner product with $x$ is strictly positive away from zero, because $L_\theta$ is a convex combination of complementary orthogonal projections. The zero footprint is exactly the old one times the interval. Repetition and product rules are unchanged. On every dropped complement the first normal derivative is the positive scalar $2-\gamma+\gamma g'(0)$, since $g'(0)\ge0$. At the linear end the old system embeds by zero coefficients, with normal derivative $1+L_\theta$ on the first block and identity on the second. This is orientation preserving. Parameter and output are jointly submersive and zero-area problems remain unchanged. Thus the linear end is reached by an embedding and the other end by an ordinary family as in 09. Concatenation with the embedding family of 09 §5 supplies its unperturbed comparison, assuming the same admissible system conventions. This works also for a cubic, for which the extra derivative at an unsplit zero vanishes. The zero-degree construction and this positive family differ even though both preserve every unperturbed disk and the abstract determinant lines.
