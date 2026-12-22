# Ordered identities, quantitative tests and a shifted obstruction

## 1. Inputs and separation of statements

Take the exact inner problem with the hypotheses on sectors of 02 and $H^1(F;\mathbb C)=H^2(F;\mathbb C)=0$. On the transferred complex the degree-one and degree-two bases consist only of point switches, denoted $x_j$ and $y_i$ respectively. Put $A_i=w(y_i)$ and $U(a)=\sum_{j\in a}w(x_j)$ with repetition and $U(\varnothing)=0$. The symbols $X_a$ are words in the free associative algebra. Taylor coefficients always retain the input order. In suspended degrees the letters $x_j$ have degree zero, the $y_i$ degree one.

For the geometric implication take the wordwise Stokes calculation of R2, R4 and R5 on the selected system, or that of 04 on a recognized system. One may include a comparison as in 05, retaining the action, gap and signed charge hypotheses. The action convention for an ordinary vertex is output minus inputs. For a scalar graph the exponent is minus its input weight sum. A term contributing to that scalar has one graph vertex of exponent $e_{\rm gr}>-B$ and nonnegative ordinary vertices, with $B>0$ the strict forcing budget. Non-strict estimates suffice except where specified. We require the action and charge bounds on every retained term, including those of comparisons, not merely algebraic compatibility on positive substitutions.

Here are the different conclusions.

* From **only** the ordered truncated ideal inclusion in R6, 01 proves single-output ordered vanishing for $U\ge0$, including every bordered word.
* The marked-slot identities through the single cut in §3 give both that inclusion and a stronger finite linear test.
* The marked-slot identities on arbitrarily large finite word sets give the **shifted bound** of §5. No single coherent all-order functional and no specialization of a zero-valuation tensor exponential are needed. Applying §5 directly to an arbitrary truncated ideal witness would be an error.

## 2. Marked slots, actions and charges

Use 05 §2 for the transferred operations $Q_H$ with inclusion $I$ and let $J$ be $I$ followed by the ordinary comparison into the graph calculation, or just $I$ there. Then $QJ=JQ_H$ and $\varepsilon J=\varepsilon$ for the empty projection. For a pure word $t$ of switches $x$, every nonempty output tensor of $J$ consists of elements of unsuspended degree one. This holds even for the outputs of empty blocks. For a word with one $y_i$, one output has degree two and every other output has degree one. Both degrees pull back to zero at the marked point. Thus the required part of $J$ lands in the reduced tensor space of R5 even when the full map has no reduction property.

Use the scalar functional $H$ with $HQ=\varepsilon$ there through the indicated cut. This equation on words uses contact with the ordinary operation separately at each marked slot **before** any symmetrization, as checked by the two exponents in 03 §4 and the last test in R2. Pairing a diagonal input $b$ repeated in all slots and varying a commuting coefficient of $b$ would in general recover only anagram sums. For example the two-word functional taking values $1,-1$ on $XY,YX$ and zero elsewhere vanishes on every $b^{\otimes 2}$ for $b$ in the commuting span of $X,Y$.

Put $W=HJ$ and write the ordered $y_i$ coefficient on $a$ as $a_{i,a}T^{A_i-U(a)}$. The coderivation acts in every slot with the suspended prefix sign, which here is $+1$. A pure subword has total suspended degree zero, so its Taylor image has unsuspended degree two, exhausted by the $y_i$. We obtain
$$
 \mathbf 1_{t=\varnothing}
  = \sum_{t=uav}\sum_i W(x_u,y_i,x_v)\, a_{i,a}T^{A_i-U(a)} .         \tag{12}
$$
The notation lists consecutive blocks, including an empty middle block at each of the $|t|+1$ gaps. Repetitions of the same letter do not identify gaps. The formula is the identity $HQJ=HJQ_H$ on $t$ at the matching exponent. It holds for the empty word too. Its right side has only exponent $-U(t)$, including when that exponent is negative. No division inside a truncated nonnegative coefficient ring has occurred.

