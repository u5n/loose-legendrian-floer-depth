# R6 · Ordered switch equations and a leading-word obstruction

This file separates a consequence of the selected graph calculation from a purely algebraic necessary condition. The latter applies to any proposed list of ordered coefficients. It requires no virtual geometry once (E) below holds. No numerical disk coefficient is inferred by the examples.

## 1. A two-sided polynomial certificate

Use the selected fixed system in R5, $H^1(F;\mathbb C)=H^2(F;\mathbb C)=0$, and ordinary homological transfer on diagonal forms, leaving point lines unchanged. Write $I$ for the resulting curved inclusion from the transferred structure $Q_H$ to $Q^0$, with identity on point lines at order zero. The transfer input used here is the ordinary one in the manuscript and D5. Its coefficients are sums of sector-matched trees with ordinary vertices and diagonal chain homotopies, with positive nullary energy. No assertion about a comparison that ignores actions or charges is needed.

Let $x_1,\ldots,x_d$ be the degree-one switches and $y_1,\ldots,y_m$ the degree-two switches. Choose bases of these lines. For an ordered word $v=j_1\cdots j_k$ put $X_v=X_{j_1}\cdots X_{j_k}$, $X_\emptyset=1$ and $U(v)=\sum w(x_{j_i})$. Write
$$
 f_i^{\rm ord}=\sum_v a_{i,v}\,T^{w(y_i)-U(v)}X_v
$$
where the coefficient is the $y_i$ component of the transferred Taylor operation **in that order**. The variables have suspended degree zero and do not commute. Let $\mathcal O_D=\mathcal O/\{v_{\rm Nov}>D\}$ with nonnegative real Novikov exponents. Only exponents at most $D$ are retained. We claim that in the free associative polynomial algebra over $\mathcal O_B$,
$$
 T^B=\sum_{i,u,v}
      b_{i,u,v}\,T^{B-S_{i,u,v}}\,
              X_u f_i^{\rm ord} X_v,\qquad
 S_{i,u,v}=w(y_i)+U(u)+U(v).                                      \tag{E}
$$
The right side is finite. For the positive tube costs $\alpha_j,\beta_i$ of D5 write $q(v)=\sum\alpha_{j_a}$. Only multipliers with
$$
      0\le S_{i,u,v}\le B,\qquad
      q(u)+\beta_i+q(v)+S_{i,u,v}\le 2B                            \tag{F}
$$
are needed. The statement is about a two-sided ideal in a free algebra. It does not follow formally from membership in its commutative quotient.

**Proof.** Denote the functional $H^0 I$ by $W$ on pure degree-one switch words and on words containing one degree-two switch in addition to the others. No other part of $I$ has to map into the reduced space. On the pure degree-one words each Taylor block of $I$ outputs unsuspended degree one, including the empty blocks. On the words with one $y_i$ the block containing it has unsuspended degree two. These are all in R5's reduced space. Use $Q^0 I=I Q_H$, $\varepsilon I=\varepsilon$, and (A) on a pure switch word $t$. Since the prefix has suspended degree zero and degree two on the transferred complex consists only of $y_i$, this gives the coefficient equality
$$
 {\bf1}_{t=\emptyset}=
 \sum_{t=uav}\sum_i W(x_u,y_i,x_v)
                  \,a_{i,a}T^{w(y_i)-U(a)} .                       \tag{G1}
$$
Here $x_u$ denotes the sequence, and $a=\emptyset$ is allowed at every gap of $t$. Each fixed word has finitely many marked decompositions. Equation (G1) precedes any summation over words. In particular it also follows directly at finite orders by using $H_s U_s I$ in place of $H^0 I$ and the first formula of (C), provided one common cut covers the words used below.

