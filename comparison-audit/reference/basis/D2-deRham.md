# The ordinary and framed signs with one convention

Continue the raw boundary orientation (3) in D1. We give an explicit choice of sign on pushforwards. The calculation also explains why the extra scale in the ordinary pseudo-isotopy is not counted as an additional framed variable.

## 1. A formula on smooth forms

All operations below act on the suspended complex. A sector of integer degree $h_j$ has coefficient form of degree $a_j$. Ordinary point sectors have $a_j=0$. Over a parameter interval they can have scalar differential forms in the parameter. Diagonal sectors have $h_j=0$. Put
$$
  f=k-2-\sum_{j=1}^k h_j+h_0,\quad
  u=f+1,\quad
  P_j=\sum_{b<j}(1-h_b),\qquad
  S=\sum_j a_j(1+f+P_j)+\binom{u}{2}+1+\lambda u .                   \tag{4}
$$
Here $h_0$ is the degree of the output label as read by the next vertex. Integers in binomial coefficients may be negative, with $\binom u2=u(u-1)/2$. All exponents of signs are read modulo two. For an ordinary operation $f$ is its relative virtual dimension over the output. The framed family has relative dimension $f+4$, and we use the **same** $S$ in (4).

Integrate inputs in increasing order and use the sign $(-1)^S$ on the oriented raw pushforward. Our fiber integration $p_!$ picks vertical differentials first and then base differentials. A homogeneous map extended over a graded coefficient ring uses the Koszul rule for a scalar on the left. In particular
$$
  p_!(d\alpha)=(\partial p)_!(\alpha)+(-1)^f d\,p_!(\alpha)
$$
for a fiber of dimension $f$ with its outward boundary. This follows by writing the forms in product coordinates and applying Stokes to the terms with one fewer vertical differential. It also applies to the finite integrations with noise and partitions since the noise degrees are even, and the partition derivatives cancel. For a map whose output target has odd dimension use the fiber-first relative orientation throughout. The original vertical output has even dimension.

Set the unstable unary coefficient to $d$ and the unstable nullary coefficient to zero. Fix $\lambda\in\{0,1\}$ once so that the oriented diagonal three-flag constant operation is $(-1)^{a_1}\alpha_1\wedge\alpha_2$. Indeed $f=0,u=1$ there, so changing $\lambda$ reverses precisely its overall sign, and the raw evaluation has degree $+1$ or $-1$ consistently on the oriented diagonal. Higher purely diagonal constants give zero because the pulled-back forms have no differentials along their positive-dimensional domain fibers. On a reflected copy the spin sign and output conversion have changed together, so the same $\lambda$ works.

## 2. One differential and one bubble

For one differentiated input in position $j$ write $A=\sum_{b<j}a_b$. Moving $d$ through the input wedge costs $A$. Moving the suspended unary operation through the shifted prefix costs $A+P_j$. Increasing $a_j$ by one changes $S$ by $1+f+P_j$. Consequently the two exponents in the differential cancellation are
$$
       S+f+A,\qquad A+P_j+S+1+f+P_j.
$$
They differ by one. This calculation uses the coefficient-form differential, including the differential on a parameter-dependent point sector.

For a boundary bubble denote child and parent by $i,o$. Put $g=f_i$ and write $P$ for the sum of $1-h_j$ on the prefix and $A$ for its coefficient-form degree. One has
$$
       f=f_o+g+1,\qquad u=u_o+u_i,\qquad
       \zeta=(1+P)(1+g) \pmod2 .                                      \tag{5}
$$
The last expression is (3) of D1. In the outer operation the distinguished coefficient form has degree $\sum_{\rm block}a_j-g$. On the child-first product the fiber of the child is first. Fubini costs $gA$ because its vertical differentials must cross the prefix. This includes the case of a point output. A summand for which a pushforward has a forbidden degree is zero on both sides.

The exact parity identity needed for the bar equation is
$$
         S+f+\zeta+gA = P+A+S_o+S_i \pmod2 .                          \tag{6}
$$
To verify it, let $L$ denote the part of $S$ linear in the coefficient degrees. The contribution of $L+L_o+L_i$ from the prefix is $(1+g)A$. Each letter of the block has coefficient zero in this sum, since its within-block prefix occurs twice and $f=f_o+g+1$. Each coefficient in the tail is zero as well, since the block prefix is replaced by $1-h_{\rm mid}$ and their difference has parity $g+1$. The constant contribution from the degree of the inserted coefficient is $g(f+g+P)$. The binomial contribution is $u_o u_i=(f+g)(1+g)$ modulo two. The three constants give one and the $\lambda$ terms sum to zero. Substitution proves (6). No positivity of $l$, the arity of the inner disk, is used. In particular a teardrop is inserted once at its specified flag.

In $d\,p_!$ the boundary term occurs with the additional minus sign from solving the Stokes formula of §1 for $d\,p_!$. Equation (6) says exactly that it cancels the bar insertion. Together with the differentiated inputs this proves the signed ordinary identity on the chosen system. For degree-one inputs the suspended prefix sign is positive regardless of whether the given input is a point or a one-form.