For each signed charge $\ell$ on switches, put $\ell(a)=\sum_{j\in a}\ell(x_j)$. Use charges with opposite values on opposite orders and zero on the diagonal. The absolute output-minus-input charge on an ordinary vertex is bounded by its area. The absolute sum on the graph is bounded by $e_{\rm gr}+2B$ by the vertical half-energy estimate. For the tube charges, choose disjoint small balls on the source around one preimage at each crossing and bumps equal to one near that preimage. Their derivatives are supported on embedded annuli isolated from other sheets. Tubular projection and a cutoff extend each derivative to an ambient one-form with the same pullback and support near the annulus. Take the finitely many neighborhoods and their copies disjoint. Scale so the exterior derivatives have comass at most one. Arbitrary simultaneous choices of signs then satisfy the same bound. Integration of the derivative on lifted arcs telescopes to the prescribed jumps, and Stokes bounds it by the area on holomorphic components or the indicated half-energy on the framed component. The bounds are used on the true support labels. An opposite order of one of these selected degree-one or degree-two switches cannot also be selected since their degrees would sum to $n\ge6$. Thus one may independently charge the $x_j$ positively by $\alpha_j>0$ and choose either sign of the cost $\beta_i>0$ on the $y_i$. Write $q(a)=\sum_{j\in a}\alpha_j$.

At any internal edge the same sector occurs as an output and as an input. The ordinary signs in charge and action therefore cancel there, even across a chain homotopy, which is sectorwise. Reversal of a comparison path does not reverse the action of a Taylor operation. It is a sum of the same types of positive-complexity trees. Consequently with $S=A_i+U(u)+U(v)$ the necessary bounds are
$$
 \begin{split}
 a_{i,a}\ne0 &\ \Longrightarrow\ E=A_i-U(a)\ge q(a)+\beta_i,\\
 W(x_u,y_i,x_v)&=b_{i,u,v}T^{-S},\\
 b_{i,u,v}\ne0 &\ \Longrightarrow\ S<B,\qquad
                   q(u)+q(v)+\beta_i\le 2B-S .                       \tag{13}
 \end{split}
$$
In the first line charge $y_i$ negatively as output. In the last line it is a free input, charged positively. These are two uses of the universal signed bounds, not a change of sign on a matched edge. For the original weak form use $S\le B$. If there is no $y_i$, (12) already contradicts the empty word. With one $y$ the empty word gives $b_{\varnothing,\varnothing} a_\varnothing=1$ and $\beta\le A<B$ in the strict case.

## 3. A common cut and an exact linear test

First use the weak version. Work in $\mathcal O_B=\mathcal O/\{v>B\}$ and set
$$
             f_i=\sum_{0\le A_i-U(a)\le B}
                    a_{i,a}T^{A_i-U(a)}X_a.
$$
Multiply (12) by $T^B$. A multiplier with $S<0$ cannot contribute, since the ordinary exponent is nonnegative. The remaining multipliers have nonnegative exponent $B-S$. Thus
$$
            T^B=\sum_{i,u,v} b_{i,u,v}T^{B-S}X_u f_i X_v .            \tag{14}
$$
Only the columns
$$
                  0\le S\le B,\qquad q(u)+q(v)+\beta_i+S\le 2B       \tag{15}
$$
are needed. Use $S<B$ if the strict input is available. The scalar survives the truncation, including on the last level. The bounds make both the columns and the terms of the polynomials finite. For $t=uav$ the total exponent is $B-U(t)$. Necessarily
$$
             0\le U(t)\le B,\qquad q(t)+2\beta_i+U(t)\le2B .         \tag{16}
$$
Indeed add the two charge bounds and use $E=S-U(t)$. Use all rows $t$ with $0\le U(t)\le B$ and $q(t)+U(t)\le2B$, including the empty row.

Here is a cut before any choice of a member. Put $N=\lfloor 2B/\min_j\alpha_j\rfloor$ or zero with no letters. All needed rows and ordinary words have length at most $N$, and contexts with one $y_i$ have at most $N+1$ inputs. In a surviving product of (12) all ordinary pieces together have area at most $B$, since $e_{\rm gr}\ge-B$ and $-U(t)\le0$. The analogous bound for $W$ itself uses $S\ge0$. Graph complexity for the scalar on $t$ at exponent $-U(t)$ is $|t|+2\lfloor (B-U(t))/g\rfloor$. For the context it is $|u|+1+|v|+2\lfloor (B-S)/g\rfloor$. By the floor and arity calculation in 04–05 a cut
$$
                        N+2+2\lfloor B/g\rfloor
