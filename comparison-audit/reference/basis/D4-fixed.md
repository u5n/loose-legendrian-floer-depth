# One fixed algebra on the original forms

## 1. The statement

Let $C_F$ be the original suspended complex of smooth complex-valued forms on the collared source, smooth up to its boundary, plus its graded point lines. Use $C_N$ for the auxiliary closed immersion. All operations are completed in the nonnegative real Novikov filtration. Energy-zero unary part means the fixed differential $d$ and energy-zero nullary part is absent. Use the finite geometric families of D3, their scale equation (7) of D2, the two-copy identification and the ordinary separation of inner supports. This note is also an algebraic result for **any** such families.

There are single filtered curved structures $Q_F^0,Q_N^0$ on these precise complexes. At each finite cut, for every sufficiently small scale $s>0$, there are filtered coalgebra isomorphisms $U_F(s),U_N(s)$ to the raw calculation families at that cut, with the following properties.

1. These maps are compatible literally on overlaps of orders and scale intervals. They have identity energy-zero unary coefficient. For positive inputs they preserve the first nonzero curvature coefficient through the compared order.
2. Restriction and the fold are strict for the two fixed structures. The isomorphisms to the finite calculations commute with these two arrows. No retraction identity for the two arrows is required.
3. The fixed structures have one geometric resolution by germs of actual integrations, with the same depth. At no point do we declare a composite of several correspondences to be supported on one unperturbed stable disk.
4. There are filtered isomorphisms between the fixed structures built from two choices of the indicated local packet constructions. All comparisons here are sums of sector-matched trees of ordinary components and their parameter components. This last restriction is important at valuation zero.

We give a direct construction avoiding the need to evaluate a germ at a fixed positive number or to take the limit of any pushforward as $s$ tends to zero.

## 2. A triangular differential equation

Take a common gap $g$ no larger than every positive ordinary vertex energy. A Taylor coefficient at arity $k$ and exponent $E$ has complexity
$$
       m(k,E)=k-1+2\lfloor E/g\rfloor .
$$
Apart from $d$ and the identity each nonzero coefficient used as a vertex has strictly positive complexity. Indeed $k=0$ costs at least $g$, and the scale correction has no energy-zero unary term. A rooted tree has complexity at least the sum of its vertex complexities, by the floor inequality and $\sum_v(k_v-1)=k-1$. Thus at fixed arity and energy bound all expansions without trivial unary vertices are finite, including on the empty word. The places occupied by $d$ in a conjugation are separately bounded by one. For precision, work with Taylor components of deconcatenation coalgebra maps: each ordered partition permits empty blocks with strictly positive energy and each output factor is the Taylor map on its block. At bounded energy on a fixed input word only finitely many empty blocks occur. This definition includes the empty output on the empty word, with coefficient one. All coefficient energy sets involved are locally finite at fixed arity. Indeed the complexity bounds the vertex arities and number, the factor energies are nonnegative, and the geometric list at each such cut is finite.

Write $Q(s)$ for either ordinary system and $C(s)$ for its scale coefficient. On common intervals
$$
  Q(s)^2=0,\qquad  Q'(s)=Q(s)C(s)-C(s)Q(s).
$$
Here $C$ is a degree-zero coderivation, not a cochain space. Choose decreasing positive $\delta_m$ so the equations and the geometric comparisons at all orders $\le m$ are defined on $0<s<\delta_m$. The same intervals are used on $F$ and $N$. Choose $\sigma_m\in(0,\delta_m)$ for $m\ge1$.

Define the identity-unary coalgebra map $U(s)$ by
$$
    U'=-CU,\qquad
    (\pi_1 U)_{k,E}(\sigma_m)=0\quad\text{for }m(k,E)=m>0,            \tag{8}
$$
where $\pi_1$ denotes projection to output length one. In the second condition the component has input arity $k$. The identity at order zero is fixed separately. The initial scales **differ by complexity**. To construct the components at level $m$ take
$$
  (\pi_1 U)_{k,E}(s)=-\int_{\sigma_m}^{s}
                             (\pi_1 C(r)U(r))_{k,E}\,dr .
$$
The integrand involves only already constructed levels of the projected $U$ because every vertex of $C$ costs at least one. It is defined throughout the integration interval, since lower orders have larger domains of definition. On every compact subinterval the finite integrations are smooth in all parameters by proper support and submersivity, so the integral gives smooth multilinear operations on the original forms. No integrability at $s=0$ is required. Complete the projection to a coalgebra map by the ordered partition formula. Both $U'$ and $-CU$ are coderivations over $U$ with identical projection to length one and zero scalar projection. Cutting an output word immediately after each possible factor shows they are equal in all lengths. This proves (8), with uniqueness. The identity-unary map is invertible by the same positive-complexity recursion. Its inverse has the same normalization at level zero. The recursive equations are taken in the quotient by higher complexities on *Taylor components*, not by discarding arbitrary output lengths in a tensor coalgebra.

Now define
$$
                        Q^0=U(s)^{-1}Q(s)U(s).
