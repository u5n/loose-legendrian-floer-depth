# R5 · From finite graph operations to one bounded bar contraction

This is a consequence for the **chosen** local system. It uses R1–R4 and the ordinary scale transport of D4. We include a construction of the needed part of that transport. It does not assign to an arbitrary pre-existing disk theory the relative charts used in R4.

## 1. The reduced complex and the claim

Let $p$ be the image of the constant test patch under the smooth fold to the collared source $F^+$. It lies in the collar away from the support of nontrivial ordinary inner evaluations. Shrink those supports within a common smaller region at every finite cut. Put
$$
 V=\left(\ker(\Omega^*(F^+;\mathbb C)\xrightarrow{p^*}\mathbb C)
           \oplus\bigoplus_x o_x\right)[1].
$$
The shift means that a degree-one input has suspended degree zero. The kernel imposes a condition only on zero-forms. It is essential when treating arbitrary words. It contains every degree-one and degree-two input. The differential and wedge preserve the kernel, and all other diagonal outputs vanish near $p$, also in the scale family. Thus the curved operations and transport below restrict to $V$. Every such input has zero diagonal pullback on the test patch. For a constant function on the full, unreduced space this would fail.

Take the coaugmented tensor **coalgebra as a graded space**, including the empty word, with deconcatenation $\nabla$ and empty projection $\varepsilon$. The curved differential need not preserve the coaugmentation. Use Novikov completion in which each bounded-above energy window of a series contains only finitely many monomials, each a finite linear combination of finite tensors. We allow real exponents bounded below. In the nonnegative lattice a map of loss $B$ is allowed to take values in $T^{-B}$ times that lattice. Write $Q^0$ for the fixed ordinary coderivation of D4 on this space.

**Assertion.** There is a degree $-1$ linear functional $H^0$, of valuation loss at most $B$, such that
$$
                     H^0 Q^0=\varepsilon .                            \tag{A}
$$
In fact every contributing exponent of $H^0$ is strictly greater than $-B$ with the strict forcing bound. Consequently
$$
       h=(H^0\otimes 1)\nabla,\qquad Q^0h+hQ^0=1.                       \tag{B}
$$
Thus $T^B h$ contracts multiplication by $T^B$ on the nonnegative lattice. Neither (A) nor (B) is an assertion that the unit cochain of the original unshifted de Rham complex is exact. They concern the bar differential **with curvature insertions**, on the indicated reduced complex.

## 2. The relative scalar Stokes formula over the scale

Work first at a finite cut. Let $s$ be the perturbation scale in a small positive interval. Retain it as the common base in every ordinary factor and on the graph. On the ordinary side denote the total differential by
$$
                d_s + Q_s + ds\, C_s .
$$
Here $Q_s$ has degree one, $C_s$ degree zero, and $Q_s'=Q_s C_s-C_s Q_s$. These are the ordinary formulas of D2 and R2 using fiber-first integration. On the graph side first fold all inputs and use the scalar pushforward to the scale interval with the test **last** and the sign $(-1)^S$ of R2. Normalize by the single sign making the empty endpoint term positive after rearranging Stokes. Denote it on constant words by
$$
                  \mathcal H=H_s+ds\,K_s.
$$
The degree of the output over the scale on a word of suspended degree $d$ is $d-1$, since the input forms have degree $\sum a_j$, the test contributes $n+1$ and the relative fiber has dimension $n+f+4$ with $h_0=0$. Hence the two functional degrees on constant words are $-1,-2$ respectively. The pullback test can have a base component. It is closed on the total chart, which is all that is used.

Here are the checks needed beyond the degree-one calculation. An input $ds$ in slot $j$ moves past the coefficient prefix of degree $A$, the pushforward of parity $f$ and the change in $S$ equal to $1+f+P$. Thus the resulting sign is $1+A+P$. Equivalently $\mathcal H(ds\,w)=-ds\,\mathcal H(w)$ after the tensor coefficient has been moved to the left. Input faces are the ordinary compositions of R2 at every scale. Output-side ordinary factors vanish with this test **on the scale family**. When the ordinary output is in the test support, the ordinary tree there is constant through the embedded patch on its true locus. Its external inputs vanish there by the definition of $V$ and the fold, including zero-forms. Without external inputs that tree is unstable. The same supports work on the whole interval after shrinking the upper scale bound. The fixed left end has just the empty-word term of absolute degree one, independent of $s$. For nonempty words the folded forms on its patch are zero. The right end is empty. The degree-one part in base forms of the endpoint term therefore vanishes.

For vertical fiber dimension of parity $f$, solving fiber Stokes for $d_s$ yields the signs $S+f$ on the differentiated integral and $1+S+f$ on its boundary. The two identities in R2 §3 now give, as maps on words,
$$
 d_s\mathcal H+\mathcal H(d_s+Q_s+ds\,C_s)=\varepsilon.
$$
In this display $d_s\mathcal H$ means postcomposition with the base derivative. Before insertion, the graph signs are computed on the external word. The prefix $A+P$ is its suspended Koszul sign. This proves the equality for arbitrary homogeneous words in $V$, by applying Stokes to the actual degree components, including the component over $ds$. In particular
$$
              H_sQ_s=\varepsilon,\qquad
              H_s'+K_sQ_s-H_sC_s=0 .                                \tag{C}
