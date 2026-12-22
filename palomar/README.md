# Finite certificates for depth at a loose Legendrian end

The [Challenge](Challenge.lean) asks for twelve statements. The [Solution](Solution.lean) proves them and 58 auxiliary or related results using Lean 4.36.0 and Std. Read the two modules separately. Their declaration names intentionally coincide.

The basic example is a finite expansion with a nonzero coefficient of order zero. Every summand has an order at least $e+v+V$ or $e+c+V$, where $e\ge-B$, $V\ge0$ and $c>B$. If $v>B$, every order would be positive. The endpoint gives a contradiction. In the [manuscript](../paper/main.pdf) a disk calculation supplies the expansion. Lean starts at the inequalities. It treats rational orders, and some combinatorial identities use integers.

## Compared statements

The namespace prefix for the first ten entries is `Immersed`.

| Declaration | Mathematical content and input |
|---|---|
| `Depth.obstruction` | The preceding coefficient argument gives $v\le B$. The input includes a nonzero sum over all order-zero terms. The coefficient operations are deliberately abstract. |
| `Switch.leadingUnit` | In two finite lists of monomials, take the least valuation and break ties by larger natural code first. Suppose the product of the two leaders is nonzero and the only nonzero convolution coefficient through $B$ is at $(B,0)$. Both leaders have code zero, their orders sum to $B$, and the remaining orders are strictly larger. Codes add under multiplication. |
| `Actions.spectrumGap` | Each input weight is rounded upward to a multiple of a positive step within its fee. Each of a nonempty list of cuts contains a grid point in a half-open interval. A sum of upper endpoints below or equal to the input sum is incompatible with the stated lower-endpoint budget, a positive excess and $A$ at most one step. |
| `Actions.periodGap` | With the same rounding of inputs, $E+V=A$ with $V>0$ and $E$ covering the fees plus a positive excess preclude $E-A+U$ from being a grid multiple when $A$ is at most one step. |
| `Corners.higherOrder` | A vertex satisfies the output-minus-input weight inequality. Grafting at a common label preserves it. For a nonempty input list and strictly larger corresponding orders, energy plus those orders strictly exceeds the output weight. |
| `Filling.paths_iff` | Each path starts with one even point and can then add either parity. For $r>0$, a list of $r$ paths realizes $(e,o)$ exactly when $e\ge r$. |
| `Filling.optimal_reachable` | For $r>0$ and net value $j$, the pair $(\max(r,j),\max(r,j)-j)$ is attainable and has net $j$. |
| `Filling.sharp` | Among counts with at least $r$ even points and net $j$, the displayed pair uniquely minimizes the total. Each excess even point costs two points in total. The inequality also holds at $r=0$ without asserting path realization there. |
| `Filling.signed_unit` | An integer unit certificate in the free word algebra forces the chosen relation's constant coefficient to be $1$ or $-1$ if every other constant coefficient vanishes. |
| `Filling.projected` | If every term of the other relations contains the chosen letter, discarding all their multiples preserves the certificate on every word omitting it. No existence of a certificate is assumed outside these implications. |
| `Comparison.matched` | Two iteration maps commute with a projection. If $h$ steps downstairs reach a distinguished point and one step on its fiber reaches the distinguished point upstairs, $h+1$ steps upstairs suffice. |
| `Comparison.familyPath` | Iterating $s\mapsto1-(1-s)(1-h)$ through any list containing $1$ ends at $1$, independently of the initial value. No smooth or geometric family is assumed. |

The finite arguments come from §§6–10 of the companion manuscript. The path and unit results isolate arithmetic and word identities from §10. The last two rows model a matched obstruction quotient and the collar formula in §7. Further lemmas test exponent changes and telescoping in Appendix B. They do not establish the infinite series theorem, the bar-complex criterion, or the existence or orientation of disk moduli.

## Provenance and checking

Haozun Huang directed the project. OpenAI Codex assisted with the mathematics, Lean source, packaging and testing. The [metadata](formalization.yaml) identifies the prior 39-proof development, the additional comparison proofs and the scope of review. Priority among existing formalizations is unknown. No independent peer review is claimed.

Run `lake build` here. Challenge contains one deliberate hole per selected declaration. Only Solution is used for the 70-name axiom check in `python -B verify.py --lean` at repository root. The permitted axioms are `propext`, `Quot.sound` and `Classical.choice`. On a host with bubblewrap, run `lake comparator --paranoid` in this directory. The [preflight](../PALOMAR_PREFLIGHT.md) records how the local comparison was performed.

The [repository licence](../LICENSE) is Apache-2.0.
