# The strip calculation for the winding-one problem

This file concerns the actual smooth Lagrangian branches, with the standard complex structure in the auxiliary Euclidean space. No simultaneous linearization by a holomorphic coordinate change is assumed. The statement proved below is about Cauchy data on small necks. Its conclusion is a uniform gluing estimate. The existence of a system of virtual chains is a separate question.

## 1. Reduction before making virtual choices

Write $N\to\mathbb C^n$ for the closed exact immersion. Use the compactly supported forcing $f$ and the cutoff $\zeta(t)$ in the manuscript. The projected degree-one disk in the product is a biholomorphism. On its source take the point over zero and the tangent ray mapped to the positive real ray. Conversely one interior point and one tangent ray determine a unique biholomorphism to the disk, by the transitive action of the disk automorphisms on such data with trivial stabilizer. All other horizontal components are constant, their values being the angles of the attaching nodes toward this distinguished component. This follows along the unique paths in the dual tree. The horizontal factor has no nonconstant spheres. Neither does the vertical factor. There are no stable trees consisting of constant spheres with one attachment and no interior marks. Thus the angle prescription loses no components.

The reduced equation has a framed component and ordinary components. In the projection coordinate the former satisfies
$$
 \bar\partial W=\zeta(t) f e_1.
$$
The latter satisfy the ordinary disk equation. In a neighborhood of every boundary node the equation is the ordinary equation. In a family near a fixed nodal domain the support of $f$ remains on the framed thick part. To see this, stabilize the domain by adding interior slice marks if necessary. The projection is the map which forgets all marks other than the frame and contracts components off the framed disk. On a bubble it is constant on the boundary circle of the target disk. In a plumbing chart, small half-disks around the attaching points on the framed component contain the vanishing necks and the attached regions after this contraction. This can also be seen on the double by normalizing the conjugate pair of frame points to $0,\infty$ and fixing the ray. On a thick part separated from the first node the coordinate changes are fractional linear maps. In crossing a node the plumbing coordinate is $-q/z$ with $q\to0$, and on a compact subset away from the node it converges to the attaching coordinate. The union beyond a fixed small cut in the framed disk is on the small side of that cut. Shrinking the cuts puts these neighborhoods outside the compact support of $f$.

This identification is at the level of solutions with markings. It gives a particularly simple choice of horizontal equation for a thickening with **vertical** obstruction variables. Retain the horizontal equation exactly. At a constant component its linearization is the real disk operator with constant boundary line, with a one-dimensional kernel and no cokernel. With the principal angle fixed, writing differences as child minus parent and ordering vertices outwards gives a triangular matrix with diagonal one on these kernels. At a switched node the vertical matching target is a point. At a diagonal node it is the tangent space of the lifted branch. There is a single circle condition in both cases. In particular the zero eigenvalue in a vertical diagonal neck below must not be inserted a second time at a switched neck.

## 2. A uniform boundary data theorem

Fix a half-strip coordinate of width one. At a given node there are two cases.

* At a diagonal node the two boundary arcs of a thin strip have values in one smooth sheet.
* At a switching node they have values in two smooth transverse sheets in the order imposed by the lifted arcs. The two raw jumps are inverse. The end limits are the same target point and are fixed there.

Translate the common point to zero and use a unitary basis in which the tangent planes are $L_0=\mathbb R^n$ and $L_1=\prod_j e^{i\theta_j}\mathbb R$, with all $\theta_j=0$ in the first case and $0<\theta_j<\pi$ in the second. Flatten a single sheet by subtracting its graph. For transverse sheets write them as graphs $a+g_0(a), b+g_1(b)$ over the complementary tangent planes. The map $a+b\mapsto a+g_0(a)+b+g_1(b)$ has identity derivative and straightens both by its inverse. In the new coordinates, on $[0,L]\times[0,1]$ the equation is
$$
 \partial_s u + A u = F(u)\partial_y u,\quad
 A=I\partial_y,\qquad F(0)=0,\qquad u(s,j)\in L_j,\quad j=0,1. \tag{1}