$$
Replacing the last minus by a plus would prevent cancellation with ordinary transport. Keeping only the first equation loses the compatibility needed to construct one functional at all orders.

## 3. Passing to all orders without evaluating at zero

Use the complexities
$$
       m(k,E)=k-1+2\lfloor E/g\rfloor,\qquad
       b(k,e)=k+2\lfloor(e+B)/g\rfloor ,
$$
where $b$ is used for any functional having one graph vertex. The graph exponent may be negative. Inserting an ordinary vertex adds at most the available complexity, since $k=k_o+k_i-1$ and floors are superadditive. More generally, substituting $j$ ordinary Taylor maps of arities $k_i$ into a $j$-slot graph gives $k=\sum_i k_i$ and the cost sum includes $j+\sum_i(k_i-1)=k$. The estimates include empty blocks. The trivial unary identity and the differential cost zero. Every other ordinary vertex, including every vertex of $C_s$, has strictly positive complexity. A constant diagonal binary operation costs one. No zero-energy unary scale term occurs. All graph complexities are nonnegative. At bounded complexity, external arities and energies are bounded, the possible energies are finite at each arity by the original lists and finite subdivisions, and the number of nontrivial vertices is bounded. These are finiteness statements about Taylor coefficients, not about an untruncated tensor length after arbitrary insertions.

Choose simultaneous intervals $0<s<\delta_m$ decreasing in $m$ on which all identities of complexity at most $m$ are valid. On the ordinary side construct the coalgebra map $U_s$ with identity unary part at energy zero by
$$
                U_s'=-C_s U_s .
$$
At each positive complexity $m$ its length-one output coefficient is the negative integral of the corresponding coefficient of $C_sU_s$ from a fixed $\sigma_m\in(0,\delta_m)$ to $s$. Only smaller levels of $U$ enter. Complete to the coalgebra map by ordered partitions, allowing positive-energy empty blocks. The equation holds in every output length by differentiating those partitions. The inverse exists recursively by positive complexity. Then
$$
                    Q^0=U_s^{-1} Q_s U_s
$$
is constant at each coefficient since $Q_s'=Q_s C_s-C_s Q_s$. This also gives $(Q^0)^2=0$ and $\varepsilon U_s=\varepsilon$. The same construction on the two copies commutes with the fold by uniqueness at the common basepoints. There is no need for $U$ to preserve the empty **inclusion**.

Set $L_s=H_s U_s$ and $M_s=K_s U_s$. Equation (C) gives
$$
              L_s Q^0=\varepsilon,\qquad L_s'=-M_s Q^0 .
$$
Choose a basepoint $\tau_b\in(0,\delta_b)$ for each graph complexity, including zero. On each arity and exponent define
$$
 J_{k,e}(s)=\int_{\tau_{b(k,e)}}^s (M_r)_{k,e}\,dr,\qquad
              H^0=L_s+J(s)Q^0.                                      \tag{D}
$$
Crucially, $J$ is integrated at the complexity of **its own** coefficient before composition with $Q^0$. Each coefficient of $JQ^0$ uses only smaller or equal complexities. All integrals used in one coefficient exist on compact positive scale subintervals. Allowing distinct basepoints avoids a common lower scale across orders. Differentiating gives zero for each coefficient of (D). Multiplication on the right by $Q^0$ gives (A) since $(Q^0)^2=0$. The term $JQ^0$ is a correction of functionals. It does not change a face of a geometric chart.

Every term contains exactly one graph source of exponent $>-B$ and all additional terms have nonnegative area. Energy sets remain locally finite at each arity. On a series with finitely many monomials below each bound, the loss bound allows using just the inputs through $D+B$ for outputs through $D$. This proves well-definedness and the valuation estimate in (A). Finally
$$
 h Q^0=(H^0\otimes 1)(Q^0\otimes 1+1\otimes Q^0)\nabla
        =(\varepsilon\otimes 1)\nabla-Q^0h .
$$
The minus is the Koszul interchange of odd $Q^0$ and odd $H^0$. This proves (B), including the empty word.

## 4. Consequences and exact scope

For any degree-one positive-valuation local input $a$ the series $\sum_{k\ge0}a^{\otimes k}$ is in this completion. Equation (A) gives the equality
$$
 1=\sum_{i,j\ge0} H^0\big(a^{\otimes i},\Delta_{Q^0}(a),a^{\otimes j}\big).
$$
There is no truncation in this equality. In particular curvature order greater than $B$ is impossible. The same reasoning applies to ordered products of coefficients in a complete filtered associative algebra for which the stated series converge, by multiplying the coefficient factors in their original order. The case of zero-valuation formal letters needs the separate estimates in R6.

If an ordinary curved coalgebra map $\Phi$ into this reduced system preserves the empty projection and has nonnegative filtration, $H^0\Phi$ satisfies (A) on its source. To apply this assertion to **all words** requires its image to be in the reduced system. A general comparison of the manuscript need satisfy this only on the degree-one substitution and its degree-two curvature for the depth estimate. No arbitrary comparison is inferred from the scalar functional. In particular (D) builds neither a prescribed virtual perturbation nor a raw all-order graph atlas for a different $Q$. It turns the selected finite calculations into a single bounded algebraic homotopy.
