# A finite linear test for the switch certificate, invariant under the chosen comparisons

## 1. Statement and scope

Use the exact collared filling of the manuscript, $n\ge6$ even, with $H^1(F;\mathbb C)=H^2(F;\mathbb C)=0$. Use $x_j$ for the ordered degree-one point inputs, $y_i$ for the ordered degree-two point outputs, $w$ for the primitive jump of a label and
$$
   U(\gamma)=\sum_j\gamma_j w(x_j),\qquad
   \mathcal O_D=\mathcal O/\{v>D\}.
$$
A diagonal has weight zero. The variable $Z_j$ is a commuting indeterminate of valuation zero. In the transferred algebra on cohomology plus point lines write
$$
             f_i(Z)=\sum_\gamma a_{i,\gamma}
                          T^{w(y_i)-U(\gamma)}Z^\gamma.               \tag{10}
$$
A coefficient with a negative exponent is zero. It suffices to know the coefficients through a real bound $B>0$. Interpret an unavailable coefficient above $B$ as zero in the matrix below.

The **pure algebra** in §§3–4 requires only the weight and charge inequalities given in §2 and a change of presentation of the indicated form. Section 5 supplies a witness for the calculated system by the graph identity. The numerical matrix requires actual signed coefficients $a_{i,\gamma}$. No computation of those geometric counts is being asserted.

Choose positive tube costs $\alpha_j$ for the $x_j$ and $\beta_i$ for the $y_i$ as in §2. Set $q(\delta)=\sum \alpha_j\delta_j$. For $0\le D\le B$ form the following finite matrix over $\mathbb C$:
$$
\begin{aligned}
  \mathcal R&=\{\theta\in\mathbb N^{d_1}:\
                  U(\theta)\ge0,\quad q(\theta)+U(\theta)\le 2B\},\\
  S_{i,\delta}&=w(y_i)+U(\delta),\\
  \mathcal C_D&=\{(i,\delta):\
                 0\le S_{i,\delta}\le D,\quad
                 q(\delta)+\beta_i+S_{i,\delta}\le 2B\},\\
  M_{\theta,(i,\delta)}
            &=\begin{cases}a_{i,\theta-\delta}&\theta\ge\delta
                         \text{ componentwise},\\
                         0&\text{otherwise}.\end{cases}              \tag{11}
\end{aligned}
$$
The row of the zero monomial is included. Write $e_{\varnothing}$ for its coordinate vector. The matrix is finite since all letter costs are strictly positive, even if the additive group of the actions is dense.

**Claim.** The first column threshold $D_{\rm lin}$ at which $e_{\varnothing}$ enters the span is the smallest exponent having a certificate of the support type (13) below. It is independent of the compatible packet and transfer choices in D4, with $B$, the weights, the tube costs and the point-line identification fixed. The statement of invariance includes nonexistence if there is no such threshold. If the geometric identity of §5 holds, then
$$
 0<\mathfrak d(Q_F^0)\le D_{\rm lin}\le L_P\le B,\qquad
 T^{D_{\rm lin}}\in (f_i)\subset\mathcal O_{D_{\rm lin}}[Z].
                                                                    \tag{12}
$$
Here one may take $L_P=B$ without any sharpening, or use the estimate in 07 for the radial family, with original energy budget $B=B_{\rm aux}$. When the strict patch condition there holds and $A_P>0$, $L_P<A_P$. With just one degree-two output one has $D_{\rm lin}=w(y)=\mathfrak d(Q_F^0)$.

There is no claim that (11) detects all arbitrary polynomial multipliers without the displayed support condition, or that its first threshold equals the depth for every number of outputs.

## 2. Charges and allowed changes of coordinates

On the source choose a function which jumps by one at the indicated ordering of a given double point, by minus one at the other ordering, and has zero jump at all other double points. It is constant near both preimages, equal to one near the second and zero near the first, with derivative in a small annulus on a single embedded sheet. Extend the derivative by normal projection and cutoff in a small tubular neighborhood of that annulus. The finitely many ambient supports can be made disjoint. In dimensions $n\ge6$ no two of the listed $x_j,y_i$ are opposite labels, so these choices are simultaneous. Replicate them on both copies. Pick positive costs so the scaled exterior derivatives have comass at most one. By disjointness the same holds for a sum with any signs. The primitive identity and Stokes give, at every ordinary vertex,
$$
   E=w({\rm out})-\sum w({\rm in}),\qquad
   \left|\sum c({\rm in})-c({\rm out})\right|\le E