$$
Here $I$ is multiplication by $i$ and $F=I-J_{\rm flat}$ is smooth. No claim that $F$ vanishes on the whole sheet is needed.

Let $p>2$, for example $p=4$. Let $H$ be the trace space $W^{1-1/p,p}([0,1],\mathbb C^n)$ with the two endpoint conditions. The real orthogonal spectral projections of $A$ are denoted by $P_+,P_-,P_0$, for positive, negative and zero eigenvalues. Write $H_\pm=P_\pm H$, $H_0=P_0H$. In component $j$ the real eigenlines are
$$
 e^{-i\lambda y}\mathbb R,\qquad \lambda=\pi k-\theta_j,\quad k\in\mathbb Z .
$$
Thus $H_0=\mathbb R^n$ on the diagonal and $H_0=0$ at a switch. Put $\lambda_*=\min_{\lambda\ne0}|\lambda|$ and take $0<\delta<\delta'<\lambda_*$. On intervals of length at least four set $d_L(s)=\min(s,L-s)$. On the left half-line set $d_\infty(s)=s$. Use the reversed coordinate and the operator $-A$ for the other half-line. Write $|v|_{k,\delta}$ for the supremum of $e^{\delta\inf_J d_L}\|v\|_{W^{k,p}(J\times[0,1])}$ over the closed unit intervals $J$ in the given strip. Use
$$
 \|u\|_\delta = |(1-P_0)u|_{1,\delta}
 +\|P_0u\|_\infty+|(P_0u)'|_{0,\delta},\qquad
 \|g\|_{Y_\delta}=|g|_{0,\delta}.
$$
The kernel term is a function of $s$. Only its derivative is given the exponential weight.

**Theorem 1.** For small incoming data
$$
  P_+u(0)=a,\qquad P_-u(L)=b,\qquad P_0u(0)=c \tag{2}
$$
there is one small solution of (1). The size threshold can be chosen independently of $L\ge4$. The outgoing data
$$
  \mathcal T_L(a,b,c)=\big(P_-u(0),P_+u(L),P_0u(L)\big)