$$
bounds these and all their subtrees. In particular every term at the coefficient being compared is computed, including the two possible sides of a morphism identity and the extra input created by a nullary. A single common sufficiently small member works. This avoids choosing $b_{i,u,v}$ separately for different rows.

An explicit finite matrix has rows as above and columns (15). The entry in row $t$ and column $(i,u,v)$ is $a_{i,a}$ if $t=uav$ for disjoint prefix and suffix with $0\le A_i-U(a)\le B$, and zero otherwise. For a fixed column the middle word, when present, is unique. Every nonzero surviving product occurs in these rows by (16). Comparing the single power $T^{B-U(t)}$ in each row proves that solvability with right side the empty row vector is **equivalent to (14) with (15)**. Zero rows away from the empty row may be dropped. The dual obstruction is a row functional vanishing on every column but nonzero at the empty row, by finite linear algebra. Neither failure of a restricted column test nor success of a membership test alone classifies actual disks.

## 4. Attempt to break the old leading-word proof

The original unbordered reduction survives the following checks. Factoring the least exponent $a$ is the coefficient-module identification from exponents $[a,B]$ to $[0,B-a]$. It is not cancellation of a unit. After normalizing the largest word $w$ in the initial polynomial, substitute $w\mapsto w-F$. At unchanged exponent the two-sided well order decreases strictly. At higher exponent the integer part of the remaining budget divided by the least positive increment decreases. If no increment is present use just the word order. Truncated polynomials have finite supports, so finitely branching recursion terminates. Distinct occurrences of an unbordered word are disjoint. Replacing both occurrences in either order yields the identical expansion including the same discarded terms. Induction gives well-defined linear normal forms annihilating every two-sided multiple and fixing the last-level scalar. With a border this proof fails already on $X^3$ for $X^2-Y$, by the distinct irreducibles $YX,XY$.

The old short-word deduction also survives. For the one-output certificate the abelianized initial part must be scalar by the domain property of the polynomial ring over $\mathbb C$ before truncating the initial product. Thus every nonconstant highest ordered layer under consideration has zero anagram sums. At length at most three a nonzero multiplicity class with zero sum has at least two words. Either all letters are distinct or the class is $xxz,xzx,zxx$. In the latter case one of the two outside words occurs and can be made lexicographically first in descending order by prioritizing $x$ or $z$. Comparing length and then multiplicities before this last lexicographic step gives a two-sided well order. The argument cannot remove all borders, since $XYXY-YXYX$ has only bordered words. No diamond-lemma conclusion has been used in 01. Its independent proof handles the repeated-word case directly.

## 5. Shifting the filtration gives negative-weight vanishing

**Theorem.** Suppose there is just one $y$. Assume (12) and the signed bounds of §2 for every finite set of words with one simultaneous calculation for that set and the fixed transferred coefficients on it. For any allowed signed charge $\ell$, every nonempty ordered word with nonzero coefficient satisfies
$$
                           U(a)+\ell(a)\le 0.                         \tag{17}
$$
In particular $U(a)\le-q(a)<0$ for the simultaneous positive tube costs. Equivalently a necessary condition is $-U(a)\ge\sup_\ell\ell(a)$ over any family of charges for which these signed estimates hold. The proof works separately for each charge. It needs no maximizer, and makes no assertion that this supremum is a geometric filling area.

**Proof.** Fix $\delta>0$ and use the modified weights
$$
 \widehat w_j=w(x_j)+\ell(x_j)-\delta,\qquad
 \widehat A=A+\ell(y),\quad
 \widehat U(a)=U(a)+\ell(a)-\delta|a| .
