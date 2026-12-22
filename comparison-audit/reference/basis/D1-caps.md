# From the capped spin determinant to a de Rham bar sign

All signs in this note have a specified order. They are for the even real dimension $n$ in the manuscript. Only the vertical index enters the ordinary calculation. Fibers precede their bases in the pushforwards. A product circle is treated separately by relative determinants. The convention here replaces an appeal to the sign of a *sum* of ordinary operations. We need a comparison for one boundary component at a time.

## 1. Data used from the ordinary orientation theorem

Write $x$ for an actual jump and $x^\vee$ for its inverse. Fix input caps $C_x$ with inverse paths for opposite jumps. Write $c_x=\det C_x$ with degree the index modulo two. Use the spin determinant of an oriented real Cauchy–Riemann disk after capping the ordered jumps. We use the ordinary orientation facts below.

1. The spin frame gives the orientation of a smooth real disk. For a direct sum with an oriented smooth boundary problem of even rank and even index, the spin orientations multiply in the indicated order. In the spin construction this follows by taking the sum of the two boundary frames, so the real constant factors are ordered and the interior complex factors and complex matching constraints are even.
2. At a **diagonal** node the smooth-boundary spin index glues by the fiber product. Use the child first, and use the orientation with the fiber of the first submersion before the tangent of the second factor. For a capped disk problem the domain boundary sign with $p$ inputs before the child and $l$ inputs on the child is $(-1)^{(p+1)(1+l)}$ in even dimension, with outward normal first.

