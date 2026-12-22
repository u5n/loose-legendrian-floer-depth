# R2 · Stokes with the angular test last

The assertions about signs here use R1 and the existence of the local integrations checked in R3–R4. This calculation needs only the scalar pairing used in the manuscript. In particular we do not require a submersion of the perturbed principal disk to the output angle. All degree calculations are on homogeneous inputs.

## 1. Ordering the horizontal lines

Work on the reduced graph. A constant horizontal component has one angle and a real disk operator with tangential kernel equal to that same oriented line by evaluation. On the framed component the equation for the horizontal variation with boundary $\operatorname{Re}(v/z)=0$ has kernel $a+ibz-\bar a z^2$, $a\in\mathbb C,\ b\in\mathbb R$. Index three gives surjectivity. This is exactly the tangent to the space of biholomorphisms. Use the interior preimage of zero and the preimage ray as coordinates. The derivative is an isomorphism by the free transitive automorphism action, with a fixed overall orientation sign.

Order horizontal matching constraints away from the framed vertex. Take a difference child minus parent for both kinds of node. The matrix on the angle of every nonframed vertex is triangular with identity diagonal, before doing any vertical matching. The same permutation on equations and variables contributes no sign. At a clean switch the constant horizontal tangent is the tangent of the matching circle. The normal problem is exactly the point problem of R1. A diagonal has the vertical sheet as its remaining match. This is a splitting of the determinant of the triangular operator, including its cokernel, since after taking the horizontal kernel the off-diagonal zeroth-order block can be turned off continuously. Use the spin structure on the horizontal factor fixed once on the principal disk. The constants have contractible horizontal boundary loops. A reversal of the principal orientation affects the entire scalar identity at once.

For a winding-zero correspondence with vertical output $Y$ take the pullback over $S^1\times Y$ with the **same relative orientation**. In actual fiber coordinates the order on its source is
$$
             [\ker dp,\ TS^1,\ TY].
$$
If starting with $TS^1$ first, the conversion costs $(-1)^g$ for relative dimension $g$, since the added noise ranks are even. Omitting this move and still using fiber-first integration gives the wrong sign for odd $g$. One can realize the relative convention by putting the horizontal kernel directly against its matching line before comparing vertical orientations. On an input face this leaves precisely the ordinary pushforward, as a base change. For example on $S^1\times[0,1]\to S^1$, the fiber-first integral of $dx$ is $+1$ with positive fiber. Dividing the unpermuted source orientation $d\theta\wedge dx$ on the right by $d\theta$ instead gives the negative fiber. This detects the missing permutation.

A smooth horizontal gluing in this reduction uses the domain with its point and ray and no horizontal gluing choices. In a normalization fixing the frame, changes of horizontal variables on any bubble converge to the attaching angle. At the limit their variations are determined by the attachment and the single frame. Thus on that kernel the restriction to the framed core is an isomorphism with the same limiting frame coordinates. This can also be checked by varying the three automorphisms simultaneously on the projected curve. The angular matching just computed accounts for every other horizontal variable. The vertical fixed-core comparison therefore has the additional block $[dt,\text{point},\text{ray}]$ in front, of parity four. This is a construction on the reduced problem. It gives no comparison with an independently perturbed horizontal atlas.

## 2. A separate test at parameter corners

Let $C$ be the unframed parity of the child tangent, equal to its relative parity since vertical targets are even. Write $j=1$ when the frame lies on the parent, $j=0$ otherwise. For a disk cut of the whole parameter problem the sign is just $\zeta$ of R1. At a fixed endpoint the frame alone has dimension three. The outward disk normal crosses it once, and the frame crosses the child exactly when $j=1$. Thus the **fixed endpoint** disk sign is
$$
                         \zeta+1+jC .
$$
Taking the disk boundary first and then the parameter boundary costs $\zeta+jC$, since the parameter normal crosses the child when $j=1$. Both orders have the same extra sign for using the left endpoint. The difference is one. Treating the three frame variables as an even block after restriction fails this check.

There is an independent double-disk test. Put $P,Q$ equal to the prefix sums of $1-h$ for two slots and $B,C$ the relative parities of the two inserted disks. Write $z(P,C)=(1+P)(1+C)$ and work modulo two. For a nested child the two exponents in the common final order child, middle, root are
$$
 z(P,B+C+1)+z(Q,C),\qquad
 z(P+Q,C)+C+z(P,B).
