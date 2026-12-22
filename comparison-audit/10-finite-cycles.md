# Finite bar cycles detect failure of a bounded contraction

## 1. What is being compared

The statement here is about **one fixed** ordinary exact model. It converts cofinal finite-order comparisons into the depth bound and the ordered identities directly, without first constructing a compatible family of all-order comparison maps. Unlike 05 it does not give an isomorphism of transferred algebras.

Use the reduced suspended complex $V$ of R5 over $\mathbb C$, or any graded vector space decomposed into finitely many sectors with fixed real weights $w$. A sector can be infinite dimensional. On a sector word $t$ let $W(t)$ be the sum of its weights. The empty word has degree and weight zero. Take the algebraic tensor direct sum $\mathcal T=\bigoplus_{k\ge0}V^{\otimes k}$ over $\mathbb C$ and the ordinary locally finite Novikov completion of finite tensors as in R5. Let $Q$ be a degree-one curved bar differential with the following rules.

* A component from a sector word $t$ to a sector word $z$ carries the single exponent $E=W(z)-W(t)\ge0$. The degree-one Taylor operation may include the differential. Coefficients after collecting fixed sectors are ordinary complex linear maps. An empty Taylor input costs positive energy.
* For a specified collection $\mathcal L$ of signed charges additive on words, require $\lvert\ell(z)-\ell(t)\rvert\le E$ for each nonzero component. One can take no charges for the plain depth test. For the switch test take all simultaneous signed choices used in 06.

There is a well-defined degree-one operator $\bar Q$ on $\mathcal T$ given by using just the complex coefficients. On a finite input word there are finitely many positions and block lengths including empty blocks, and finitely many output sectors. Thus this definition is legitimate even when forgetting exponents of a general Novikov series would make no sense. Its square is zero. Indeed the total exponent for any two successive components from $t$ to $z$ is $W(z)-W(t)$, so the same sum of complex coefficients occurs in $Q^2$. Let $\varepsilon$ denote the empty projection. No term of $\bar Q$ has empty output, so $\varepsilon\bar Q=0$.

Fix $B>0$. Call a sector word retained if
$$
        W(t)<B,\qquad W(t)+\ell(t)\le 2B\quad(\ell\in\mathcal L).
                                                                        \tag{35}
$$
This is the strict version of the forcing bound. For the weak version replace $<$ by $\le$ on the first inequality. In either case every violation persists along $\bar Q$, since $E\ge0$ and $E+\ell(z)-\ell(t)\ge0$. Hence deleting the nonretained summands gives a **quotient complex** $(\mathcal T_B,q)$ with empty projection. It need not be a coalgebra. No coproduct on this quotient is used. The algebraic direct sum condition remains in force.

## 2. The criterion

**Theorem 5.** The following conditions are equivalent.

1. No degree-zero cycle of $\mathcal T_B$ has empty coefficient one.
2. There is a degree $-1$ linear functional $h_0$ on $\mathcal T_B$ with $h_0 q=\varepsilon$.
3. On the full completed bar complex there is a degree $-1$ Novikov-linear functional $H$ satisfying $HQ=\varepsilon$, vanishing on discarded words and taking, on each complex sector tensor $t$, values $T^{-W(t)}h(t)$ with $h(t)\in\mathbb C$. Its filtration loss is at most $B$.
4. For every finite set of degree-zero algebraic tensors in the quotient there is a linear functional on the span of their images under $q$ taking each image to the empty coefficient of its preimage in that set. These functionals need not agree as the finite set changes.

**Proof.** Under 1 every cycle in degree zero has empty coefficient zero, by rescaling over $\mathbb C$. Define a functional on $q\mathcal T_B^0$ by $qz\mapsto\varepsilon z$. It is well defined by the assertion on cycles. Extend it linearly to the entire degree-one space by extending a vector space basis, and put it zero in other degrees. This gives 2. Condition 2 implies 4. A single putative cycle with empty coefficient one contradicts 4, giving 1. Equivalently one can use finite sets of homogeneous basis words since a counterexample is a finite linear combination.

For 2 to 3, pull $h_0$ back by the quotient and call the result $h$. Use the stated power $T^{-W(t)}$ on each word. For a component $t\to z$ one has
$$
                    T^{W(z)-W(t)}T^{-W(z)}=T^{-W(t)}.