These are the ordinary smooth-boundary conventions of [Akaho–Joyce](https://arxiv.org/abs/0803.0717v1), Convention 2.9, Lemma 5.4 and (77), with the diagonal case of (73). We use the ordinary spin orientation theorem here, not an existence theorem for immersed product perturbations. The domain sign continues to work with unstable unframed domains by taking the formal tangent of ordered flags minus infinitesimal automorphisms. Indeed adding enough auxiliary interior marks on each vertex puts both sides in stable domain charts. They are products locally with ordered open two-disks away from the neck. Removing their tangent factors after the comparison does not change any sign. An incidence slice removes the same factors. The lifted orientation and index conventions are those in the ordinary disk input (V).

For comparison, the final face sign below agrees with (85)–(86) of Akaho–Joyce. We do not identify a duality pairing on two caps with the direct sum of evaluation images without checking its order. The distinction matters for odd cap indices.

## 2. Explicit complementary cap operators

The following construction avoids a need to infer transversality of the two cap evaluation images from two separate genericity statements. Work in simultaneous unitary line coordinates for the two transverse planes. On the disk punctured at $1$ parametrize the boundary by $0<\theta<2\pi$. In one coordinate take the boundary line $e^{i\varphi(\theta)}\mathbb R$, constant on both tails. Let $0<\beta<1$ represent the difference of the end angles divided by $\pi$ modulo integers. Choose
$$
    \varphi(2\pi-)-\varphi(0+)=(\beta+m)\pi,\qquad m=0\ \text{or}\ -1.
$$
A smooth path with these ends exists by angular interpolation. The two choices differ by one orientation reversal at the terminal real line, so choosing the parity of the number of $m=-1$ coordinates realizes the required orientations of the two total planes. Reverse the path on the opposite cap. It has $\beta^\vee=1-\beta$ and $m^\vee=-1-m$. Take the two caps with the same midpoint parameter $-1$.

On the punctured boundary the function
$$
   \varphi(\theta)-\tfrac{\beta}{2}(\theta-\pi)-\tfrac m2\theta
$$
extends periodically and smoothly across the puncture. All derivatives match because $\varphi$ is constant near both ends. Take it as the imaginary boundary value of a holomorphic function $G$ smooth up to the circle, by harmonic extension and harmonic conjugation on a disk. The holomorphic multiplier $(1-z)^\beta e^{G(z)}$ on the disk has boundary phase $\varphi-m\theta/2$. Dividing a kernel section by it gives a holomorphic function $v$ with $v=e^{im\theta}\bar v$ on the circle off $1$. Boundedness of the original section on end slabs gives growth $O(|1-z|^{-\beta})$ for $v$. Schwarz reflection via $z^m\overline{v(1/\bar z)}$ gives the same bound across the missing point. Since $\beta<1$, its Laurent singularity is removable. Comparing Fourier coefficients shows that $v$ is a real constant for $m=0$ and zero for $m=-1$. Conversely the sections obtained from these constants have exponential decay in strip coordinates and belong to the unweighted strip Sobolev space, and to the weighted one if the weight is sufficiently small. The sum of the two real indices is one by the opposite-end index formula (Akaho–Joyce (32) in rank one). Since the kernel dimensions already sum to one, both cokernels are zero. This proof also works after choosing positive weights below both first nonzero exponents, since the asymptotic spectrum is avoided.

The midpoint evaluations are therefore complementary in each coordinate, hence complementary for the total pair. These are auxiliary **orientation** caps. They need not have the full integer grading index of an input. Changing between oriented paths with the same endpoints changes the index by an even integer. Accordingly their determinant parities are the input degree parities. Actual dimensions throughout the Floer operation are computed with the grading and total Maslov correction, never by substituting an auxiliary ungraded index for the integer grading. See Akaho–Joyce (31)–(33) and Proposition 12.2.

## 3. The gluing map on determinant lines

We spell out the orientation comparison used for a vertical splitting. If a disk has marked switches, first put the tangent of the unfilled problem, including domain parameters, and then the cap determinants in the order of the raw flags $0,1,\ldots,k$. Moving cap factors through domain tangents always uses graded permutations. Evaluate this tensor in the determinant of the capped problem by gluing, with the orientations fixed in §1. Write $\widetilde U$ for this last oriented line. Its parity is $k$ since the index after capping is even.

For a switch output with label $y$, the raw output is $y^\vee$. Let $\rho_y\in\{1,-1\}$ be the sign of the pairing on the **ordered** oriented cap lines
$$
            c_{y^\vee}\otimes c_y \longrightarrow
                          \det(\text{real disk}).
$$
The map is obtained by gluing the opposite ends and contracting the inverse paths through their retracing, with the induced spin frame. The right side is oriented as in §1. The chosen order is raw output first. For a diagonal put $\rho=1$. This normalization uses the actual gluing of the inverse operators. No identification of $\rho_y$ with a simultaneous evaluation sign is needed.

### Compatibility of the determinant construction with the trace charts

For clarity, the analytic assertion used in the orientation comparison is weaker than equivalence of two virtual atlases. It concerns the linear gluing identification in a single chart. Stabilize by interior columns and the slices on the *same* cores, so the broken matched linearization is onto. Adjoin linear test coordinates on its kernel by restrictions to the cores and to the finite variables. These restrictions are injective since an end section with zero incoming values and zero remaining data is zero. Finitely many real coordinates and interior pairings with smooth test densities suffice to separate the finite-dimensional kernel. Appending the tests makes the stabilized linearization invertible. As each neck grows, the fixed-core reduced linearization with these tests converges in operator norm to the broken one, by the strip estimate in 01 and the smooth fixed-core equation in 02 of the accompanying construction. The continuing basis with prescribed test coordinates therefore converges, and any other normalized gluing whose basis converges on those cores and finite variables has the same sign. Indeed the change-of-basis matrix tends to the identity.

This can also be used as the definition of the stabilized linear gluing isomorphism. Independence of the tests follows from the same change-of-basis argument. Adding more columns does not change it, by the exact sequence of kernels with quotient the new coefficient space; in the appended-variable directions the quotient map is the identity. For several disjoint necks one appends the tests on the fully cut configuration. Finite length transfers in disjoint trace spaces form a direct sum, with a distinct length for each summand. The test isomorphism stays invertible on a product of sufficiently small gluing neighborhoods. Thus the determinant transport on this product is independent of the order of smoothing, up to the explicitly ordered matching and normal factors.

For use with capping or with auxiliary linear disk operators, the same assertion has the following direct check. In a unitary frame on the tails the two boundary planes can be made constant. For a diagonal choose one unitary trivialization along the local real sheet, extended smoothly to its neighborhood. For a switch use the separate frames at the two boundaries, each identity at the double point, interpolated by their small logarithms across the strip. The extra potential is bounded on the diagonal by a multiple of the derivative of the underlying map, and at a switch by that derivative plus the distance from the intersection point. On a sufficiently long tail it has arbitrarily small weighted slab $L^p$ norm at the weaker of two strip weights. On the middle of a finite neck it enjoys the estimate from joining the two ends in 01. More precisely the underlying solution minus the joined section is small in the weaker strip norm, and the joined section has exponentially small derivatives on the central transition. The potential on a diagonal contains no term proportional to an undifferentiated constant. Consequently multiplication by this potential on a section is small from the strip norm of 01 to its weighted forcing norm. If a leading coefficient occurs from real flattening, its difference from the standard one is uniformly small on remote ends and multiplies a transverse derivative. The inverse follows by the same Neumann series. For the unitary description the complex symbol is unchanged and one can cut the small potential to zero farther down the tails through a continuous family. Uniform convergence of the resulting linear trace maps follows by applying the inverse to the defect of the joined linear solutions: the tails of the limiting potentials are small in the weaker weighted norm, the thick restrictions converge, and on a diagonal the limiting constant is shared. One can first cut the tails at a large fixed distance with error uniformly small by the stronger weight, then pass to the limit on the fixed parts. On constant ends the transfer is the identity on the matched constant mode and $e^{-|\lambda|L}$ on every transmitted nonzero mode. This connects the construction to linear gluing with constant asymptotics. It only concerns Fredholm operators and requires no nonlinear smoothing theorem from another virtual-chain theory.

Changing a connection, a zeroth-order term, or a boundary trivialization through a homotopy fixed at the junctions preserves any sign ratio here. One covers the compact homotopy interval by finitely many stabilizations, takes the union of the columns, and uses the test coordinates locally. A positive weight can be chosen below the common first nonzero eigenvalue on the fixed ends. Kernel or cokernel jumps of the unstabilized operators do not affect the comparison.

### Determination of the local contraction sign

Consider an ordered pair, child then parent, to be smoothed at a switch. Move the two internal cap lines to the **right**, child cap before parent cap, keeping the surviving external cap lines in their final order. The following local factor compares the capped child and parent orientations, after that permutation, to the capped orientation of the smoothed disk with the ordered internal caps remaining on the right:
$$
                    (-1)^h\rho_y,\qquad h=|y|\pmod2.                 \tag{1}
$$
Here the ordinary domain sign of §1 has been separated off. At a diagonal the factor is one after the ordinary even-dimensional matching. We give the argument to avoid a sign inference based solely on a picture of two intersecting subspaces.

Cap the other switches first. This is allowed by the common stabilized gluing just described. All permutations in doing so are included in moving the internal factors to the right. The resulting vertical problems each have one puncture. The sign ratio for such a pair is unchanged on adding smooth oriented even-rank disk problems with **diagonal** matching in the auxiliary directions. Indeed in the numerator and denominator the auxiliary determinants multiply in the same order, and the ordinary diagonal orientation formula identifies them. Their indices and the auxiliary matching dimension are even. We may use separate paths on the two auxiliary disks with the same real plane at the node.

Here is a reduction to a test pair of one-puncture disks. On the child the boundary away from the puncture is an oriented path of Lagrangian spaces with the endpoints of $C_y$. Compare with $C_y$ using a unitary frame along that arc, constant and identical to the reference at each end, in the sense that the *change* of frame is the identity there. After adding two auxiliary complex directions the frame can be chosen in the stabilized spin class: representatives of a prescribed spin trivialization along the closed boundary after attaching the missing cap may be fixed on the cap, and their relative class on the remaining arc is adjusted by a loop of real orthogonal frames. The change of frame gives a based loop of unitary matrices. Its determinant winding $d$ may obstruct extension to the disk. On one of the auxiliary directions of the actual operator take a real boundary line rotated through $-2\pi d$ along the arc and constant near both ends, keeping the reference auxiliary pair constant. Its oriented frame supplies winding $-d$. Choose the auxiliary spin structure using this frame. The resulting change of frame is null-homotopic since the determinant induces an isomorphism on $\pi_1(U(N))$. It extends over the disk, fixed on the far end. The parent uses the same construction with reference $C_{y^\vee}$, with its own auxiliary winding. The changes of frame extend over the extra caps by the identity and agree on the smoothed neck. They identify the spin classes on the smooth glued disk because the removed inverse cap paths have cancelling frame continuations. The residual zeroth-order terms can be homotoped away by the preceding paragraph. Removing the auxiliary problems by the diagonal comparison reduces the sign ratio to $C_y$ for the child operator and $C_{y^\vee}$ for the parent operator.

In that test the orientations of the two fully capped disks relative to the ordered raw operator and cap bases have signs $\rho_{y^\vee}$ and $\rho_y$. The direct smoothing of the raw operators has sign $\rho_{y^\vee}$. In the list $[C_y,C_{y^\vee},C_{y^\vee},C_y]$ the second entry is the child cap and crosses the third entry, the parent operator. The sign is $(-1)^h$. Cancelling $\rho_{y^\vee}$ gives (1). The test needs neither an actual holomorphic disk in the reference class nor a separate assertion about generic evaluation maps.

## 4. Ordered flags

For $k$ inputs put $h_j=|x_j|$ on a switch, zero on a diagonal, and $h_0$ the **labelled output** degree on a switch, zero otherwise. The raw output cap has the same parity as $h_0$ since $n$ is even. Define the orientation of $U$ by
$$
  \widetilde U=(-1)^T\rho_{\rm out}\,
         U\otimes c_{\rm raw\,0}\otimes c_1\otimes\cdots\otimes c_k,
  \qquad
  T=\sum_{j=1}^k h_j\big(k-j+\sum_{r>j}h_r\big).                      \tag{2}
$$
Omit missing caps. This convention converts the raw output by inverse pairing. Under a reflection of the source the capped spin orientation reverses once, and the target orientation or $\rho_{\rm out}$ reverses once. All input cap bases and $T$ are fixed. Thus the two copies give identical operations if their underlying data correspond.

Write $p,l,r$ for the numbers of inputs before, in, and after a split block. Write $a,c,b$ for the corresponding sums of $h_j$ modulo two, $o=h_0$, $h$ for the intermediate parity, and $k_o=p+1+r$. The child and parent cap lists in order after their respective raw tangents are
$$
          [h,c],\qquad [o,a,h,b].
$$
The parent tangent has parity $k_o+o+a+h+b$. Reordering to the two raw tangents, then $[o,a,c,b]$, then $[h,h]$, costs
$$
 (h+c)(k_o+o+a+h+b)+h(c+o+a+b)+c(o+a)+hb
             =(h+c)(k_o+b)+h \pmod2.
$$
On the other hand $T_{\rm total}+T_{\rm child}+T_{\rm parent}
=a(l+1)+(a+r+b)(c+h)$. By (1) the extra $h$ from the permutation cancels, and $\rho_y$ cancels the child conversion. Adding the domain sign of §1 leaves the raw boundary exponent
$$
                  (p+1+a)(1+l+c+h).                                  \tag{3}
$$
At a diagonal use $h=0$ and omit the two internal cap lines. The diagonal matching has even dimension, so the displayed calculation is unchanged. This establishes the actual face convention before any sum of operations.