$$
For any contributing ordinary coefficient, put $\widehat E=\widehat A-\widehat U(a)$. The signed bound $|\ell(y)-\ell(a)|\le E$ gives $\widehat E\ge\delta |a|$. For a contributing marked context put $\widehat S=\widehat A+\widehat U(u)+\widehat U(v)$. The signed bound $|\ell(y)+\ell(u)+\ell(v)|\le 2B-S$ gives
$$
                 2B-\widehat S\ \ge\ \delta (|u|+|v|).
$$
Thus the modified ordinary exponents and modified multiplier exponents are nonnegative. Through $2B$ their word lengths are bounded. We are assigning new powers to complex **coefficients**, not substituting negative powers for variables in the old truncated algebra.

Use the one-output polynomial
$$
               \widehat f=\sum_{0\le\widehat E\le 2B}
                              a_a T^{\widehat E}X_a
                    \quad\text{over }\mathcal O_{2B}.
$$
Use the same context scalars as in (12) with multiplier $T^{2B-\widehat S}$ when $0\le\widehat S\le2B$. Every product in a given row has common exponent $2B-\widehat U(t)$. Each surviving row has $|t|\le M=\lfloor 2B/\delta\rfloor$, by adding the two bounds. For those rows, (12) at the original exponent says that the sum of the complex coefficients is the empty-word indicator. If the modified row exponent belongs to $[0,2B]$, no nonzero term from that identity is omitted because each of its two modified exponents is nonnegative. A row above $2B$ contributes nothing, and there is no term of negative modified exponent. Hence
$$
           T^{2B}=\sum b_{u,v} T^{2B-\widehat S} X_u\widehat f X_v
                   \quad \text{in }R_{2B}.                          \tag{18}
$$

For the finite geometric version one can take $D=B+|A|+M\max_j|w(x_j)|$ with the maximum zero for an empty alphabet. All ordinary terms retained in $\widehat f$ have original energy at most $D$. A context with at most $M$ other letters has original total ordinary area at most $B-S\le D$ when it contributes. The full scalar on such a row has total ordinary area at most $B-U(t)\le D$. Its graph complexity and those of the marked contexts are bounded by $M+2+2\lfloor D/g\rfloor$ using the same original energies, so this larger cut suffices before doing the relabeling. For rows whose original total exponent is below $-B$ no term can occur. This check is required because exponents thrown away in (14) may be needed in (18).

By 01, $\widehat f$ has nonzero scalar initial polynomial. Its only possible scalar has exponent $\widehat A$, hence $0\le\widehat A\le 2B$. A nonempty word with $\widehat U(a)\ge0$ would occur at or before this layer if nonzero. Thus its coefficient is zero. If $U(a)+\ell(a)>0$, choose $0<\delta<(U(a)+\ell(a))/|a|$ to get a contradiction. This proves (17). It uses no uniformity as $\delta$ tends to zero.

**Sharpness of this inference.** The following data are formal examples, not claimed as disk counts.

1. Let $B=3,A=2,\alpha=1,\beta=1/2,w(X)=-1$. Take $f=T^2-T^3X$. Use $W(X^r,y)=T^{-2+r}$ for $r\ge0$ and zero for other contexts. On $X^r$ the empty insertion and the insertion of $X$ cancel for $r\ge1$, and the empty word contributes one. All of (13) holds for these terms, including $S=2-r<3$ and $r+1/2\le 6-S$. This satisfies the signed inequalities for all choices of signs at the displayed costs. It realizes $U(X)+q(X)=0$. Thus (17) cannot be made strict on the basis of those inequalities alone.
2. Keep $B,A,\alpha,\beta$ and take $w(X)=-1/4$, $f=T^2-T^{9/4}X$. Its scalar initial part passes ordinary two-sided membership. It even passes (14)–(15) with the one multiplier $T^{B-A}$, because the nonconstant term is above $B$ after multiplication. Yet (17) rules it out. Directly let $c_r$ be the sum of the context coefficients with $|u|+|v|=r$. In **untruncated** (12) at the matching exponents, the rows from $r=0$ to $r=5$ force $c_0=1$ and $c_r=c_{r-1}$ for $1\le r\le5$. At $r=5$ every such context fails (13), since $5+1/2+2-5/4=25/4>6$. In the original truncation all rows with $r>0$ disappear, so the contradiction genuinely uses more than (14).