$$
Consequently $HQ(t)=T^{-W(t)}\varepsilon(t)=\varepsilon(t)$. The lower bound on the powers of $H$ follows from (35). At any output cut only terms of the input through that cut plus $B$ can enter. Those terms involve finitely many finite tensors, so the functional extends to the Novikov completion. The same coefficient computation recovers 2 from 3. This proof uses algebraic duals of the complex vector spaces. It makes no assertion about continuity for a topology on spaces of smooth forms.

In fact the initial functional used to obtain 2 need not have single-exponent values. If $H'$ has filtration loss at most $B$ and the full identity, define
$$
               h(t)=[T^{-W(t)}]H'(t).
$$
For the strict version assume all its terms have valuation strictly greater than $-B$. Then $h$ vanishes above the weight cutoff. To use the charge cutoffs also require vanishing of this coefficient on charge violations. Taking the indicated coefficient in $H'Q$ gives the same scalar equation. The action rule is required of $Q$, but this projection need not be assumed of an initial comparison for the uncharged test.

**Consequence.** On the original completed tensor coalgebra put $K=(H\otimes1)\nabla$ with $\nabla$ deconcatenation. Then $QK+KQ=1$. Indeed, in $(H\otimes1)\nabla Q$ the contribution from $Q$ on the first factor is $(\varepsilon\otimes1)\nabla$. In the second contribution the prefix on which $H$ is nonzero has odd suspended degree, so this term is $-QK$. This also holds at the empty input with curvature insertions. Thus $T^B K$ is a homotopy for multiplication by $T^B$ on the nonnegative lattice.

For every positive-valuation degree-one input $b$ in the unshifted complex the tensor exponential converges. Evaluating $HQ$ on it gives
$$
                 1=\sum_{i,j\ge0}H(b^{\otimes i},\Delta_Q(b),
                                                    b^{\otimes j}).
$$
The weak version yields $v(\Delta_Q(b))\le B$. In the strict version equality is impossible for each individual input. All terms would have strictly positive valuation if the defect had valuation at least $B$, and the sum is locally finite by the lattice bound and positivity of $b$. The supremum of the individual orders is still only shown to be at most $B$.

## 3. How one finite comparison excludes any proposed cycle

Here are two sufficient inputs for condition 4. Both apply to a **fixed** source $Q$ on the exact inner sectors. The data in either test can be chosen anew for each finite set. No comparison to a frozen large-scale member is implicit.

**A. Exact and charge preserving finite comparisons.** Suppose there are ordinary filtered curved coalgebra morphisms to the selected graph calculation at cofinally high finite cuts, preserving weight differences and the specified signed estimates, with the common gap and arity controls of 03. Require the maps to send the reduced space to the target reduced space when using the full criterion. They preserve the empty projection. On the target use the finite word identity $H_s Q_s=\varepsilon$ and the strict or weak support bounds from R5 and 06.

Take a finite collection of algebraic words and use a single sufficiently high cut. For any fixed input word $t$, a retained final output $z$ of the comparison must satisfy
$$
                     0\le E=W(z)-W(t)\le B-W(t).
$$
Thus at most $\lfloor(B-W(t))/g\rfloor$ positive-energy empty blocks occur when $t$ is retained. A discarded word cannot return to the retained space because the same monotonicity as in (35) holds. Ordered partitions use at most $|t|$ nonempty blocks. The differential and the comparison can therefore be applied in either order through this coefficient using only finitely many terms. This reasoning is needed for the coalgebra map, whose expansion without a cutoff may have infinite output length.

More explicitly, to evaluate $H_s Q_s J$ or $H_s J Q$ at exponent $-W(t)$, the graph component has area at least $-B$. The ordinary components together cost at most $B-W(t)$. For inputs of length $k$ a cut of
$$
                    k+2+2\left\lfloor(B-W(t))/g\right\rfloor
$$
suffices in the complexity convention of 04–06. This follows by adding input-minus-output lengths along the expansion, counting the single final graph vertex with its shifted energy. A nullary creates a new slot but costs at least $g$. Nontrivial zero-energy Taylor components decrease length. The differential and identity unary have zero complexity and the morphism equation uses only one differential. Take the maximum for the finite words in question. All earlier ordinary maps and the graph family are taken together at this cut.

Taking the coefficient of $T^{-W(t)}$ in
$$
           H_s J Q=H_s Q_s J=\varepsilon
$$
now gives condition 4. In detail the desired linear functional on the image words $z$ is $[T^{-W(z)}]\,(H_s J)(z)$. Discarded word contributions are zero by the weight and charge estimates, which telescope over ordinary components and the single graph. The quotient is essential since the unfiltered comparison need not exist on all algebraic tensors. Theorem 5 proves the assertion for the fixed model, including when none of the finite comparison maps are compatible in their higher coefficients.

