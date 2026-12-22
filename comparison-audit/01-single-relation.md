# Single-relation test over the truncated Novikov ring

The algebraic statement in §§1–5 only assumes two-sided ideal membership. It is independent of virtual chains. The application in §6 separates its geometric input.

## 1. Statement

Let $\mathcal O$ consist of complex Novikov sums with nonnegative real exponents, locally finite through every finite bound. Write $\mathcal O_L=\mathcal O/\{v>L\}$ for $0\le L<\infty$. All powers $T^r$ are central. Let $R_L=\mathcal O_L\langle X_1,\ldots,X_d\rangle$ be the free associative polynomial algebra, and let $(f)$ denote the two-sided ideal of one element. For $0\ne f\in R_L$, let $a$ be the least exponent occurring anywhere in $f$ and $P=[T^a]f\in\mathbb C\langle X\rangle$. No commutation or cyclic identification of the $X$ is made.

**Theorem.** Within $R_L$ there is the following dichotomy.
$$
 \begin{array}{ll}
 P\text{ is scalar}: & (f)=T^a R_L,\\
 P\text{ is nonconstant}: & (f)\cap\mathcal O_L=0 .
 \end{array}                                                       \tag{1}
$$
In particular $T^L\in(f)$ holds exactly in the first case. For $f=0$ the intersection is zero. If $d=0$ only the scalar case can occur for $f\ne0$.

The nonconstant case has a stronger form. If $P$ actually involves $X_i$, then
$$
       (f)\cap\mathcal O_L\langle X_j:j\ne i\rangle=0.              \tag{2}
$$
This is a filtered version of the single-relation Freiheitssatz. A field-level assertion of properness alone would not address annihilation of a scalar at the last surviving filtration level.

## 2. External algebra input

Use a unital associative algebra $D$ over $\mathbb C$ with scalar image central, having the following properties.

* It contains a free associative algebra on any finite number of letters over $\mathbb C$.
* Every generalized polynomial in one variable with coefficients in $D$ which is nonconstant **as a function on $D$** has a zero in $D$. Generalized monomials have the order $d_0 x d_1 x\cdots x d_j$ with the coefficients in the displayed positions.