$$
are smooth. The limiting map $\mathcal T_\infty$ is obtained by solving the left half-strip with initial zero coefficient $c$, then solving the right half-strip with its limiting zero coefficient prescribed to be equal to the left one. For every finite $j,m\ge0$, after restricting to a fixed small open ball,
$$
 \|\partial_L^m D_{a,b,c}^{\,j}
          (\mathcal T_L-\mathcal T_\infty)\|
      \le C_{jm}e^{-(\delta'-\delta)L/2} . \tag{3}
$$
All derivatives in the incoming data are in operator norm. The statement without any zero terms includes switches. At $L=\infty$ the matching of limits is precisely the diagonal fiber product. At a switch the two decaying problems are independent. The same estimates hold for finitely many disjoint strips, with a separate length in each factor.

### Proof of the linear estimate

There is a constant independent of $L$ bounding the inverse of
$$
 u\longmapsto ((\partial_s+A)u,P_+u(0),P_-u(L),P_0u(0))
$$
in these norms. For the right half-strip one can prescribe $P_0u(\infty)$ instead of its initial value. Here are details to make clear the treatment of traces and zero modes.

Reflect in $y=0$ by conjugation and in $y=1$ by $e^{2i\theta_j}$ times conjugation. The composition gives a unitary twist of period two. Multiplying by $e^{-i\theta_j y}$ gives periodic coordinates with a constant zeroth order term. The reflection of a $W^{1,p}$ section across the seams is $W^{1,p}$ because the traces agree. For $H$ the same assertion follows by the Sobolev trace theorem on the reflected strip, using a bounded trace extension and averaging over the reflection. Equivalently, the matching-trace pasting property for $W^{1-1/p,p}$ follows from the fractional Hardy inequality on an interval applied to the difference from the endpoint value. The projections are bounded in $L^p$ by the circular Riesz projection theorem, since each is a translated Fourier half-line with at most one endpoint mode removed. They are bounded in the trace space by applying the same projections on the doubled $W^{1,p}$ strip and taking the trace. Reflection-invariant data are preserved. A bounded right inverse of the end trace with image supported within one unit of the end is obtained by periodic trace extension, reflection averaging and a cutoff in $s$. This also supplies the separate extensions of prescribed positive or negative trace data. Their norms are bounded uniformly in $L$. Subtract them and absorb their images under $\partial_s+A$ in the right hand side.

Extend the remaining nonzero-mode right hand side by zero in $s$. On the full strip the inverse on these modes is the sum
$$
 \int_{-\infty}^{s} e^{-(s-r)A}P_+g(r)\,dr
 -\int_{s}^{\infty} e^{-(s-r)A}P_-g(r)\,dr . \tag{4}
$$
In the first integral the operator norm is bounded by $C e^{-\lambda_* (s-r)}$. After factoring out the lowest positive exponential and shifting Fourier indices it is the circle Poisson operator followed by a bounded half-line projection and unitary multipliers. The second integral has the analogous estimate. Formula (4) gives zero incoming data, as one sees first for smooth finite Fourier sums, then by the bounds. Unit interval norms of its values in $L^p$ are bounded by the sums of the input norms on unit slabs weighted by $C\exp(-\lambda_*\,{\rm dist})$. A partition into intervals of length between $1/2$ and one suffices, including terminal intervals. For $W^{1,p}$ use the interior estimate for the constant Cauchy–Riemann operator on the doubled strip with a cutoff in $s$ equal to one on the slab, supported on the slab enlarged by one at either end. This estimate follows from the planar Calderón–Zygmund inequality for compactly supported functions and a finite cover of the doubled circle. The zero extension was of the forcing, not of the solution, so the same estimate holds on end slabs. The distance weight is Lipschitz with constant one before exponentiation. Summing the resulting geometric series with exponent $\lambda_*-\delta$ proves the uniform bound. Density on compact slabs, or truncation of (4) on an infinite strip and local passage to the limit, gives the inverse for all the indicated inputs. Uniqueness follows mode by mode.

For the zero mode the equation is $u_0'=P_0g$. Integrate from the prescribed end, using the sign of the oriented interval, possibly from infinity. The $L^1$ norm is bounded by the weighted $Y_\delta$ norm times a sum bounded by $2\sum_{j\ge0}e^{-\delta j}$ up to a fixed end-slab factor. This proves the stated zero-mode estimate including continuity of evaluation at infinity. The proof works with $\delta'$ as well.

### Proof of nonlinear existence and uniqueness

The uniform Sobolev embedding on unit rectangles bounds $\sup|u|$ by $C\|u\|_\delta$. Moreover $|u_y|_{0,\delta}\le C\|u\|_\delta$ because $P_0u$ is constant in $y$. Smoothness of $F$ on a small closed coordinate ball and the product rule now give
$$
 \|F(u)u_y\|_{Y_\delta}\le C\|u\|_\delta^2,\qquad
 \|D(F(u)u_y)\|\le C\|u\|_\delta .
$$
The higher derivatives are uniformly bounded on the same small ball. Indeed in each term the one differentiated-in-$y$ factor carries the weight and every other factor is estimated in the sup norm. Apply the linear inverse and the contraction theorem at both weights, taking the smaller data ball. Uniqueness at the smaller weight identifies the two solutions. Differentiating the fixed point equation uses the same Neumann inverse at every order. This gives uniform bounds on all derivatives in the trace parameters.

The uniqueness also applies to a finite neck already known to have small image and small incoming traces. In the linear estimate use
$\|F(u)u_y\|_{Y_\delta}\le C\sup|u|\,\|u\|_\delta$ and absorb the last term. One does not assume a weighted norm bound on such a finite neck. A half-strip solution tending uniformly to a point and with uniformly small terminal trace after a sufficiently long cut is treated by this finite estimate on longer intervals. On the first half of each interval the weight is $e^{\delta s}$ up to a slab factor. Passing to an increasing sequence proves the half-line bound. For holomorphic ends tending to a transverse double point the required smallness of the trace follows from interior and smooth totally real boundary estimates on the last bounded slabs, or can be included explicitly in the half-strip hypothesis.

### Comparison and length derivatives

The zero Fourier coefficient of the left solution tends to $c_*$, which need not vanish. Use $c_*$ at infinity for the right solution. Both solutions differ from $c_*$ in $W^{1,p}$ on a slab at distance $s$ by $O(e^{-\delta' s})$, also after derivatives in the data. For the center this follows by integrating its derivative from infinity. At a switch use zero for $c_*$. Join the two solutions by cutting each to $c_*$ on a fixed number of slabs about $L/2$, with constant overlap. The boundary planes are linear, so the join obeys the boundary condition. Its defect in (1) is supported on those slabs and bounded in $Y_\delta$ by the right hand side of (3), including all data derivatives. No incoming trace is changed.

For length derivatives at any large base $L$ identify length $L+h$ with $L$ by
$$
 s\longmapsto s+h\chi(s-L/2)
$$
where $\chi$ changes from zero to one strictly inside the constant middle interval. After pullback, multiply the equation by $1+h\chi'$ to put the coefficient of $\partial_s$ back to one. The new terms are bounded by $C|h|$ as operators on the small ball, with all derivatives uniformly bounded for $|h|$ small. The joined comparison section on the fixed strip is independent of $h$ and its defect has the same estimates, since $\partial_y c_*=0$. Write the exact solution as this section plus a correction with zero incoming data. The inverse of the derivative of the equation for the correction is uniformly bounded, by the linear estimate and smallness of the nonlinear and length terms. The correction has size $O(e^{-(\delta'-\delta)L/2})$ by contraction. In the equation differentiated to any positive order the term containing the highest derivative of the correction is acted on by this same invertible operator. Each other term is a derivative of the defect or contains a lower derivative of the correction, with bounded remaining factors. Induction gives the same bound at every order. Endpoint traces are taken where the length change is the identity or a translation, so (3) follows. Lengths in a bounded interval are handled by smooth rescaling and the same local inverse argument. This proves Theorem 1.

## 3. A gluing coordinate suitable for an outer collar

With positive plumbing size $q=e^{-\pi L}$ use $r=1/\log L$ near $L=\infty$ and set $r=0$ at the node. The chain rule and (3) make $\mathcal T_L-\mathcal T_\infty$ flat at $r=0$. Each fixed derivative produces only a finite power of $L$ and $1/r$ times the decaying exponential. Extending the transfer by $\mathcal T_\infty$ for $r<0$ is smooth.

The extra logarithm also addresses transitions of the domain gluing parameters. If $q'=q h$ with $h>0$ smooth and bounded away from zero in the ordinary plumbing coordinates, then $L'=L-\pi^{-1}\log h$. Hence
$$
 r'-r=-\frac{r^2\log(1-(\log h)/(\pi L))}{1+r\log(1-(\log h)/(\pi L))}.
$$
This is flat as $r\downarrow0$, including all derivatives in additional smooth parameters on compact subcharts. Thus the identity change of the negative artificial length glues smoothly to the positive transition. In a product of necks this reasoning applies one coordinate at a time after the permutation of node labels. In contrast $r=1/L$ gives a generally nonzero quadratic correction on the positive side, so simply adjoining the identity for negative lengths in that coordinate does not even give a $C^2$ transition.

This last assertion concerns changes with the displayed positive unit factor. A change of stabilization contracting an entire component can instead multiply two plumbing parameters. It is essential to work on overlaps where both sets of stabilizing marks stabilize every surviving component before using this calculation.