**B. Filtered comparisons without action control.** For the uncharged criterion alone it suffices to have finite-order identities into a reduced calculation with loss $B$ through the exponents being extracted, with nonnegative comparison coefficients and enough arity for each finite set. For this variant the source still has exact action. For each input the ordinary exponents are bounded above by $B-W(t)$ as before, by the lower graph bound, irrespective of the action of $J$. In the factor $JQ$, the source term $t\to z$ already has exponent $W(z)-W(t)$, so extraction uses exactly the coefficient $-W(z)$ of $H_sJ(z)$. Terms with $W(z)>B$ give zero by the loss bound, as do equality terms in the strict case. The resulting linear functional on the finite image span gives 4 with $\mathcal L$ empty. This does not prove an ordered vanishing test with tube costs from an arbitrary morphism satisfying (M). In particular (M) need not send the reduced space to the reduced space on arbitrary words.

## 4. The restricted ordered test and the completion of 07

Use the transferred model of 06 with $H^2=0$, and only the degree-zero suspended words in the degree-one alphabet for the inputs to be tested. One can include the diagonal degree-one basis as in 06 §7. Allow the single-$y_i$ contexts as outputs. The differential of any such pure word is the marked-slot sum of (12), with every prefix sign positive. For this test alone it suffices that the finite identity holds on those pure words, with the comparison taking their blocks and the one-marked blocks into the reduced space. The entire reduced map on arbitrary degrees is unnecessary.

Apply the linear extension argument of §2 to the subspace of degree zero generated by the retained pure words. It yields one set of **complex** context scalars satisfying all equations (12) simultaneously and vanishing outside (35) on contexts. This statement is equivalent to absence of a finite combination of retained pure words with empty coefficient one whose differential has only discarded contexts. No claim about extending a functional from the pure words to all degree-zero cycles follows in this restricted version.

At any fixed word-length cap $n$, form rows by pure words of length at most $n$ and columns by retained marked contexts $(i,u,v)$ with $|u|+|v|\le n$. Use coefficient $a_{i,a}$ at $t=uav$, including $a$ empty. These are all terms for the specified rows. In particular there is **no lower bound $S\ge0$** in this test. Deleted input rows cannot contribute to a retained column by monotonicity. Solvability for every $n$ with the fixed coefficients is exactly the all-word criterion just proved. A failed finite test gives an actual finite cycle in the quotient with empty coefficient one. Success at one cap alone has no implication at all larger caps.

For any one charge $\ell$ and any $\delta>0$, write
$$
 \widehat U(t)=W(t)+\ell(t)-\delta |t|,\qquad
 \widehat A_i=w(y_i)+\ell(y_i),\qquad
 \widehat S=\widehat A_i+\widehat U(u)+\widehat U(v).
$$
The all-word functional gives the identity
$$
 T^{2B}=\sum_{i,u,v} b_{i,u,v}\,T^{2B-\widehat S}
             X_u \bigg(\sum_a a_{i,a}T^{\widehat A_i-\widehat U(a)}X_a\bigg) X_v
                                                                        \tag{36}
$$
in the actual locally finite algebra of 07 §6. The proof is coefficientwise. The two exponents on the right are bounded below by $\delta(|u|+|v|)$ and $\delta|a|$ respectively. Through any finite bound there are finitely many words and positions. The exponent on row $t$ is $2B-\widehat U(t)$, independent of the marked position. Its coefficient is (12) after stripping the common original exponent. A negative relabeled exponent cannot occur. This proves (36) without truncating the right side. In particular the scalar belongs to the **closed** two-sided ideal, even when the set of witnesses is infinite.

For a single output, Theorem 1 and the elimination in 07 §6 force the initial layer of the relabeled relation to be scalar. Thus every nonempty word with nonzero coefficient must have $\widehat U(t)<0$. Choosing arbitrarily small positive $\delta$ for a fixed word gives $W(t)+\ell(t)\le0$. The order of quantifiers is important. There is no assumption that substituting $\delta=0$ in (36) is locally finite. This recovers 06 §5 by a second route which combines all word lengths.

## 5. A counterexample to transfer under an action-preserving filtered isomorphism

This is a curved algebra example, with no claim of disk realization. It distinguishes the input for a depth bound from that for ordered coefficients even when **both** models have the same actions, the same sector charges, and the same positive-input depth.