These facts follow from [L. Makar-Limanov, Algebraically closed skew fields, J. Algebra 93 (1985), 117–135](https://doi.org/10.1016/0021-8693(85)90177-2). An explicit combined reference is [P. Kolesnikov, L. Makar-Limanov and I. Shestakov, SIGMA 10 (2014), 115, Definition 1 and the proof of Corollary 1, pp. 3–5](https://www.imath.kiev.ua/~sigma/2014/115/sigma14-115.pdf#page=3). Take the ground field there to be $\mathbb C$. Their associative example contains the Weyl algebra and its skew field of fractions. The free algebra embedding is used only for the initial specialization. One can also check the needed absence of polynomial identities on the Weyl algebra directly. On the span of $1,z,\ldots,z^{m-1}$, Lagrange polynomials in $z\,d/dz$ project to individual basis vectors, and multiplication or differentiation after such projection realizes each matrix unit up to a nonzero scalar. Every fixed nonzero free polynomial has a nonzero evaluation on some finite matrices by truncated left concatenation on words to its maximal degree. This also yields simultaneous nonvanishing for finitely many polynomials by a block sum. The use of the nonconstant-function condition avoids needing any claim about formal generalized identities on $D$.

## 3. A lifting lemma including singular initial roots

Use the auxiliary Hahn ring $\mathscr H$ of series with coefficients in $D$ and well-ordered support in $\mathbb R_{\ge0}$, with **central** $T$. Use $v(0)=+\infty$. A finite union of well-ordered supports is well ordered. The sum of two well-ordered supports is well ordered and has only finitely many representations of each exponent as a pair. Indeed a decreasing sequence of sums has a subsequence nondecreasing in the first entries, forcing strictly decreasing second entries. For infinitely many distinct pairs of the same sum take a strictly increasing subsequence in the first entries and obtain the same contradiction. The subsequence fact follows by taking successive tail minima, or passing to a constant subsequence. Finite products follow by induction. These facts justify multiplication and rebracketing. All coordinatewise statements below use finite sums at a fixed exponent. $\mathcal O_L$ embeds centrally in $\mathscr H/\{v>L\}$, since no exponent at or below $L$ is killed. The auxiliary ring can have infinitely many terms below $L$. It is used only as a target for testing a proposed equality.

**Lifting lemma.** Let $F$ be a finite generalized polynomial over $\mathscr H$ in one variable. Suppose its reduction at exponent zero is nonconstant as a function on $D$. Then $F(x)=0$ for some $x\in\mathscr H$.

**Coefficient functions.** For a tentative $x\in\mathscr H$ expand at $x$ by inserting an increment $b$ in all subsets of the variable positions, preserving order. For $b\in D$ write
$$
     F(x+b)=F(x)+\sum_{j=1}^m\sum_r T^r P^x_{j,r}(b).
$$
Here $j$ counts increment positions. Each $P^x_{j,r}$ is a homogeneous polynomial function over the central complex scalars of degree $j$. Each family of possible exponents is contained in a finite union of finite sums of the coefficient supports and the support of $x$, hence is well ordered. Regard a zero **function** as zero. This is valid even for series increments. In fact, if $P(b)=0$ on $D$, substitute $\sum_{\ell=1}^j t_\ell b_\ell$ with central complex $t_\ell$. The coefficient of $t_1\cdots t_j$ vanishes for all $b_\ell\in D$. It is the sum over all permutations of the polarized expression. Thus the symmetric $j$-linear polarization is zero by characteristic zero. Evaluating the original diagonal polynomial on a Hahn sum gives the same answer as evaluating its symmetric polarization on the repeated Hahn sum, by finite coefficientwise expansion. In particular a zero function cannot introduce an earlier mixed contribution. This is important when $D$ is noncommutative.

Let $\nu_j(x)$ be the least $r$ with $P^x_{j,r}$ a nonzero function, or $+\infty$ if none. At least one $j\ge1$ has $\nu_j=0$ because translating the reduction of $F$ by the constant coefficient of $x$ leaves it nonconstant. If $F(x)\ne0$ put
$$
 u=v(F(x)),\qquad
 \lambda=\max_{j:\nu_j<\infty}\frac{u-\nu_j}{j}\ \ge 0 .
$$
This maximum is finite and attained. For every $b\in\mathscr H$ the series $F(x+T^\lambda b)$ has no term below $u$. At exponent $u$ its coefficient is
$$
 G(b_0)=[T^u]F(x)
       +\sum_{\nu_j+j\lambda=u} P^x_{j,\nu_j}(b_0),                 \tag{3}
$$
where $b_0$ denotes the exponent-zero coefficient. Indeed every insertion of a positive-exponent part raises the exponent in a contributing polarized term. Distinct homogeneous degrees cannot cancel as functions over the infinite central field, as is seen by scaling $b_0$ by a complex number. Thus $G$ is nonconstant. Choose a zero $c\in D$ by §2. It is nonzero since $G(0)\ne0$.

**Strict progress including after a limit.** For every
$$
              z=x+T^\lambda c+\eta,\qquad v(\eta)>\lambda,
$$
one has $v(F(z))>u$. Moreover $F(z+T^\lambda b)$ for $b\in D$ has no coefficients below $u$ and at $u$ has the nonconstant function $G(c+b)$. Re-expand at $z$ and separate homogeneous degrees by central scaling. Some $j\ge1$ therefore satisfies $\nu_j(z)+j\lambda=u$. If $F(z)\ne0$, the next radius exponent at $z$ is at least
$$
              \lambda+\frac{v(F(z))-u}{j}>\lambda .                 \tag{4}
$$
This is the assertion needed at a limit ordinal too. Mere strict growth of residual valuations would not rule out a finite accumulation point.

**Existence.** Start at zero. At a successor step add just $T^\lambda c$ unless a root has been reached. At a countable limit ordinal take the series of all previous corrections. Its support is a strictly increasing ordinal list, hence well ordered. For each previous stage the tail after that stage is either empty or has a least exponent strictly greater than that stage's $\lambda$. Formula (4) applies separately to every previous stage and shows that the next exponent, if needed, exceeds all the earlier ones. This constructs a root before the first uncountable ordinal. Otherwise the exponents would be a strictly increasing sequence of reals indexed by all countable ordinals. Choosing a rational strictly between each exponent and its successor would inject an uncountable set into $\mathbb Q$. This proves the lemma. No simple-root hypothesis, discreteness of the exponents, or convergence of a series in the ordinary locally finite Novikov ring was used.

## 4. Proof of (1) and (2)

Write $f=T^a F$ by subtracting $a$ from the exponents in its finite representative. Use this equality inside the truncated ring, without inverting $T$. If $P$ is a nonzero scalar, $F=P(1+N)$ with $N$ of strictly positive valuation or zero. In the former case the minimum positive exponent gives $N^k=0$ for $k$ sufficiently large. The finite geometric inverse is two-sided. This proves the first case.

Suppose $P$ involves $X_i$. Let $g\ne0$ in the subalgebra omitting $X_i$, and write $Q$ for the initial polynomial of $g$. The free polynomial $P-P|_{X_i=0}$ is nonzero. Choose constants $d_j\in D$ such that this difference and $Q$ evaluate nontrivially at the same tuple, using §2. Fix the $d_j$ for $j\ne i$. The reduction of $F$ in the remaining variable is nonconstant, as its values at $d_i$ and at zero are different. The lifting lemma gives a root for that variable with all exponents nonnegative. Evaluation in $\mathscr H/\{v>L\}$ now annihilates $f$ and hence its full two-sided ideal, while $g$ has its original initial exponent at most $L$ and nonzero initial coefficient $Q(d)$. This proves (2), and in particular the second case of (1). It includes $a=L$ and $L=0$.

## 5. Stress tests and limits

* The constant term of the initial polynomial need not vanish. Neither commutative specialization nor finite matrix evaluations alone can handle $1-[X,Y]$ in characteristic zero, since the matrix trace of a commutator is zero. The skew-field input handles it.
* A repeated initial word can have arbitrary borders. For instance $P=XYXY-YXYX$ has zero commutative image and both displayed words have borders. The replacement by an unbordered word argument from R6 need not apply. Formula (1) excludes even $T^a(P+T^\delta)$ for $\delta>0$ and $a+\delta\le L$ from generating $T^L$.
* The assertion does not hold for several relations considered separately. The two relations $X$ and $X-T^L$ have difference $T^L$. The proof uses one generalized polynomial equation. No common-root claim for a system is implicit.
* Strict truncation is essential. Quotienting by $v\ge L$ would kill the scalar being tested.

## 6. Consequence for a single degree-two output

Assume the ordered two-sided certificate of R6 through $B$, with the action and charge bounds audited in the companion file. Let $y$ be the unique degree-two switch. For every ordered word $v$ in degree-one switches the only possible exponent of its coefficient in $f$ is $A-U(v)$, $A=w(y)$. By (1) the lowest nonzero exponent of $f$ has scalar initial polynomial. The empty word has only exponent $A$, so this lowest exponent equals $A\le B$ and its coefficient is nonzero. The ordinary charge bound gives $A\ge\beta>0$. For any nonempty word with $U(v)\ge0$, its allowed exponent is $\le A$. Negative exponents have zero coefficient by nonnegative filtration, and every exponent in $[0,A]$ is included in the truncation. Hence
$$
            [X_v] f=0\qquad(v\ne\emptyset,\ U(v)\ge0).              \tag{5}
$$
No condition on $\min\alpha_j$, maximum word length, sign of individual letter weights, or pattern of repeated subwords occurs. This is vanishing for an ordered input sequence after summing the contributions to its Taylor coefficient. It does not assert vanishing for an individual geometric disk.

Conversely a nonzero scalar leading layer at $A\le B$ already implies ordinary two-sided membership by the first case of (1). With the given ordinary bounds the empty context also meets the weak cost restriction, as shown in 06 §5. The chain-level source of ordered membership is a separate issue from (1).