For clarity about the charging input, choose a source bump equal to one near the second preimage of a chosen switch and zero off a small ball about it. Its derivative is supported in an embedded annulus separating that preimage from the crossing, disjoint from all other sheets there. Extend the derivative by tubular projection and cutoff. Shrink the finitely many supports to be disjoint, including their copies in $N$. Scale their exterior derivatives to comass at most one. The labels listed above do not include both orders of the same point since the opposite degrees sum to $n\ge6$. Thus the signs of their costs can be chosen independently, extending charges antisymmetrically to opposite labels and by zero to the diagonal. Every signed sum still has comass at most one. By Stokes on the lifted arcs the absolute incoming charge minus outgoing charge is bounded by the ordinary area on an ordinary vertex. The corresponding graph bound is $e+2B$ by the vertical half-energy estimate. Use the unperturbed sector support of each term. The invariants here are labels and total energy, not pointwise equalities of perturbed maps. The same estimates apply to coefficients of base differentials. Charge and primitive jumps cancel along internal edges; diagonal homotopies move points but carry zero jump and charge. In particular transport, its inverse, insertion of $Q^0$ and the correction in (D) satisfy the same additive bounds. Integration over a scale interval does not change an exponent or a sector.

Choose positive charges on $x_j$ and negative on $y_i$ in an ordinary term. It gives
$$
                 q(a)+\beta_i\le w(y_i)-U(a)
$$
for each nonzero $a_{i,a}$. For $W(x_u,y_i,x_v)$ the $y_i$ is a **free input** and is charged positively together with the other letters. There is exactly one graph vertex in each term and all ordinary areas are nonnegative. Exactness and the signed graph area give
$$
           W(x_u,y_i,x_v)=b_{i,u,v}T^{-S_{i,u,v}},\qquad
           q(u)+\beta_i+q(v)\le 2B-S_{i,u,v},
           \quad -S_{i,u,v}\ge -B
$$
whenever the coefficient is nonzero. These statements persist after summing contributions.

Multiply (G1) by $T^B$ and truncate strictly above $B$. A multiplier with $S<0$ cannot survive. The two displayed cost bounds make both the polynomials $f_i^{\rm ord}$ through $B$ and the list (F) finite, since the smallest cost of any available input letter is positive. With no letters only the empty word is used. Thus the identities for individual words assemble to (E) without substitution at valuation zero. Equivalently at a finite cut, all surviving decompositions have bounded total length and ordinary energy, by the two inequalities, and the complexity bound of R5 controls all inner trees. This proves the finite argument with a single $s$ as well. The latter proof of (E) does not require the scale transgression in (D). $\square$

## 2. An algebraic test for one output

Suppose now that there is just one $y$, write $f=f_1^{\rm ord}$ and assume (E). The following statements use only the polynomial and two-sided membership, even without the restrictions (F).

First pass to commuting letters. If the image $\bar f$ is zero the equation is impossible. Otherwise $\bar g\bar f=T^B$ for an ordinary polynomial $\bar g$. Let the initial exponent of a nonzero polynomial mean the minimum exponent of any of its monomials. The two initial exponents sum to at most $B$, since otherwise their product vanishes. At that sum the initial parts multiply in a polynomial ring over $\mathbb C$, which has no zero divisors. Hence the sum is $B$ and the two initial polynomials are constants. In particular $\bar f$ has a nonzero constant coefficient at exponent $A=w(y)\le B$. The charge bound gives $A>0$. Every nonconstant anagram sum of $f$ at exponent $\le A$ vanishes.

Let $a$ be the initial exponent of the **ordered** polynomial $f$ and $P$ its polynomial over $\mathbb C$ at exponent $a$. Thus $a\le A$. Call a nonempty word bordered if some nonempty proper prefix is also a suffix. A word order below is a well-order, with the empty word least, preserved under multiplication by a common word on either side.

**Leading-word test.** If $P$ has a nonconstant monomial, its largest word under **every** such order is bordered.