On the reduced suspended space with basis $x,y$ in degrees zero and one let
$$
 \begin{array}{lll}
 Q^c_0=T^A y, & Q^c_j=0 & (j>0),\\
 Q^b_0=T^A y, & Q^b_1(x)=-T^{A+d}y,\quad Q^b_1(y)=0, &
                         Q^b_j=0\quad (j\ge2).
 \end{array}                                                         \tag{37}
$$
Take $A>0$, $d\ge0$, $w(x)=-d$, $w(y)=A$. Choose costs $\alpha,\beta>0$ with $\beta\le A$ and $\alpha+\beta\le A+d$. Both differentials obey the exact action and all simultaneous choices of signs on the charges of sizes $\alpha,\beta$. Their squares vanish by $Q_1(Q_0)=Q_1^2=0$ and the coderivation identity. On a positive input $b x$ the two curvatures are $T^A y$ and $T^A(1-bT^d)y$, so both depths equal $A$.

There is a filtered curved coalgebra isomorphism $J:Q^c\to Q^b$ preserving exact action, with $J_1=1$, $J_2(x,y)=-T^d y$ and all other Taylor entries zero. Indeed the one-output part of $Q^bJ=JQ^c$ on the empty word is $T^A y$ on both sides. On $x$ the only contribution on the right is insertion of $Q^c_0$ at the last gap followed by $J_2$, which gives $-T^{A+d}y$. On $y$ both sides are zero. On words of length two the left side can only apply $Q^b_1$ to the $y$ output of $J_2$, giving zero, and the right would require $J_3$. Higher lengths give zero for the same arity reason. The defect therefore vanishes as a marked coalgebra map. The inverse has identity unary term and
$$
                       (J^{-1})_{r+1}(x^{\otimes r},y)=T^{rd}y
                       \qquad(r\ge1)
$$
with all other nontrivial entries zero. To pair the nonidentity one-output terms in the two composites, split off the first $x$ in $J J^{-1}$ and absorb the last pair $x,y$ in $J^{-1}J$. Each pair has opposite coefficients. On inputs outside this pattern no nonidentity one-output term survives. Empty components vanish. This remains a filtered identity at $d=0$ because in each fixed arity only finitely many blocks occur. The compared energy of each displayed term is precisely the difference of weights.

For $B>A$ the constant model has a charged functional supported on $y$ with value $T^{-A}$. In the second model the functional supported on $x^{\otimes r},y$ in that order with value $T^{-A+rd}$, $r\ge0$, gives the uncharged identity. It is the pullback along $J^{-1}$. It satisfies the charged bound if $\alpha\le d$, since the maximum adjusted weight at that word is $A+\beta+r(\alpha-d)$. In this case both isomorphisms respect the charge bounds as well.

Suppose $\alpha>d$. Then the second model admits **no** charged functional for any finite $B>A$. Let
$$
       n=\left\lfloor\frac{2B-A-\beta}{\alpha-d}\right\rfloor+1,\qquad
                  \zeta=\sum_{r=0}^n x^{\otimes r}.                 \tag{38}
$$
Every word in $\zeta$ is retained. Its weight is nonpositive and $r(\alpha-d)\le 2B-A-\beta+\alpha-d\le2B-2\beta$ by the ordinary bound. Put $C_r=\sum_{i=0}^r x^{\otimes i}\otimes y\otimes x^{\otimes(r-i)}$ and $C_{-1}=0$. The stripped differential sends $x^{\otimes r}$ to $C_r-C_{r-1}$. Hence $\bar Q^b\zeta=C_n$. Every term of $C_n$ violates the charge cutoff since $A+\beta+n(\alpha-d)>2B$. The projected $\zeta$ is a cycle with empty coefficient one, contradicting Theorem 5(1). This proves a sharp transition at $\alpha=d$ in this example. It is an obstruction for all finite loss budgets of the prescribed charged type, even though the ordinary depth is $A$.

At $d=0$ this defeats even the unshifted ideal test on the second model. Its sole polynomial $T^A(1-X)$ is killed by $X=1$, while $T^B$ survives in the strictly truncated coefficient ring. For $d>0$ the unshifted certificate instead passes by the empty context. The negative-weight example from 06 has $A=2,B=3,d=1/4,\alpha=1,\beta=1/2$ and (38) gives $n=5$. Thus the six-entry dual certificate in that example is exactly the chain $\zeta$, before changing any exponents.

Consequently ordinary filtered comparison with identity leading unary term, even with exact action, cannot replace control of the signed charges when transferring the ordered conclusion. This example does not disprove the stronger geometric comparison of 03, whose trees do preserve those charges.