$$
The term $C$ is moving a second outward normal over the extracted child. For two disjoint slots with $P,Q$ the prefixes **before expansion**, the two exponents in the common order left, right, root are
$$
 z(P,B)+B+z(Q,C),\qquad
 z(Q+B+1,C)+C+z(P,B)+BC .
$$
The right prefix grows by $B+1$ when the left slot is expanded. In both displays the sum is one. These three kinds of adjacent transpositions generate the ordering comparisons for an arbitrary iterated corner. The common objects and actual restrictions of perturbations still have to agree for this calculation to apply.

## 3. Direct scalar calculation

Use the suspended convention of D2 with sector degrees $h_j$, form degrees $a_j$, $P_j=\sum_{b<j}(1-h_b)$, and output label degree $h_0$. Put
$$
 f=k-2-\sum h_j+h_0,\quad
 S=\sum_j a_j(1+f+P_j)+\binom{f+1}{2}+1+\lambda(f+1).
$$
Here $\lambda$ normalizes the constant diagonal binary operation and the binomial denotes $u(u-1)/2$ with $u=f+1$, also for negative integers. In the ordinary integration the output-relative dimension is $f$. For a graph with diagonal output it is $f+4$ over the vertical output before fixing the parameter. The dimension of every auxiliary integration ball is even and its density is top degree and closed. The order on the graph integrand is
$$
   \text{input forms in order},\quad
   \operatorname{ev}_0^*(\vartheta\wedge\eta),\quad
   \text{noise forms}.
$$
Here $\vartheta$ is the normalized angular form and $\eta$ a closed test form of top degree on the vertical target. No formal odd unit is used. Stokes differentiates just the inputs after summing the partition terms. On an input face the last test pulls back from the parent. Thus child fiber differentials cross only the preceding input forms.

Multiply the scalar equality $\int d\alpha=\int_{\partial}\alpha$ by $(-1)^{S+f}$ **on the unexpanded word of the whole domain before taking the boundary**, with all its external inputs. For the differentiated input at $j$ let $A=\sum_{b<j}a_b$ and $P=P_j$. Increasing $a_j$ by one changes $S$ by $1+f+P$. Hence its exponent on the left is
$$
                    S+f+A=1+P+A+S_{\rm differentiated}.
$$
For a child with relative dimension $g$ use $f=f_o+g+1$, inserted form degree $\sum_{\rm child}a_j-g$, and $\zeta=(1+P)(1+g)$. The exponent of that face on the right after Fubini is
$$
                     S+f+\zeta+gA=P+A+S_o+S_i.
$$
Indeed in $S+S_o+S_i$ the prefix contributes $(1+g)A$, the block and tail coefficients cancel, and the correction from the inserted degree is $g(f+g+P)$. The binomial terms give $(f+g)(1+g)$, the constants give one and the linear $\lambda$ terms cancel. This proves the second identity even for a nullary child. Moving the differentiated term to the right now gives exactly the same insertion sign, at the specified slot. On degree-one inputs $P+A$ is even. The parent sign depends on its actual inputs and includes the distinguished degree-two entry. Forbidden form degrees contribute zero by fiber integration. Positive and negative relative dimensions use the same parity formula.

On ordinary fibers, $p_!d=\partial p_!+(-1)^f d p_!$ where the first term means integration over the outward fiber boundary. This follows in product coordinates by writing vertical differentials first. Substituting the same identities gives the ordinary suspended relations. Retain the scale as a base parameter, so that multiplication of input $j$ by $ds$ has sign $A+f+(1+f+P)=1+A+P$. This gives $Q'=QC-CQ$ with the convention $d_s+Q+ds\,C$ and does not add a fourth or fifth free variable at a graph corner.

At the left endpoint the protected patch has no switch or nonconstant vertical component. Any input gives zero there. An ordinary output side with no input at an interior disk cut would have $2(d-1)+2<3d$ flags for $d\ge1$ constant vertices, which is unstable. An input on that side vanishes on the patch. The right endpoint is empty by the forcing estimate. The input-free left end evaluates by the identity on the angle and the patch, giving absolute degree one. The finite support choices in R4 are needed here. For these scalar tests the calculation proves the desired per-face sign without assigning a parity to an extracted odd coefficient. It does not assert a cyclic structure.