$$
for any one assignment of signed charges $c$, extended antisymmetrically to opposite labels and by zero to all remaining labels. In a graph vertex replace the bound by $e+2B$. The estimates add across sector-matched edges, even through a diagonal homotopy which changes the evaluation point. Each ordinary parameter coefficient is labelled by the same unperturbed sector and area as its underlying family. Identities and differentials have zero cost on their edges. The inequalities therefore hold termwise in the D4 transports and their inverses. At a fixed finite cut use unperturbed representatives for the separate vertices. A single geometric representative for the composite is not needed.

Take a contraction on the diagonal forms onto cohomology, with the identity and zero homotopy on point lines. Apply the tensor homotopy transfer of the manuscript, §7, to $Q_F^0$. More explicitly, if $Q=d+\mathsf D$, the bar inclusion and projection are $(1+\mathsf h\mathsf D)^{-1}\mathsf i$ and $\mathsf p(1+\mathsf D\mathsf h)^{-1}$ with $\nabla\mathsf h=(\mathsf h\otimes1+\mathsf i\mathsf p\otimes\mathsf h)\nabla$. These are the filtered perturbation formulas with the tensor trick. To check coalgebra compatibility substitute the coproduct of the inclusion into its recursion, using $\mathsf h I=P\mathsf h=0$ and $\mathsf p I=P\mathsf i=1$. The correction to $\mathsf i\otimes\mathsf i$ is $\mathsf h\mathsf D I\otimes I+\mathsf i\otimes\mathsf h\mathsf D I$, giving $I\otimes I$. For the projection, composing $(P\otimes P)\nabla$ with $1+\mathsf D\mathsf h$ gives $(\mathsf p\otimes\mathsf p)\nabla$ by the side conditions. The equations $(1+\mathsf h\mathsf D)QI=\mathsf i Q_H$ and $PQ(1+\mathsf D\mathsf h)=Q_H\mathsf p$ follow from $d\mathsf D=-\mathsf D Q$, $\mathsf D d=-Q\mathsf D$ and the contraction identity, with $Q_H=\mathsf p\mathsf D I$. Thus the inclusion and projection are morphisms and $Q_H^2=0$. Each inverse is a locally finite expansion by the complexity bound. These maps need only be used algebraically. An arbitrary algebraic diagonal contraction is applied **after** the smooth integrations, without commuting it with integration.

Apply a comparison between the fixed structures from D4, with inclusion on the source and projection on the destination of this comparison. Denote the resulting morphism between the transferred structures by $\Psi$. In Taylor notation set
$$
  \phi(Z)=\Psi_*Z,\qquad
  A_{\cdot i}(Z)=\sum_{a,b\ge0}
                 \Psi_{a+1+b}(Z^a,y_i,Z^b).
$$
The two cohomology vanishings identify their degree-one and degree-two target spaces with the switch spaces. The elementary curvature comparison is
$$
                       f'(\phi(Z))=A(Z) f(Z).
$$
No prefix sign occurs since the shifted degree of each $Z_j x_j$ is zero. The following bounds apply to each exponent $E$ of a nonzero monomial with multiplicities $\gamma$:
$$
\begin{array}{c|c|c}
     & E & \text{charge bound}\\ \hline
 f_i & w(y_i)-U(\gamma)& q(\gamma)+\beta_i\le E\\
 \phi_j & w(x_j)-U(\gamma)& q(\gamma)-\alpha_j\le E\\
 A_{ji}& w(y_j)-w(y_i)-U(\gamma)& q(\gamma)+\beta_i-\beta_j\le E .
\end{array}
$$
In the first row charge the output negatively. In the next two use positive charges on the displayed types. Additionally, ignoring the $y$ charges gives $q(\gamma)\le E$ in the matrix row. Each entry is polynomial at fixed energy. For $\phi$ at zero energy use the unit charges on **all** degree-one letters, scaled by one common positive number, to see there is at most one letter. There is no zero-energy nullary term. On point lines the order-zero unary map is the identity. Thus $\phi=Z+O(T^g)$ and $A=1+O(T^g)$, possibly after decreasing the common gap. They give an invertible polynomial substitution and matrix at every cut. Indeed iteration of the difference from the identity in substitution raises valuation by $g$, and the matrix inverse is the finite geometric series at each cut. Allowed monomials in the inverse substitution satisfy the same bounds: replacing a letter by a correction subtracts its original charge, adds at most that charge plus the cost of the correction, and subtracts that correction's energy from the total input weight. Matrix multiplication likewise cancels adjacent $y$ charges and weights. In particular the full ideals are carried to one another under substitution.