$$
The derivative is $U^{-1}(CQ+Q'-QC)U=0$ at every component on its interval. Thus this is a single coefficient on the original complex independent of $s$. It is a square-zero coderivation with the specified unary and nullary normalization. All levels restrict to the previous ones exactly. This proves actual compatibility, not just the existence of possibly unrelated conjugations at successive cuts. Choosing another sequence of $\sigma_m$ changes the fixed structure by $U_2(s)^{-1}U_1(s)$, independent of $s$ by differentiation.

For any input of order $v(b)>0$ and test bound $D$, put $v_*=\min(v(b),g)$, with $v(0)=\infty$. Select a cut containing all $E\le D$, $k\le\lfloor D/v_*\rfloor$ and the necessary marked-slot components (allow one additional slot). The condition on complexities takes care of all internal subdivisions. Then $U_* b$ has order at least $v_*$. The length-one curvature identity is
$$
   \Delta_{Q(s)}(U_*b)=
       \sum_{a,b'\ge0} U_{a+1+b'}(b^a,\Delta_{Q^0}(b),b^{b'}).
                                                                    \tag{9}
$$
The notation denotes tensor powers. Apart from the identity-unary term, each summand has either one extra positive input or positive operation energy. Hence if the leading curvature has order at most $D$ it is **identical**, including its coefficient vector, on both sides after this change of input. If the curvature vanishes through $D$ the same reasoning preserves that assertion. This conclusion holds in both directions. It does not identify individual coefficients above the leading order.

## 3. Naturality of the fold and restriction

Write $J$ for either strict arrow, applying it tensorwise including the empty word. The ordinary unperturbed geometry and the choice on corresponding components give
$$
           JQ_1(s)=Q_2(s)J,\qquad JC_1(s)=C_2(s)J .
$$
The second identity comes from the same product calculation on the scale interval: the collar map is independent of the scale, the nontrivial evaluation supports lie in the chosen copy subregions, and the diagonal constant operations commute with pullback. Point lines are identified with the orientation in D1. Restriction keeps the first copy, and the fold copies the point lines to both. Diagonal one-forms pulled to the test region vanish because the folding map is constant there. The scale derivative of a fixed pulled-back form does not introduce any new term. No product of an exterior and an interior positive disk is being identified.

The difference $JU_1-U_2J$ has vanishing order zero. Its projection at order $m$ has derivative zero by the lower-order result and $JC_1=C_2J$. Its value at $\sigma_m$ is zero by the common normalization. Induction proves $JU_1=U_2J$. Hence $JQ_1^0=Q_2^0J$. Both strict arrows give the equality of depths. The proof never uses that their composite is the identity on collar forms.

Every positive-complexity component of $U-\mathrm{id}$ in Taylor degree one, of the inverse minus the identity and of the parameter transport in §5 that has a nonzero contribution is supported in the inner region on $F$ in the following precise sense. It depends only on the restrictions of its diagonal inputs to one fixed inner open neighborhood, and its diagonal output has support in a strictly smaller closed neighborhood in the interior. The same is true of $Q_F^0$ after subtracting the local de Rham differential and wedge. To see this choose the evaluation neighborhoods of all nontrivial operations in D3 in that smaller set, which has a positive collar margin. The scale terms come from those same operations. Every nonidentity term in (8) has such a vertex at its root, and every argument either reaches that vertex directly or passes through a lower such vertex. In conjugating $Q$ the only other possibilities are $d$ and wedge. Differentiation preserves support, and wedging with an inner-supported output only uses the germ of the other input there. A point output cannot be sent to a diagonal by either of these two local operations. The same proof applies to all inverse expansions. This is a statement about **localized inputs and outputs**. It says less than support on one unperturbed compactification and is exactly what is used in the collar calculation.

## 4. A geometric realization by scale germs

Let $\mathscr C$ denote the complex of germs as $s\downarrow0$ of smooth forms on $(0,\delta)\times F^+$ and forms on $(0,\delta)$ valued in each graded point line. A germ may be unbounded at zero. The equivalence relation is equality on some smaller interval. First form the ordinary complex of such germs, then take the Novikov completion, allowing the domain of a coefficient to depend on that coefficient. For the unreduced auxiliary system use $N$ instead of $F^+$.

Each coefficient of the geometric disk operator on this resolution is an actual smooth family integration on a sufficiently small interval:
$$
                    \mathscr Q=d_s+Q(s)+ds\,C(s).
$$
At each finite arity and energy one uses the finite compact reductions of D3 over compact subintervals. The equations hold as germs since each coefficient involves finitely many operations. The coefficient support property is literal on this resolution: for any open neighborhood of the relevant compactified images, the associated evaluation support is contained in it on some tail. The proofs use the projections of the stable objects and the chosen packets before summation. No asserted convergence of currents or forms at zero is needed. The germ complex is a resolution of the ordinary complex at energy zero. Indeed a closed representative on $(0,\delta)$ is cohomologous there to a constant representative by integrating its $ds$ coefficient from any interior point. If a constant representative is exact as a germ, restriction to an interior slice of an interval carrying a primitive makes it exact on the original source. This proves the cohomology claim, without defining any fixed-scale evaluation on all germs.

Extending the coalgebra automorphism $U(s)$ over differential forms on the interval gives
$$
                    \mathscr Q U=U(d_s+Q^0)
$$
by (8), with the Koszul convention of D2. All maps on smooth families are defined using their pointwise values at $s$ as inputs to the Taylor maps at that $s$. In particular, the integrations defining those Taylor maps use frozen input coefficients, not a nonlocal evaluation of an input germ. Smooth dependence and differentiation of all parameters follow on compact subintervals by induction from (8). This identity can also be checked on tensors with no $ds$ and then extended by graded linearity and the scalar Leibniz rule. The constant inclusion followed by $U$ gives a filtered morphism into the raw geometric resolution with quasi-isomorphic energy-zero unary part. Its leading valuation property is (9) coefficientwise as a germ.

The depth on the geometric resolution equals that of $Q^0$. One inequality follows by the constant inclusion followed by $U$. For the converse let a positive germ input have curvature zero through order $D$. After applying the inverse, use the constant-family structure $d_s+Q^0$. Choose representatives for just the finitely many input coefficients through $D$. The finitely many curvature coefficients to that order are zero on some common interval. Restriction to one slice there kills $ds$ and gives a positive input on the original complex with curvature zero through $D$. This argument works for every finite $D$ below a claimed larger order. The same proof covers unbounded depth. It does not assert that evaluation at any fixed $s>0$ is defined on the entire germ space.

## 5. Comparing independently chosen packet systems

Two systems of the indicated type on the *same Euclidean immersion* can be compared without assuming that one embeds into the other. At a finite cut take the product of each unperturbed ordinary space with a second parameter $r\in[0,1]$. Prescribe the two packet presentations at the two ends, by product in short disjoint bands. Use the lower product over the same $r$ on a disk face. We verify the modification of D3 for this situation.

Induct first on the ordinary complexity. Choose the width $3w$ smaller than all previously used positive lower widths, including their endpoint widths and the two endpoint systems' disk widths. At an intersection where a parameter-end cut and a disk cut are both available, cutting the parameter first gives the end system split on that disk face. Cutting the disk first gives the two lower interval problems at the **same** $r$, both already constant in their respective endpoint bands. These two lists are identical by the endpoint prescription on the lower levels. Thus on every multiple intersection either grouping gives the same tuple of labels, sources, cutoff functions and evaluations. On the remaining region take new packets on the product, with parameters fixed in the surjectivity test. Use D3's overlapping closed activation sets and the scalar taper of 03. There is a free interval coordinate in each local equation, fixed in the test of submersivity onto the joint base and output. The two ends need never be written on the same prescribed chart. Near each endpoint the integral equals the given one by independence of the subordinate partitions. In the interior the mixed new equations use the separately recovered slices of D3. All cutoffs, including those on the two lower factors, are taken at a common sufficiently small scale. This argument uses no product of two independent interval parameters. It also works relative to the two translated copies by transporting all choices together.

At fixed small $s$, the ordinary equation over $r$ supplies a filtered isomorphism by the finite time-ordered solution of (8) along $r$ with initial value the identity at $r=0$. To make the comparison independent of arbitrary changes in small scales, retain **both** $r$ and $s$ in the base. On forms over their product use the very same relative fiber calculation as D2 §4, appending the two base tangent lines in a fixed order. The operations have the form
$$
 d_{r,s}+Q(r,s)+ds\,C(r,s)+dr\,H(r,s)+ds\wedge dr\,K(r,s),
$$
with $K$ of degree $-1$. There is no claim that the resulting connection is flat in the ordinary sense. The $K$ term can give a nonzero homotopy curvature. To avoid incorrectly commuting two parallel transports, perform the construction of §2 in the $s$ direction on the **whole** complex of $r$-forms. The role of $Q(s)$ is played by $d_r+Q(r,s)+dr\,H(r,s)$, and that of $C(s)$ by $C(r,s)+dr\,K(r,s)$. Its order-zero scale correction is zero. The square-zero identity gives exactly the one-parameter equation with these coefficients. The construction commutes with evaluation at either $r$ endpoint since those evaluations are strict and independent of $s$. The resulting fixed structure on $r$-forms is $d_r+Q^0(r)+dr\,H^0(r)$: the automorphism has degree zero over the $r$ forms, and conjugating $d_r$ adds only its derivative on that automorphism. The endpoints are the two fixed structures with the same choices of $\sigma_m$. A common smaller sequence of basepoints is always possible, followed by the basepoint changes of §2.

Finally transport this fixed structure along $r$. All nontrivial $H^0$ components have positive complexity, so each coefficient at each order is a finite sum of iterated integrals and determines an actual isomorphism on the completed original complex. Restriction and the fold commute with this construction by the same induction as §3. The map and its inverse have identity unary coefficient at zero energy. They preserve the leading curvature as in (9). Every term is built from ordinary sector-labelled factors, their parameter coefficients, $d$ or identity. A parameter derivative can differentiate a coefficient but cannot change its labels or create an operation of a new area. These facts supply the comparison used in D5. They do not assert a recognition theorem for unrelated virtual correspondences.
