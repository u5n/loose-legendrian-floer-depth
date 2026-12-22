# A sharper estimate from one meromorphic pole

The geometric result in §1 is independent of any virtual-chain hypothesis. Section 2 explains exactly how it improves the two quantitative conclusions if the scalar identity is available. This argument uses the original flat almost complex structure. There is no need to build a compactification of meromorphic disks or to count them.

## 1. Signed area and the equality case

Let $N\looparrowright\mathbb C^n$ be compact and write $P$ for orthogonal projection onto a complex line, identified unitarily with $\mathbb C$. Use coordinates in which $P(W)=W_1$. Put $K=P(N)$, and let $\widehat K$ be the union of $K$ with all bounded components of its complement. Write
$$
                         A_P=|\widehat K|
$$
for planar Lebesgue area. If $K$ lies in a radius $D$ disk, then $A_P\le\pi D^2$. This is the planar shadow construction, familiar for instance from [Cornea–Shelukhin](https://arxiv.org/abs/1511.08550). The claim here is a signed-area inequality for a specific forced disk with jumps.

Use the original family with a **radial** $f\ge0$ smooth and compactly supported inside the disk, and $0\le\zeta(t)\le1$. Require
$$
       d=\pi^{-1}\int_{\mathbb D} f>D,\qquad
       \int_{\mathbb D} f^2 < B_{\rm aux}
$$
with $B_{\rm aux}>\pi D^2$. Such choices follow by cutting off a constant just above $D$. On the distinguished component take the original projection coordinate and equation
$\partial_{\bar z}W=\zeta(t)f(z)e_1$. All other components are ordinary holomorphic disks. Assume the maps are continuous on the closed normalized disks with smooth traces off the finitely many flags, with finite Dirichlet energy and projected boundaries in $N$. Switches can have arbitrary signs and multiplicities. Denote by $e$ the signed sum of vertical symplectic areas.

**Proposition.** Every such tree satisfies
$$
                           e\ \ge\ -A_P .                              \tag{13}
$$
Suppose $A_P>0$ and a boundary output lies in an embedded open patch $U$ of the immersion. Equality is impossible if either of the following conditions holds throughout the tested patch:

* $P(U)\subset\operatorname{int}\widehat K$.
* $T_q N\cap\mathbb Ce_1=0$ for $q\in U$, with tangent spaces understood in the ambient vector space.

**Proof.** Define
$$
 g(z)=\frac{2}{z}\int_0^{|z|} f(r)r\,dr .
$$
Since a smooth radial $f$ is smooth in $r^2$ near zero, $g$ extends smoothly there as $\bar z$ times a smooth function of $|z|^2$. Differentiation gives $\partial_{\bar z}g=f$. Outside the support radius, $g=d/z$. Thus
$$
                 V(z)=W_1(z)-\zeta(t)\big(g(z)-d/z\big)
$$
is meromorphic in the disk with at most one simple pole, and agrees with $W_1$ on a full collar of the boundary. Its residue, when nonzero, is $\zeta(t)d$. This is a statement about the first coordinate of the genuine solution, even though $W_1$ need not be holomorphic on the support of the forcing.

For a point $p$ off the boundary trace $\gamma$ of $W_1$, the argument principle on concentric circles gives
$$
  \operatorname{wind}_\gamma(p)
   =\#\{z:V(z)=p\}_{\rm mult}-\mathbf 1_{\zeta(t)>0}\ \ge -1.          \tag{14}
$$
If $V$ is constant use zero winding off that constant. Uniform convergence to the continuous boundary trace keeps the winding unchanged on all sufficiently large concentric circles. No zero of $V-p$ can then approach the boundary. On the unbounded component of $\mathbb C\setminus K$ the winding vanishes by continuation from infinity.

The signed area of $W_1$ equals the integral of this winding over the plane. Here is one justification at switching flags. The trace is a countable union of smooth compact arcs and finitely many flag values, hence has planar measure zero. The Jacobian is integrable by the Dirichlet bound. On each compact subdisk the ordinary area formula expresses the integral of the absolute Jacobian as the integral of unsigned multiplicities. Exhausting gives finite unsigned multiplicity almost everywhere in the plane. The signed formula follows by separating positive and negative Jacobian. For regular values off the trace their difference is the degree of the continuous disk map, hence the boundary winding. Sard's theorem on the exhaustion suffices. This proves the signed formula without differentiating the trace at a jump.

In fact when $\zeta>0$ one obtains the nonnegative decomposition
$$
 e+A_P =
 \int_{\widehat K} \#\{V=p\}_{\rm mult}\,dA(p)
 + \sum_{j=2}^n\int_{\mathbb D}|\partial_z W_j|^2\,dA
 + \sum_{\text{ordinary disks }v} E(v).                              \tag{15}
$$
Each other coordinate on the distinguished component is holomorphic. At $\zeta=0$ all areas are nonnegative. This proves (13).

If $A_P>0$ and equality holds, there is a pole. All other coordinates on the distinguished component and all ordinary components are constant. The interior meromorphic image avoids $\operatorname{int}\widehat K$, by openness at every finite value and the vanishing of the first term on the right of (15). Continuity on the collar precludes a boundary value in that interior. Even if the output lies on an ordinary component, constancy along the chain to the distinguished component carries its value to a boundary point of that component. This excludes the first patch condition.

Under the second condition, the projection to the other $n-1$ coordinates restricts to an immersion on the patch. Its fiber at a test point is locally a singleton. Use the embedded-patch assumption in its ambient sense (no second sheet through the test value). Compactness permits shrinking the ambient neighborhood to exclude other preimages. Since all other coordinates are constant, the distinguished boundary map is then constant on an open arc through that value or on a one-sided subarc incident to the flag. On that arc $V$ is constant. Subtract the constant and use Schwarz reflection across a smaller smooth circular arc, or extend the zero trace by zero and use Morera's theorem. Interior uniqueness gives a constant meromorphic map, contradicting the pole. This proves the strict assertion. $\square$

At any embedded point and $n\ge2$ the second condition holds on some smaller patch for a generic choice of complex line. Indeed the complex lines meeting a real Lagrangian plane nontrivially form the image of $\mathbb{RP}^{n-1}$ in $\mathbb{CP}^{n-1}$ after a unitary change of coordinates. This is a proper closed subset. Injectivity on the tangent is open. One can choose the line first and then the radial forcing in that direction. For a previously fixed direction the strict assertion requires checking a patch condition.

## 2. The finite set of possible negative exponents

Assume the ordinary and graph inputs of the manuscript giving the curvature-insertion identity, at finite cut with evaluation supports arbitrarily close to the unperturbed output images. In particular the scalar weighted correspondence has a diagonal output in the chosen patch. Shrink its test to a compact subset of that patch. Assume the exact primitive convention, the degree hypotheses $n\ge6$ and the ordinary tube estimates there. Use actual switches on the auxiliary immersion with both copies included. Let $\mathcal X_1$ and $\mathcal Y_2$ denote its finite ordered degree-one and degree-two switch sets. Set $w(0)=0$ for a diagonal degree-two slot. Choose $M$ bounding the comass of the exterior derivative of the sum of the unit charging forms for $\mathcal X_1$. They give zero charge at $\mathcal Y_2$ by the grading. Put
$$
 \mathcal S=\left\{w(y)+\sum_{x\in\mathcal X_1}m_x w(x):
  y\in\mathcal Y_2\cup\{0\},\quad m_x\in\mathbb Z_{\ge0},\
  \sum_x m_x\le\lfloor 2M B_{\rm aux}\rfloor\right\}.                 \tag{16}
$$
If a patch condition holds and $A_P>0$, put $J=[0,A_P)$. Otherwise put $J=[0,A_P]$. Define
$$
                          L_P=\max(\mathcal S\cap J).
$$
This maximum exists since zero is in the set. The bound is discrete even when the full group of periods generated by the primitive jumps is dense.

**Corollary with the indicated chain inputs.** In the depth estimate and in the polynomial ideal certificate one can use $L_P$ in place of $B_{\rm aux}$. In particular
$$
 0<\mathfrak d(\mathcal A_F)\le L_P\le A_P,\qquad
 T^{L_P}\in (f_1,\ldots,f_{d_2})\quad
 \text{over }\big(\mathcal O/\{v>L_P\}\big)[Z].
$$
The ideal assertion has the extra cohomology and transfer hypotheses of Theorem B. For the corresponding single output $0<w(y)=\mathfrak d(\mathcal A_F)\le L_P$. If a strict patch condition holds and $A_P>0$, then $L_P<A_P$. These statements apply to the fixed algebra of the scale lemma when its stated comparisons to the finite graph calculations are available.

**Proof.** Consider an outer scalar insertion term with one degree-two slot, all other inputs of degree one. Only terms with $e\le0$ can contribute at total order at most zero. Its signed vertical area is minus the sum of its input jumps, including the distinguished slot if it is a switch. The charging estimate on this *outer* tree gives at most $M(e+2B_{\rm aux})\le 2M B_{\rm aux}$ degree-one switch inputs. Diagonal inputs can be arbitrarily numerous, but add no weight. Thus $-e\in\mathcal S$. By (13) and, when applicable, its equality case, $-e\in J$ whenever that term is supported over the test patch. If a fixed labeled outer problem has no unperturbed output in the compact support of the test, compactness separates them. The evaluation support may be shrunk to keep the contribution zero. There are only finitely many outer problems *at each cut*. This last qualification is essential. We used (13) for unperturbed representatives, not for arbitrary off-shell perturbations.

Hence all contributing outer multipliers have valuation at least $-L_P$. The endpoint identity then puts the order of the inserted curvature at most $L_P$. The zero input gives positive order as in the original proof. For formal letters keep the original finite cut based on $B_{\rm aux}$, so the same bounds on total letters and positive-energy insertions still hold. In the factored scalar identity multiply by $T^{L_P}$ and discard orders strictly above $L_P$. Every coefficient of a multiplier now has nonnegative valuation, since the only negative factor can be $T^e$ from its outer tree. This gives the stated ideal membership. The one-output initial-polynomial argument uses just this truncated identity and the area-weight equality. No limiting argument with ideals or suprema is involved. $\square$

The same replacement applies to a sufficient closed-target escape inequality when the corresponding local restriction and comparison hypotheses hold. The projection, the tube constant and the finite set (16) may depend on the actual auxiliary immersion. They do not automatically give one improved constant depending only on the link. In particular (13) is unconditional at the level of genuine forced trees, whereas the depth and ideal claims still require a chain identity. This estimate by itself does not remove (G).
