module

public import Std

/-!
# Finite certificates for depth bounds at a loose Legendrian end

Given a signed expansion with a nonzero coefficient at order zero, the
obstruction theorem bounds the curvature order. Two independent gap tests
exclude a competing contribution by integer rounding. A grafting theorem
controls all finite input trees. We also compare the least coefficient in
a convolution, the sharp cost of signed paths, the projection of a unit
certificate to words omitting a generator, and two collar identities.

Rational orders and finite lists are explicit hypotheses. Disk counts,
the geometric meaning of the weights and the analytic construction of
virtual chains lie outside these statements. See the project README for
the correspondence with the mathematical arguments.
-/

@[expose] public section


namespace Immersed

namespace Depth
/-- Right-associated sum of coefficients whose rational order is zero. -/
def zeroCoeff {A : Type} [Zero A] [Add A] : List (Rat × A) → A
  | [] => 0
  | p :: ps => if p.1 = 0 then p.2 + zeroCoeff ps else zeroCoeff ps
theorem obstruction {K : Type} [Zero K] [Add K]
    {B v c : Rat} {terms : List (Rat × K)} (gap : B < c)
    (decomp : ∀ p ∈ terms, ∃ e V : Rat, -B ≤ e ∧ 0 ≤ V ∧
        (e + v + V ≤ p.1 ∨ e + c + V ≤ p.1))
    (endpoint : zeroCoeff terms ≠ 0) : v ≤ B := by sorry
end Depth

namespace Switch
/-- A term with rational order, natural monomial code and coefficient. -/
structure Mon (A : Type) where
  val : Rat
  code : Nat
  coeff : A
section Initial
variable {A : Type} [Zero A] [Mul A] [Add A]
/-- Increasing order with larger monomial code first at equal order. -/
def later (x y : Mon A) : Prop :=
  x.val < y.val ∨ (x.val = y.val ∧ y.code < x.code)
/-- Coefficient at a given order and code in one row of a finite product. -/
def row (e : Rat) (n : Nat) (x : Mon A) : List (Mon A) → A
  | [] => 0
  | y :: ys =>
    if x.val+y.val = e ∧ x.code+y.code = n
    then x.coeff*y.coeff + row e n x ys else row e n x ys
/-- Sum over rows of the coefficient at the specified order and code. -/
def conv (e : Rat) (n : Nat) (ys : List (Mon A)) : List (Mon A) → A
  | [] => 0
  | x :: xs => row e n x ys + conv e n ys xs
theorem leadingUnit (hz : ∀ a : A, a+0=a)
    {x y : Mon A} {xs ys : List (Mon A)} {B : Rat}
    (hx : ∀ a ∈ xs, later x a) (hy : ∀ b ∈ ys, later y b)
    (hp : x.coeff*y.coeff ≠ 0)
    (target : conv B 0 (y::ys) (x::xs) ≠ 0)
    (only : ∀ e ≤ B, ∀ n, conv e n (y::ys) (x::xs) ≠ 0 → e=B ∧ n=0) :
    x.val+y.val=B ∧ x.code=0 ∧ y.code=0 ∧
     (∀ a ∈ xs, x.val < a.val) ∧ (∀ b ∈ ys, y.val < b.val) := by sorry
end Initial
end Switch

namespace Actions
/-- One input with signed weight, nonnegative fee when covered, and grid index. -/
structure Letter where
  weight : Rat
  fee : Rat
  gridIndex : Int
/-- Total signed weight of the inputs. -/
def U (xs : List Letter) : Rat := (xs.map Letter.weight).sum
/-- Total fee of the inputs. -/
def C (xs : List Letter) : Rat := (xs.map Letter.fee).sum
/-- Each lattice value lies between the weight and the weight plus its fee. -/
def Covered (l : Rat) (xs : List Letter) : Prop :=
  ∀ a ∈ xs, a.weight ≤ l*a.gridIndex ∧ l*a.gridIndex ≤ a.weight + a.fee
/-- An interval with a proposed lattice index. -/
structure Cut where
  low : Rat
  high : Rat
  gridIndex : Int
/-- Sum of lower interval endpoints. -/
def lower (ts : List Cut) : Rat := (ts.map Cut.low).sum
/-- Sum of upper interval endpoints. -/
def upper (ts : List Cut) : Rat := (ts.map Cut.high).sum
/-- Every chosen lattice point belongs to its half-open interval. -/
def Banded (l : Rat) (ts : List Cut) : Prop :=
  ∀ a ∈ ts, a.low ≤ l*a.gridIndex ∧ l*a.gridIndex < a.high
theorem spectrumGap {l A y : Rat} {xs : List Letter} {ts : List Cut}
    (hl : 0 < l) (ha : A ≤ l) (hy : 0 < y)
    (hc : Covered l xs) (ht : Banded l ts) (hne : ts ≠ [])
    (hleft : upper ts ≤ U xs)
    (hright : U xs ≤ A + lower ts - (C xs + y)) : False := by sorry
theorem periodGap {l A E V y : Rat} {k : Int} {xs : List Letter}
    (hl : 0 < l) (ha : A ≤ l) (hy : 0 < y)
    (hc : Covered l xs) (hv : 0 < V) (hfee : C xs+y ≤ E)
    (h0 : E+V=A) (hq : E-A+U xs = l*k) : False := by sorry
end Actions

namespace Corners
/-- Closure of vertex area inequalities under ordered grafts along equal labels. -/
inductive DiskTree : Int → List Int → Int → Prop where
  | vertex (out : Int) (ins : List Int) (energy : Int)
      (area : out - ins.sum ≤ energy) : DiskTree out ins energy
  | graft {out x energy other : Int} {left right child : List Int}
      (mother : DiskTree out (left ++ (x :: right)) energy)
      (subtree : DiskTree x child other) :
        DiskTree out (left ++ child ++ right) (energy + other)