## 3. A smaller space of witnesses

Use row multipliers of the form
$$
       g_i(Z)=\sum_{(i,\delta)\in\mathcal C_D}
                      b_{i,\delta}\, T^{D-S_{i,\delta}} Z^\delta
                         \quad\text{in }\mathcal O_D[Z].              \tag{13}
$$
The bounded support is part of the assertion. In $g_i f_i$ a term with $\gamma+\delta=\theta$ has exponent exactly $D-U(\theta)$. It survives precisely if $U(\theta)\ge0$, since each factor has nonnegative exponent. Furthermore
$$
   q(\theta)+U(\theta)\le
     (2B-S_{i,\delta}-\beta_i)+(E-\beta_i)
          +S_{i,\delta}-E=2B-2\beta_i .
$$
Thus no surviving term misses the rows in (11). Conversely if $\theta\ge\delta$ and $U(\theta)\ge0$, the area for $\gamma=\theta-\delta$ is $S_{i,\delta}-U(\theta)\le D$. Any negative area has zero coefficient. The matrix therefore uses exactly the needed coefficients. Since powers of $Z$ are independent, (13) gives $\sum_i g_i f_i=T^D$ in the specified quotient if and only if $M b=e_{\varnothing}$. No coefficient at exponent exactly $D$ is dropped.

The rows and entries are independent of $D$ while the columns enter by nondecreasing $S_{i,\delta}$. If a solution occurs there is a least threshold, one of finitely many $S_{i,\delta}$. A threshold zero cannot supply a nonzero constant row by the first charge inequality. This also explains why replacing the finite test by the limit of a sequence of increasingly large ideals is unnecessary.

## 4. Invariance of the support restriction

Let $g$ be a witness in (13) for $f$. Write $\psi$ for the inverse substitution and take
$$
                     g'=(g A^{-1})\circ\psi.
$$
Then $g'f'=T^D$. To check (13) for $g'$, start with a multiplier for output index $j$ with residual action $S=w(y_j)+U(\delta)$. Multiplication by an inverse-matrix entry in position $j,i$ of energy $E$ replaces the residual action by $S-E$ and changes the letter cost plus the output cost by at most $E$. Substitution of one inverse-variable correction of energy $E'$ replaces the residual by $S-E'$ and raises letter cost by at most $E'$. This is exactly the content of the last two charge inequalities, also valid for the inverses. Thus $q(\delta)+\beta_j+S\le2B$ is preserved in every expanded term, and an action falling below zero gives an exponent strictly greater than $D$, which vanishes. The operation is reversible by the direct substitutions and multiplications. Hence the set of successful thresholds is independent of both the comparable packet constructions and the contraction choices. An arbitrary filtered comparison (M) without the charge bounds would not prove this.

## 5. A geometric witness and its consequences

Use the fixed local system of D4, its ordinary inclusion $I$ from transfer, and $J_s=U_F(s)I$ before the strict fold at a sufficiently small scale. Evaluate the scalar graph identity on the folded $J_{s*}Z$. The point part at zero energy is $Z$. Its diagonal part has positive order: a zero-energy contribution with any letters would violate their positive charges, and no zero-energy nullary term occurs. The fold makes that diagonal one-form vanish over the test patch.

These substitutions are finite through total order zero. Indeed in each expanded term the total ordinary auxiliary energy $E_{\rm add}$ is at most $B$, as the graph side has $e\ge-B$. The sum of external letter costs is at most $e+2B+E_{\rm add}\le2B$ by charging every vertex. Before expansion, direct point slots on the graph are bounded by their positive costs and every remaining diagonal slot consumes at least the ordinary gap. One additional distinguished slot is allowed. The complexity inequality of D4 bounds all internal ordinary subdivisions. Thus the cut and a common sufficiently small scale can be chosen before taking Stokes or assembling polynomials. This is the extra argument required when formal letters have valuation zero.

The distinguished curvature is
$$
       \Delta_s(J_{s*}Z)=
          \sum_i f_i(Z)\sum_{a,b\ge0}(J_s)_{a+1+b}(Z^a,y_i,Z^b).