**Proof.** Put $D=B-a$. Multiplication by $T^a$ identifies the module of coefficients through $D$ with those of exponents at least $a$ through $B$. Divide the equality by $T^a$ by this identification, reducing the other factors through $D$. Then
$$
     T^D\in (F)_{\rm two\ sided}\ \text{ in }\ \mathcal O_D\langle X\rangle,
       \qquad F=T^{-a} f=P+\text{terms of strictly positive exponent}.
$$
Suppose the largest word $w$ of $P$ is unbordered. Normalize its coefficient at exponent zero to one, and write the relation as $w\mapsto w-F$. For a monomial $T^r u w v$ expand the chosen occurrence using this rule, discarding energies above $D$. At unchanged exponent every resulting word is strictly smaller. Let $\delta$ be the least strictly positive exponent in the finite remainder, or any positive number if none occur. For increased exponents the nonnegative integer $\lfloor(D-r)/\delta\rfloor$ decreases. Lexicographic induction on this integer and then the word order therefore defines a finite linear normal form for every monomial. Equivalently the substitution tree is finitely branching with no infinite path.

The normal form is independent of the chosen occurrence. For a fixed word two different occurrences of $w$ cannot overlap because an overlap would give a border. Replacing two disjoint occurrences in either order yields exactly the same expanded sum, including truncation since exponents never decrease. Each term after the first step is lower for the induction, so the second occurrence can be used there without altering its normal form. This proves independence by induction and linear extension. In particular all multiples $T^r u F v$ have normal form zero by choosing the displayed occurrence first. The empty word at exponent $D$ is irreducible and nonzero. This contradicts the divided equality. No division by an invertible positive power in the truncated ring was used. $\square$

**Short-word consequence.** If $P$ is nonconstant, its maximal word length is at least four. Indeed choose first maximal length, then a maximal multiplicity vector by a fixed lexicographic comparison, then break ties lexicographically in letters. This is a two-sided word order for every ordering of the final alphabet. In the selected multiplicity vector there must be at least two distinct words since the anagram sum is zero. Length one and the all-equal case are impossible. At length two distinct letters are unbordered. At length three distinct letters are unbordered as well. With a repeated letter $x$ and one other letter $z$, the only possible bordered word is $xzx$. If $xxz$ occurs choose $x$ larger in the final comparison. Otherwise $zxx$ occurs and choose $z$ larger. In each case an unbordered word becomes largest, a contradiction.

In particular when there are degree-one switches and
$$
                       4\min_j\alpha_j+\beta_1>A ,
$$
every coefficient of a **nonempty ordered word** with $U(v)\ge0$ vanishes. Otherwise the ordered initial part would have a nonconstant word, and every such word in it has cost $q(v)+\beta_1\le a\le A$, forcing length at most three. With no degree-one switches the vanishing is automatic. Without this numerical condition the short-word conclusion concerns the highest input-weight part, not all shorter subleading words.

## 3. Strict separation from the commutative test

Over $\mathcal O_B$ with $B\ge2$ consider the purely algebraic candidate
$$
                     f=T^2-T(XY-YX).
$$
It has $A=2$ and is homogeneous for $w(X)=w(Y)=1/2$. The displayed charge inequalities for $f$ allow $\alpha_X=\alpha_Y=\beta=1/4$. Its commutative image is $T^2$, which passes the commutative inclusion. Its ordered initial part fails the leading-word test. Independently act on $\mathcal O_B[z]$ by $X=T\,d/dz$ and $Y$ equal to multiplication by $z$. Then $XY-YX=T\,1$ on every $z^k$ by the product rule, so $f$ acts by zero. The central scalar $T^B$ acts nontrivially on $1$, and cannot belong to the two-sided ideal. This uses the whole polynomial module, with no finite-matrix claim. The example is a candidate coefficient pattern ruled out by the new test. No geometric realization is asserted.

For the limit of the leading-word proof take the single relation $X^2-Y$. Reducing $X^3$ at the two ends gives $YX$ and $XY$, two different irreducible words for this one rule. The border assumption cannot simply be dropped from the disjoint-occurrence argument.