For a double cut the child-first fiber convention and the associativity of ordered integration give the same final pushforward for either parenthesization with the Koszul reordering. The two boundary orientations differ by transposing the two outward real normals. In the disjoint case, interchange of the two degree-one bar insertions also has sign minus. In the nested case the parent after one cut itself has the elementary sign (6), with the changed middle form degree. This is why the calculation was made for arbitrary degrees. There is no claim of pairwise cancellation of two iterated algebra operations without their normal and ordering conventions.

## 3. Application to the winding-one family

Use the framed vertical reduction, not an independent perturbation in the horizontal direction. Each winding-zero disk is its vertical problem times its constant circle. Relative to the circle output the linear evaluation of that free angle is the identity. In a basis with the circle first on source and target the relative determinant is the old vertical relative determinant. In fiber-first language one uses $\ker(dp)\oplus H\oplus T_{\rm vert}$ on the domain, where $H$ is the angle line, with the corresponding Koszul permutation if one starts with $H$ first. This is the base change of the ordinary correspondence. In particular it would be inconsistent to combine an uncorrected circle-first orientation of the total space with a fiber-first definition of pushforward when the relative dimension is odd.

At the switched flag the tangential cap of the clean circle is the real constant problem and its kernel identifies with the tangent to that circle by evaluation. Dividing out this factor leaves precisely the point line. At a diagonal the vertical output remains the lifted real sheet. Ordering vertices by distance from the framed component gives a triangular matrix with diagonal $+1$ on the child-minus-parent angular constraints. Permuting paired variables and constraints contributes two identical signs. One obtains this reduction even when the output is not on the framed vertex, since a rotation of the horizontal map at a distinguished boundary flag has derivative $+1$ in the angular coordinate.

The nonconstant horizontal factor is regular with a three-dimensional kernel, parametrized by the interior point and tangent ray. In the identity disk coordinate an infinitesimal biholomorphism is $a+ibz-\bar a z^2$, $a\in\mathbb C,b\in\mathbb R$. The parameterized Fredholm system is triangular. Removing the off-diagonal block by homotopy preserves the determinant identification and does not change the neck symbol. With the parameter first, the extra line is
$$
       \det T_t[0,1]\otimes \det_{\mathbb R}T_{z_*}\mathbb D
                              \otimes \det T_{\rm ray}S^1.
$$
It has parity four. It occurs exactly once, on the framed factor of any disk splitting, and commutes with each normal and cap factor. The framed point stays in the thick part. Comparing rotation conventions for the ray gives a single overall sign, independent of arity and switches. The vertical spin comparison of D1 applies to the linear boundary data even if no unforced map realizes the same class. The graph equation has the same vertical boundary symbol and is ordinary on the neck.

One can push to the vertical output using the output-augmented vertical charts. Include the output angle form $\vartheta$ by adjoining an exterior generator $e_{\rm an}$ of degree $-1$ with zero differential and using the closed total-degree-zero coefficient $e_{\rm an}\operatorname{ev}_{\rm an}^*\vartheta$. It restricts from the framed parent on every input face with the frame on the output side. The product, including the formal coefficient, crosses a fiber with sign $(-1)^{(1-1)g}=1$. The graded extension of a pushforward of degree $j$ obeys $F(ax)=(-1)^{j|a|}aF(x)$. Thus one extracts the coefficient of $e_{\rm an}$ **after** Stokes, without inverting the generator or treating the angle form as an even form. Pair the output with the closed vertical top form. This kills its exact differential by ordinary Stokes on the closed vertical target. The output-side ordinary faces vanish by the tested-patch argument, and the two parameter ends give the signed degree of the regular patch problem and zero, respectively. The only unpaired angle direction there has degree of absolute value one. Equations (4)–(6) now give the curvature insertion with the same differential and bubble sign at every flag. This argument is an orientation calculation for a system with the asserted chart and relative product properties.

## 4. Ordinary dependence on a scale parameter

Use the interval of positive perturbation scales $s$ in the base of both input and output of an ordinary correspondence. Unlike the free graph parameter $t$, $s$ is not integrated out. Choose the orientation of a relative fiber from the fixed-$s$ problem. At a split, append $ds$ last after the two ordered vertical fibers and the base of the outer output. All relative signs in (5) and (6) are unchanged. For an input multiplied on the left by $ds$ in position $j$, the extra sign is
$$
              A+f+(1+f+P_j)=1+A+P_j \pmod2.
$$
Here $A$ comes from passing earlier coefficient forms, $f$ from fiber integration and the last term from (4). This is just degree-one linearity over the base forms on suspended inputs. Consequently the differential on parameter forms is
$$
      d_s+Q(s)+ds\,C(s),
      \qquad \partial_s Q=Q C-C Q ,                                 \tag{7}
$$
where the equation is the $ds$ part of its square. Indeed $Q(ds\,x)=-ds\,Q(x)$ and the terms involving $\partial_s x$ cancel. The degree-zero coderivation $C$ has no unstable zero-energy unary part, and the constant diagonal operations have no $ds$ correction. These assertions follow directly from the constant family on precisely those terms. This establishes the form of the transport equation on the explicit chart families, whenever the integrations at each fixed scale and on finite compact scale intervals are defined as in the construction.