$$
Expand the graph multipliers on the right of the scalar insertion after removing $f_i$. Each term has one free $y_i$ input, the letter list $\delta$ and diagonal output. The signed total area of that multiplier before any shift is $-S_{i,\delta}$ by cancellation at every internal edge. Charge the letters and this **input** $y_i$ positively. The graph inequality and the ordinary estimates give
$$
                         q(\delta)+\beta_i\le 2B-S_{i,\delta}.
$$
The nonnegative ordinary areas also show $S_{i,\delta}\le -e$ whenever $S_{i,\delta}\ge0$. The outer bound is $-e\le B$ or, with the radial calculation of 07, $-e\le L_P$ for contributing outer problems. To use that bound keep the original auxiliary energy cut throughout. Now multiply the scalar identity by $T^{L_P}$ and truncate strictly above $L_P$, absorbing the common endpoint sign. Terms with negative $S_{i,\delta}$ disappear. The surviving multipliers have exactly form (13) at $D=L_P$. This proves existence in (11) with the stated geometric inputs.

The ideal certificate at the first successful threshold forbids valuation larger than that threshold on every positive input of the transferred degree-one space. Indeed substitution into the certificate is legitimate in $\mathcal O_D$ for such inputs. The two filtered transfer arrows give equality of the transferred and original depths. The zero input has strictly positive curvature order since there is no zero-energy nullary term. This proves (12).

With one output, in a certificate at a successful $D$ the least coefficient orders of the multiplier and $f$ must add to $D$. Their initial coefficient polynomials have nonzero product over $\mathbb C[Z]$ and that product must equal one. Thus both initial polynomials are constants. By (10) the initial order of $f$ is $w(y)>0$, and all its nonconstant terms with $U(\gamma)\ge0$ vanish. Evaluation on positive inputs preserves this order. At $D=w(y)$ a constant reciprocal of the leading coefficient is a supported witness: the charge bound on the constant gives $\beta_y\le w(y)$ and $w(y)\le B$. This proves the claimed equality for one output.

## 6. A finite example, not a disk count

Take one letter of weight $3$, two outputs of weights $5,7$, all costs one, $B=9$, and
$$
                   f_1=T^5-T^2 Z,\qquad f_2=T^4 Z .
$$
The only column before action $7$ that can account for the constant is $(1,0)$ at action $5$. It leaves the nonzero row $Z$. At $7$ the certificate $T^2 f_1+f_2=T^7$ works. Evaluation at $Z=T^3$ gives curvature order $7$. Writing $Z_{\rm new}=Z_{\rm old}-T^3$ and substituting $Z_{\rm old}=Z_{\rm new}+T^3$ gives $-T^2 Z_{\rm new}$ and $T^4 Z_{\rm new}+T^7$, with the same first threshold. The initial coefficient of an individual equation at the **zero input** can therefore move, even though the supported threshold and the depth do not.

## 7. Why the threshold is only an upper bound

There is a strict gap already in a one-variable weighted example satisfying all the numerical bounds of §2. Let $B=9$, $w(x)=3/2$, $w(y_1)=5$, $w(y_2)=11/2$, $\alpha=1/2$ and both $\beta_i=1$. Take
$$
                   f_1=T^5-T^2 Z^2,\qquad f_2=T^4 Z .
$$
For $v(z)<3/2$ the first equation has order $2+2v(z)<5$. For $v(z)>3/2$ it has order five. For $v(z)=3/2$ the second has order $11/2$, attained as the joint minimum at $z=T^{3/2}$. Thus the supremum of the two-equation minimum is $11/2$.

The first supported certificate threshold is seven. At seven use $T^2 f_1+Zf_2=T^7$. Below seven, any constant row requires the column $(1,0)$ at action five with coefficient one. Its $Z^2$ row remains nonzero. The only other columns capable of affecting this row are $(2,1)$ at action seven and $(1,2)$ at action eight. This proves the obstruction, including at nonintegral thresholds. Even without a support bound on the multipliers, the coefficient of $Z^0 T^D$ forces a term $T^{D-5}$ in the first multiplier when $D\ge5$. Its contribution $-Z^2 T^{D-3}$ would need $Z T^{D-7}$ in the second multiplier or $Z^2 T^{D-8}$ in the first. Both are unavailable for $D<7$. For $D<5$ the constant target itself is unavailable.

This is a polynomial example only. It prevents inferring a depth equality from the algebraic certificate alone. It is not asserted to arise from a filling.