For one output obeying the ordinary bounds, a scalar initial polynomial at $A\le B$ always passes (14)–(15) in the weak version. The witness is $a_\varnothing^{-1}T^{B-A}$ with both outside words empty. Its cost is allowed since $\beta+A\le2A\le2B$. The strict version requires $A<B$. This also explains why improving the general ideal test alone cannot yield the negative range of (17).

## 6. Limits of an attempted extension

With multiple outputs no separate scalar leading condition follows. For an example with exact weights, take $A_1=A_2=2,w(X)=1$, $f_1=TX,f_2=TX+T^2$, $B=3$ and $\alpha=\beta_1=\beta_2=1/4$. The two empty contexts with opposite signs give the certificate. In (12) take $W(y_1)=-T^{-2},W(y_2)=T^{-2}$ and zero elsewhere. All the indicated signed bounds hold. Each initial polynomial is nonconstant. This does not contradict 01, which concerns a single relation.

## 7. Which cohomology vanishing is actually needed?

The hypotheses of §1 match R6. The preceding argument gives the following two relaxations under the same geometric and transfer inputs. They concern the ordered Taylor coefficients, not a description of all positive-valuation Maurer–Cartan elements by point variables.

**Arbitrary first cohomology.** Retain $H^2(F;\mathbb C)=0$ and the unique degree-two point output. Allow a basis of $H^1(F;\mathbb C)$ as additional letters $Z$ in the input alphabet, with $w(Z)=\ell(Z)=q(Z)=0$. Then (17) holds on all these mixed words. In particular, every word containing at least one point letter and having $U\ge0$ vanishes in that output, with any number and order of the diagonal letters. On the pure point alphabet the original certificate (14)–(15) works even for multiple point outputs.

To check this, the only input-degree property used in (12) is suspended degree zero. Every block of $J$ still has the same degree, even if it has no point inputs. Its output is still in the reduced space. A pure block of $Q_H$ still has degree-two output, and the vanishing of $H^2$ exhausts these by switches. The sectorwise contraction of 05 has no constraint on $H^1$. Charge and action on a diagonal letter are zero, so the two signed estimates still hold. For (14) restrict to words in the point letters before bounding their length. For mixed words do **not** use $2B/\min\alpha$ with zero costs. Apply §5 directly to (12), using the shift $-\delta$ on every new letter too. The modified ordinary and context estimates still include the full word lengths, including all diagonal letters. Finiteness is exactly as in §5. This proves both assertions.

In particular this argument does not force pure diagonal words to vanish. For $Z$ alone the formal data $f=T^A(1-Z)$ and $W(Z^r,y)=T^{-A}$ for $r\ge0$, zero at other contexts, satisfy every matching identity, with for instance $B=3,A=2,\beta=1/2$. On $Z^r$, $r>0$, the two allowed middle blocks cancel. The original unshifted context sum is infinite at fixed exponent, and (17) holds with equality. This is a test of the inference from the displayed equations alone.

**No cohomology vanishing on a smaller alphabet.** Retain a unique degree-two **point** output $y$, but impose no condition on $H^1,H^2$. Fix a single simultaneous tube choice and restrict to the alphabet of degree-one point switches with $w(x_j)+\alpha_j>0$. Every nonempty ordered word in this alphabet has zero coefficient in the $y$ output. The empty coefficient is nonzero with $\beta\le A<B$ under strict forcing.

Indeed a degree-two diagonal output on a nonempty subword $a$ would require $E=-U(a)\ge q(a)$, contradicting $U(a)+q(a)>0$. An empty diagonal output would have weight zero and hence energy zero. It cannot occur because every transferred nullary tree contains an original positive-energy nullary vertex. Consequently for every consecutive subword, including every possible empty block, $Q_H$ has only the point output under consideration. The restricted version of (12) follows without any projection away from a nonzero curvature term. All its subwords remain in the alphabet. Apply §5 with the chosen charge and use the empty identity in §2. A word involving both an allowed letter and an excluded one need not satisfy this subword argument, even if its **total** adjusted weight is positive. We make no such extension without eliminating the extra diagonal outputs.