/-- Pointwise strict excess on lists of the same length. -/
inductive Exceeds : List Int → List Int → Prop where
  | nil : Exceeds [] []
  | cons {x v : Int} {xs vs : List Int} (hx : x < v) (tail : Exceeds xs vs) :
      Exceeds (x :: xs) (v :: vs)
theorem higherOrder {a e : Int} {xs vs : List Int} (t : DiskTree a xs e)
    (hne : xs ≠ []) (h : Exceeds xs vs) :
    a < e + vs.sum := by sorry
end Corners

namespace Filling
/-- Numbers of even and odd double points. -/
structure Count where
  even : Nat
  odd : Nat
deriving DecidableEq, Repr
/-- Signed difference of the two counts. -/
def Count.net (c : Count) : Int := (c.even : Int) - c.odd
/-- Total number of double points. -/
def Count.size (c : Count) : Nat := c.even + c.odd
/-- Componentwise sum of counts. -/
def Count.add (c d : Count) : Count := ⟨c.even + d.even, c.odd + d.odd⟩
/-- A forward first step followed by arbitrary forward or reverse steps. -/
inductive Path : Count → Prop
  | start : Path ⟨1, 0⟩
  | forward {e o} : Path ⟨e, o⟩ → Path ⟨e+1, o⟩
  | backward {e o} : Path ⟨e, o⟩ → Path ⟨e, o+1⟩
/-- An ordered list of paths, indexed by length and total counts. -/
inductive Paths : Nat → Count → Prop
  | nil : Paths 0 ⟨0,0⟩
  | cons {r c d} : Path c → Paths r d → Paths (r+1) (c.add d)
theorem paths_iff {r : Nat} (hr : r > 0) (e o : Nat) :
    Paths r ⟨e, o⟩ ↔ e ≥ r := by sorry
/-- Candidate minimizing count at prescribed number of paths and net value. -/
def optimal (r : Nat) (j : Int) : Count :=
  ⟨(max (r : Int) j).toNat, (max (r : Int) j - j).toNat⟩
theorem optimal_reachable {r : Nat} (hr : r > 0) (j : Int) :
    Paths r (optimal r j) ∧ (optimal r j).net = j := by sorry
theorem sharp {r : Nat} {j : Int} (c : Count) (forced : c.even ≥ r) (h : c.net = j) :
    (optimal r j).size ≤ c.size ∧
    (c.size = (optimal r j).size ↔ c = optimal r j) ∧
    c.size = (optimal r j).size + 2 * (c.even - (optimal r j).even) := by sorry
section Words
variable {X : Type} [DecidableEq X]
/-- Integer word polynomial represented by a finite list, allowing repetitions. -/
abbrev Poly (X : Type) := List (Int × List X)
/-- A scalar times a selected generator relation in a left and right word context. -/
structure Multiple (X : Type) where
  scale : Int
  left : List X
  gen : X
  right : List X
/-- Total integer coefficient of a given word. -/
def coeff (p : Poly X) (w : List X) : Int :=
  (p.map (fun t => if t.2 = w then t.1 else 0)).sum
/-- Apply the scalar and both word contexts to every term. -/
def pad (c : Multiple X) (p : Poly X) : Poly X :=
  p.map fun t => (c.scale * t.1, c.left ++ t.2 ++ c.right)
/-- Coefficient of one word in the sum of the specified multiples. -/
def certCoeff (d : X → Poly X) (cs : List (Multiple X)) (w : List X) : Int :=
  (cs.map fun c => coeff (pad c (d c.gen)) w).sum
/-- The sum of the multiples equals one coefficientwise on all words. -/
def UnitCert (d : X → Poly X) (cs : List (Multiple X)) : Prop :=
  ∀ w, certCoeff d cs w = if w = [] then 1 else 0
theorem signed_unit {d : X → Poly X} {cs : List (Multiple X)} (a : X)
    (hc : UnitCert d cs) (others : ∀ x, x ≠ a → coeff (d x) [] = 0) :
    coeff (d a) [] = 1 ∨ coeff (d a) [] = -1 := by sorry
theorem projected {d : X → Poly X} {cs : List (Multiple X)}
    (a : X) (hc : UnitCert d cs)
    (ho : ∀ x, x ≠ a → ∀ t ∈ d x, a ∈ t.2)
    (w : List X) (hw : a ∉ w) :
    certCoeff d (cs.filter fun c => decide (c.gen = a)) w =
      if w = [] then 1 else 0 := by sorry
end Words
end Filling
end Immersed

namespace Comparison
/-- Iteration of an endomorphism, starting with the identity. -/
def times {X : Type} (f : X → X) : Nat → X → X
  | 0, x => x
  | n+1, x => f (times f n x)
theorem matched {X Y : Type} (u : X → X) (v : Y → Y) (p : X → Y)
    (x0 : X) (y0 : Y) (comm : ∀ x, p (u x) = v (p x))
    (kernel : ∀ x, p x = y0 → u x = x0)
    (h : Nat) (nil : ∀ y, times v h y = y0) (x : X) :
    times u (h+1) x = x0 := by sorry
/-- Composition of two collar parameters by multiplying the complementary factors. -/
def advance (s h : Rat) := 1-(1-s)*(1-h)
theorem familyPath (xs : List Rat) (s : Rat) (cut : 1 ∈ xs) :
    xs.foldl advance s = 1 := by sorry
end Comparison
