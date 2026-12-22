module

public import Std

@[expose] public section

/-!
Finite checks for the paper on quantitative obstruction depth.
Orders are rational or integer test values. The incoming term inequalities,
geometric counts, algebraic certificates and chart constructions are external.
The code checks consequences of their explicitly stated finite hypotheses.
-/

namespace Immersed

namespace Depth

def zeroCoeff {A : Type} [Zero A] [Add A] : List (Rat × A) → A
  | [] => 0
  | p :: ps => if p.1 = 0 then p.2 + zeroCoeff ps else zeroCoeff ps

theorem noConstant {A : Type} [Zero A] [Add A] {xs : List (Rat × A)}
    (hx : ∀ p ∈ xs, 0 < p.1) : zeroCoeff xs = 0 := by
  induction xs with
  | nil => rfl
  | cons p ps ih =>
    have hh : 0 < p.1 := hx p (by simp)
    have hn : p.1 ≠ 0 := by grind
    have hs := ih (fun q hq => hx q (by simp [hq]))
    simp only [zeroCoeff, hn, ite_false]
    exact hs

/-- Conflicting terms can be kept separate until the last coefficient sum.
No order can reach zero if the curvature and every escape exceed the budget. -/
theorem obstruction {K : Type} [Zero K] [Add K]
    {B v c : Rat} {terms : List (Rat × K)} (gap : B < c)
    (decomp : ∀ p ∈ terms, ∃ e V : Rat, -B ≤ e ∧ 0 ≤ V ∧
        (e + v + V ≤ p.1 ∨ e + c + V ≤ p.1))
    (endpoint : zeroCoeff terms ≠ 0) : v ≤ B := by
  apply Classical.byContradiction
  intro hv
  apply endpoint
  apply noConstant
  intro p hp
  obtain ⟨e,V,he,hV,hp'⟩ := decomp p hp
  grind

theorem energyBudget {hol anti B : Rat} (hh : 0 ≤ hol) (ha : anti ≤ B) :
    -B ≤ hol - anti ∧ hol + anti ≤ (hol - anti) + 2*B := by grind

theorem seamSign (a : Int) : (-1) * ((-1) * a) = a := by omega

theorem threshold {A V U E : Rat}
    (energy : A - U ≤ E) (inserted : U < V) : A < E + V := by grind

theorem uniformGap {rho R K tau : Rat}
    (h : (K + tau)*rho^2 < tau*R^2) :
    K*rho^2 < (R^2-rho^2)*tau := by grind

end Depth

namespace Switch

/-- The order of a nonconstant coefficient includes its signed input weight. -/
theorem netNegative {A delta E U : Rat} {n : Nat}
    (stokes : E = A - U)
    (initial : A < E - delta * (n : Rat)) :
    U < -(delta * (n : Rat)) := by grind

/- For a fixed finite product, code the input monomial in radix L, larger
than every exponent occurring in either factor or in their product. Code
addition then agrees with multiplication of monomials. At the smallest
order choose the largest code. The argument uses no coefficients beyond
the allowed cut. -/

structure Mon (A : Type) where
  val : Rat
  code : Nat
  coeff : A

section Initial
variable {A : Type} [Zero A] [Mul A] [Add A]

def later (x y : Mon A) : Prop :=
  x.val < y.val ∨ (x.val = y.val ∧ y.code < x.code)

def row (e : Rat) (n : Nat) (x : Mon A) : List (Mon A) → A
  | [] => 0
  | y :: ys =>
    if x.val+y.val = e ∧ x.code+y.code = n
    then x.coeff*y.coeff + row e n x ys else row e n x ys

def conv (e : Rat) (n : Nat) (ys : List (Mon A)) : List (Mon A) → A
  | [] => 0
  | x :: xs => row e n x ys + conv e n ys xs

theorem emptyRow {x : Mon A} {ys : List (Mon A)} {e : Rat} {n : Nat}
    (miss : ∀ y ∈ ys, ¬(x.val+y.val=e ∧ x.code+y.code=n)) :
    row e n x ys = 0 := by
  induction ys with
  | nil => rfl
  | cons y ys ih =>
    rw [row, ite_eq_right (miss y (by simp))]
    exact ih (fun a ha => miss a (by simp [ha]))

theorem emptyConv (hz : ∀ a : A, a+0=a) {xs ys : List (Mon A)}
    {e : Rat} {n : Nat}
    (miss : ∀ x ∈ xs, ∀ y ∈ ys, ¬(x.val+y.val=e ∧ x.code+y.code=n)) :
    conv e n ys xs = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have h := emptyRow (miss x (by simp))
    rw [conv, h, ih (fun a ha => miss a (by simp [ha])), hz]

theorem leadingPair (hz : ∀ a : A, a+0=a) {x y : Mon A} {xs ys : List (Mon A)}
    (hx : ∀ a ∈ xs, later x a) (hy : ∀ b ∈ ys, later y b) :
    conv (x.val+y.val) (x.code+y.code) (y::ys) (x::xs) = x.coeff*y.coeff := by
  have h₁ : row (x.val+y.val) (x.code+y.code) x ys = 0 := by
    apply emptyRow
    intro b hb
    have h := hy b hb
    unfold later at h
    grind
  have h₂ : conv (x.val+y.val) (x.code+y.code) (y::ys) xs = 0 := by
    apply emptyConv hz
    intro a ha b hb
    have h := hx a ha
    unfold later at h
    rcases List.mem_cons.mp hb with rfl | hb'
    · grind
    · have hh := hy b hb'
      unfold later at hh
      grind
  rw [conv, h₂, hz, row, ite_eq_left ⟨rfl,rfl⟩, h₁, hz]

/-- If the truncated product has only a nonzero scalar monomial at B,
both least-order parts are constant. Nonzero codes are nonconstant. -/
theorem leadingUnit (hz : ∀ a : A, a+0=a)
    {x y : Mon A} {xs ys : List (Mon A)} {B : Rat}
    (hx : ∀ a ∈ xs, later x a) (hy : ∀ b ∈ ys, later y b)
    (hp : x.coeff*y.coeff ≠ 0)
    (target : conv B 0 (y::ys) (x::xs) ≠ 0)
    (only : ∀ e ≤ B, ∀ n, conv e n (y::ys) (x::xs) ≠ 0 → e=B ∧ n=0) :
    x.val+y.val=B ∧ x.code=0 ∧ y.code=0 ∧
     (∀ a ∈ xs, x.val < a.val) ∧ (∀ b ∈ ys, y.val < b.val) := by
  have bound : x.val+y.val ≤ B := by
    apply Classical.byContradiction
    intro h
    apply target
    apply emptyConv hz
    intro a ha b hb
    have ax : x.val ≤ a.val := by
      rcases List.mem_cons.mp ha with rfl | h'
      · grind
      · have hh := hx a h'
        unfold later at hh
        grind
    have by' : y.val ≤ b.val := by
      rcases List.mem_cons.mp hb with rfl | h'
      · grind
      · have hh := hy b h'
        unfold later at hh
        grind
    grind
  have h := only _ bound (x.code+y.code) (by rw [leadingPair hz hx hy]; exact hp)
  obtain ⟨h₁,h₂⟩ := h
  refine ⟨h₁,by omega,by omega,?_,?_⟩
  · intro a ha
    rcases hx a ha with hh | ⟨_,hc⟩
    · exact hh
    · omega
  · intro b hb
    rcases hy b hb with hh | ⟨_,hc⟩
    · exact hh
    · omega
end Initial

end Switch

namespace Actions

structure Letter where
  weight : Rat
  fee : Rat
  gridIndex : Int

def U (xs : List Letter) : Rat := (xs.map Letter.weight).sum
def C (xs : List Letter) : Rat := (xs.map Letter.fee).sum
def I (xs : List Letter) : Int := (xs.map Letter.gridIndex).sum

def Covered (l : Rat) (xs : List Letter) : Prop :=
  ∀ a ∈ xs, a.weight ≤ l*a.gridIndex ∧ l*a.gridIndex ≤ a.weight + a.fee

theorem sumCovered {l : Rat} {xs : List Letter} (h : Covered l xs) :
    U xs ≤ l * I xs ∧ l * I xs ≤ U xs + C xs := by
  induction xs with
  | nil => simp [U,I,C]; grind
  | cons x xs ih =>
    have hc := h x (by simp)
    have ht := ih (fun a ha => h a (by simp [ha]))
    simp only [U,C,I,List.map_cons,List.sum_cons,Rat.intCast_add] at *
    grind

structure Cut where
  low : Rat
  high : Rat
  gridIndex : Int

def lower (ts : List Cut) : Rat := (ts.map Cut.low).sum
def upper (ts : List Cut) : Rat := (ts.map Cut.high).sum
def Q (ts : List Cut) : Int := (ts.map Cut.gridIndex).sum

def Banded (l : Rat) (ts : List Cut) : Prop :=
  ∀ a ∈ ts, a.low ≤ l*a.gridIndex ∧ l*a.gridIndex < a.high

theorem sumBanded {l : Rat} {ts : List Cut} (h : Banded l ts) :
    lower ts ≤ l * Q ts ∧ l * Q ts ≤ upper ts ∧
    (ts ≠ [] → l * Q ts < upper ts) := by
  induction ts with
  | nil => simp [lower,upper,Q]
  | cons x xs ih =>
    have hc := h x (by simp)
    have ht := ih (fun a ha => h a (by simp [ha]))
    simp only [lower,upper,Q,List.map_cons,List.sum_cons,Rat.intCast_add] at *
    grind

theorem integerGap {a b : Int} {l : Rat} (hl : 0 < l)
    (h : l * (a:Rat) < l * (b:Rat)) :
    l * (a:Rat) + l ≤ l * (b:Rat) := by
  have ha : a < b := by
    apply Classical.byContradiction
    intro bad
    have hab : (b:Rat) ≤ (a:Rat) := Rat.intCast_le_intCast.mpr (by omega)
    have h' := Rat.mul_le_mul_of_nonneg_left hab (show 0 ≤ l by grind)
    grind
  have hb : a+1 ≤ b := by omega
  have hc : (a:Rat)+1 ≤ (b:Rat) := by exact_mod_cast hb
  have hd := Rat.mul_le_mul_of_nonneg_left hc (show 0 ≤ l by grind)
  grind

/-- N2. The annular area is separate from the fee charged in the core. -/
theorem flux {p s q t core inside E S : Rat}
    (hp : 0 ≤ p) (hmono : t ≤ q)
    (hlo : core ≤ S+p*t) (hi : inside = S+s*q)
    (hout : inside ≤ E) :
    S+s*q ≤ E ∧ core + (s-p)*q ≤ E ∧ core ≤ S+p*q := by
  have hh := Rat.mul_le_mul_of_nonneg_left hmono hp
  grind

theorem window {A E S V u fee core lo hi : Rat}
    (h0 : E+V=A) (hv : 0 ≤ V) (hs : S=A-u)
    (hc : fee ≤ core) (hi' : S+hi ≤ E) (hl : core ≤ S+lo) :
    hi ≤ u ∧ u ≤ A+lo-fee ∧ fee+(hi-lo) ≤ A := by
  grind

theorem blocksLowNet {A E S V u hi : Rat}
    (h0 : E+V ≤ A) (hv : 0 ≤ V) (hs : S=A-u)
    (hi' : S+hi ≤ E) (ha : A < hi) : A < u := by
  grind

/-- The full single-output grid test with arbitrary words and any number
of matched cut components. The input charges omit the output fee 'y'. -/
theorem spectrumGap {l A y : Rat} {xs : List Letter} {ts : List Cut}
    (hl : 0 < l) (ha : A ≤ l) (hy : 0 < y)
    (hc : Covered l xs) (ht : Banded l ts) (hne : ts ≠ [])
    (hleft : upper ts ≤ U xs)
    (hright : U xs ≤ A + lower ts - (C xs + y)) : False := by
  have hu := sumCovered hc
  have hq := sumBanded ht
  have hqs := hq.2.2 hne
  have hgap := integerGap (a := Q ts) (b := I xs) hl (by grind)
  grind

theorem periodGap {l A E V y : Rat} {k : Int} {xs : List Letter}
    (hl : 0 < l) (ha : A ≤ l) (hy : 0 < y)
    (hc : Covered l xs) (hv : 0 < V) (hfee : C xs+y ≤ E)
    (h0 : E+V=A) (hq : E-A+U xs = l*k) : False := by
  have hu := sumCovered hc
  have hgap := integerGap (a := k) (b := I xs) hl (by grind)
  grind

theorem localGap {l A E V y : Rat} {xs : List Letter}
    (hl : 0 < l) (ha : A ≤ l) (hy : 0 < y)
    (hc : Covered l xs) (hv : 0 < V) (hfee : C xs+y ≤ E)
    (h0 : E+V=A) (hq : E=A-U xs) : False := by
  exact periodGap (k:=0) hl ha hy hc hv hfee h0 (by simp; grind)

end Actions

namespace Corners

structure Jump (X : Type) where
  before : X
  after : X

def reverseJump {X : Type} (j : Jump X) : Jump X := ⟨j.after,j.before⟩
def charge {X : Type} (h : X → Int) (j : Jump X) : Int := h j.before - h j.after

theorem sewing {X : Type} (h : X → Int) (j : Jump X) :
    charge h j + charge h (reverseJump j) = 0 ∧
    (charge h j ≠ 0 → charge h j + charge h j ≠ 0) := by
  simp only [charge, reverseJump]
  omega

theorem areaMismatch (a period : Int) (ha : 0 < a) (hsmall : 2*a < period) :
    (3*a - a) % period ≠ 0 := by
  rw [Int.emod_eq_of_lt (by omega) (by omega)]
  omega

/-- Trace inertia and order of primitive values are geometric inputs. -/
def traceNu (n : Int) (rising : Bool) : Int :=
  let positiveIndex : Int := if rising then 1 else 0
  if rising then 1 + positiveIndex else n - 1 - positiveIndex

def inputDegree (n nu : Int) (lowToHigh : Bool) : Int :=
  if lowToHigh then n - nu else nu

def inputWeight (length : Int) (lowToHigh : Bool) : Int :=
  if lowToHigh then -length else length

theorem traceInput (n length : Int) (hn : 6 ≤ n) (hl : 0 < length)
    (rising lowToHigh : Bool)
    (hd : inputDegree n (traceNu n rising) lowToHigh = 1) :
    rising = false ∧ lowToHigh = true ∧ inputWeight length lowToHigh < 0 := by
  cases rising <;> cases lowToHigh <;>
    simp [inputDegree, traceNu, inputWeight] at * <;> omega

/-- The outputs and inputs below are weights of ordered sectors, not degrees.
A graft matches the child's output to the parent's chosen input. -/
inductive DiskTree : Int → List Int → Int → Prop where
  | vertex (out : Int) (ins : List Int) (energy : Int)
      (area : out - ins.sum ≤ energy) : DiskTree out ins energy
  | graft {out x energy other : Int} {left right child : List Int}
      (mother : DiskTree out (left ++ (x :: right)) energy)
      (subtree : DiskTree x child other) :
        DiskTree out (left ++ child ++ right) (energy + other)

theorem telescope {a e : Int} {xs : List Int} (t : DiskTree a xs e) :
    a - xs.sum ≤ e := by
  induction t with
  | vertex _ _ _ area => exact area
  | graft _ _ ih₁ ih₂ =>
    simp only [List.sum_append, List.sum_cons] at *
    omega

inductive Exceeds : List Int → List Int → Prop where
  | nil : Exceeds [] []
  | cons {x v : Int} {xs vs : List Int} (hx : x < v) (tail : Exceeds xs vs) :
      Exceeds (x :: xs) (v :: vs)

/-- Pair each weight with a strictly greater inserted valuation. The result
also handles a positive weight when that weight has been exceeded. -/
theorem insertion {xs vs : List Int} (hne : xs ≠ [])
    (h : Exceeds xs vs) : xs.sum < vs.sum := by
  induction h with
  | nil => contradiction
  | @cons x v xs vs hx h ih =>
    simp only [List.sum_cons]
    by_cases hz : xs = []
    · subst xs
      cases h
      simpa using hx
    · have := ih hz
      omega

theorem higherOrder {a e : Int} {xs vs : List Int} (t : DiskTree a xs e)
    (hne : xs ≠ []) (h : Exceeds xs vs) :
    a < e + vs.sum := by
  have bound := telescope t
  have increase := insertion hne h
  omega

/-- A fixed finite basis cannot have every coordinate infinitesimal under
the coarse residue map if a coordinate lies below the bound at every index.
Only the finite-intersection and nonempty laws of a proper filter are used. -/
theorem survives {I X : Type} (large : (I → Prop) → Prop)
    (all : large (fun _ => True))
    (inter : ∀ P Q, large P → large Q → large (fun i => P i ∧ Q i))
    (inhabited : ∀ P, large P → ∃ i, P i)
    (basis : List X) (above : X → I → Prop)
    (cap : ∀ i, ∃ x ∈ basis, ¬ above x i) :
    ∃ x ∈ basis, ¬ large (above x) := by
  apply Classical.byContradiction
  intro bad
  have every : ∀ x ∈ basis, large (above x) :=
    fun x hx => Classical.byContradiction fun h => bad ⟨x,hx,h⟩
  have finite : ∀ l : List X, (∀ x ∈ l, large (above x)) →
      ∃ P, large P ∧ (∀ i, P i → ∀ x ∈ l, above x i) := by
    intro l
    induction l with
    | nil => exact fun _ => ⟨_,all,by simp⟩
    | cons x xs ih =>
      intro h
      obtain ⟨P,hP,good⟩ := ih (fun u hu => h u (by simp [hu]))
      refine ⟨_,inter _ _ (h x (by simp)) hP,?_⟩
      intro i hi y hy
      rcases List.mem_cons.mp hy with eq | mem
      · subst y
        exact hi.1
      · exact good i hi.2 y mem
  obtain ⟨P,hP,good⟩ := finite basis every
  obtain ⟨i,hi⟩ := inhabited _ hP
  obtain ⟨x,hx,h⟩ := cap i
  exact h (good i hi x hx)

end Corners

namespace Filling

/-- Normalized positive nodes have even branch index and odd CE parity. -/
structure Count where
  even : Nat
  odd : Nat
deriving DecidableEq, Repr

def Count.net (c : Count) : Int := (c.even : Int) - c.odd
def Count.size (c : Count) : Nat := c.even + c.odd
def Count.add (c d : Count) : Count := ⟨c.even + d.even, c.odd + d.odd⟩

/-- For a single radial path starting at the real plane. A backward move
requires an already loose link. The count ignores embedded isotopy segments. -/
inductive Path : Count → Prop
  | start : Path ⟨1, 0⟩
  | forward {e o} : Path ⟨e, o⟩ → Path ⟨e+1, o⟩
  | backward {e o} : Path ⟨e, o⟩ → Path ⟨e, o+1⟩

theorem path_iff (e o : Nat) : Path ⟨e, o⟩ ↔ e ≥ 1 := by
  constructor
  · intro h
    have aux : ∀ c : Count, Path c → c.even ≥ 1 := by
      intro c hc
      induction hc with
      | start => exact Nat.le_refl _
      | forward => exact Nat.succ_pos _
      | backward _ ih => exact ih
    exact aux _ h
  · intro he
    have base : Path ⟨e, 0⟩ := by
      cases e with
      | zero => omega
      | succ e =>
        clear he
        induction e with
        | zero => exact .start
        | succ e ih => exact .forward ih
    induction o with
    | zero => exact base
    | succ _ ih => exact .backward ih

/-- r separated paths, no additional nodes. -/
inductive Paths : Nat → Count → Prop
  | nil : Paths 0 ⟨0,0⟩
  | cons {r c d} : Path c → Paths r d → Paths (r+1) (c.add d)

theorem paths_iff {r : Nat} (hr : r > 0) (e o : Nat) :
    Paths r ⟨e, o⟩ ↔ e ≥ r := by
  constructor
  · intro h
    have aux : ∀ n c, Paths n c → c.even ≥ n := by
      intro n c hn
      induction hn with
      | nil => exact Nat.le_refl _
      | @cons r c d hc _ ih =>
        cases c with
        | mk i j =>
          have := (path_iff i j).mp hc
          simp only [Count.add]
          omega
    exact aux _ _ h
  · intro he
    have ones : ∀ n, Paths n ⟨n,0⟩ := by
      intro n
      induction n with
      | zero => exact .nil
      | succ n ih =>
        simpa [Count.add, Nat.add_comm] using Paths.cons Path.start ih
    cases r with
    | zero => omega
    | succ r =>
      have h := Paths.cons ((path_iff (e-r) o).mpr (by omega)) (ones r)
      simpa [Count.add, Nat.sub_add_cancel (show r ≤ e by omega)] using h

def optimal (r : Nat) (j : Int) : Count :=
  ⟨(max (r : Int) j).toNat, (max (r : Int) j - j).toNat⟩

theorem optimal_reachable {r : Nat} (hr : r > 0) (j : Int) :
    Paths r (optimal r j) ∧ (optimal r j).net = j := by
  unfold optimal
  constructor
  · apply (paths_iff hr _ _).mpr
    omega
  · simp only [Count.net]
    omega

/-- The lower bound only needs the number of forced even nodes, not an
assumption that the filling itself is assembled from standard traces. -/
theorem sharp {r : Nat} {j : Int} (c : Count) (forced : c.even ≥ r) (h : c.net = j) :
    (optimal r j).size ≤ c.size ∧
    (c.size = (optimal r j).size ↔ c = optimal r j) ∧
    c.size = (optimal r j).size + 2 * (c.even - (optimal r j).even) := by
  cases c
  simp only [Count.net] at h
  simp only at forced
  simp only [optimal, Count.size, Count.mk.injEq]
  omega

theorem negative_budget (r m : Nat) :
    optimal r (-(m : Int)) = ⟨r, m+r⟩ := by
  simp only [optimal, Count.mk.injEq]
  omega

theorem old_reverse (m : Nat) (hm : 0 < m) :
    -(m : Int) - m = -2 * (m : Int) ∧ -(m : Int) - m ≠ 0 := by omega

theorem two_orderings (n i : Int) (hn : n ≥ 6) :
    i ≠ 2 ∨ n-i ≠ 2 := by omega

/-! Noncommutative, integer, two-sided certificates. -/
section Words
variable {X : Type} [DecidableEq X]

abbrev Poly (X : Type) := List (Int × List X)

structure Multiple (X : Type) where
  scale : Int
  left : List X
  gen : X
  right : List X

def coeff (p : Poly X) (w : List X) : Int :=
  (p.map (fun t => if t.2 = w then t.1 else 0)).sum

def pad (c : Multiple X) (p : Poly X) : Poly X :=
  p.map fun t => (c.scale * t.1, c.left ++ t.2 ++ c.right)

def certCoeff (d : X → Poly X) (cs : List (Multiple X)) (w : List X) : Int :=
  (cs.map fun c => coeff (pad c (d c.gen)) w).sum

def UnitCert (d : X → Poly X) (cs : List (Multiple X)) : Prop :=
  ∀ w, certCoeff d cs w = if w = [] then 1 else 0

def bareWeight (a : X) (c : Multiple X) : Int :=
  if c.gen = a ∧ c.left = [] ∧ c.right = [] then c.scale else 0

theorem empty_pad (c : Multiple X) (p : Poly X) :
    coeff (pad c p) [] =
      (if c.left = [] ∧ c.right = [] then c.scale else 0) * coeff p [] := by
  induction p with
  | nil => simp [pad, coeff]
  | cons t p ih =>
    simp only [pad, coeff, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih, Int.mul_add]
    by_cases hl : c.left = [] <;> by_cases hr : c.right = [] <;>
      by_cases ht : t.2 = [] <;> simp [hl, hr, ht]

theorem forced_generator {d : X → Poly X} {cs : List (Multiple X)}
    (hc : UnitCert d cs) : ∃ a, coeff (d a) [] ≠ 0 := by
  apply Classical.byContradiction
  intro hn
  have h : ∀ a, coeff (d a) [] = 0 :=
    fun a => Classical.byContradiction fun bad => hn ⟨a, bad⟩
  have z : ∀ l, certCoeff d l [] = 0 := by
    intro l
    induction l with
    | nil => simp [certCoeff]
    | cons c l ih =>
      simp only [certCoeff, List.map_cons, List.sum_cons] at ih ⊢
      rw [empty_pad, h, ih]
      simp
  have := hc []
  simp [z] at this

/-- Even if the differential of a has longer words, if it is the only
generator with a possible constant, that constant is an integer unit. -/
theorem signed_unit {d : X → Poly X} {cs : List (Multiple X)} (a : X)
    (hc : UnitCert d cs) (others : ∀ x, x ≠ a → coeff (d x) [] = 0) :
    coeff (d a) [] = 1 ∨ coeff (d a) [] = -1 := by
  have z : ∀ l, certCoeff d l [] = (l.map (bareWeight a)).sum * coeff (d a) [] := by
    intro l
    induction l with
    | nil => simp [certCoeff]
    | cons c l ih =>
      simp only [certCoeff, List.map_cons, List.sum_cons] at ih ⊢
      rw [empty_pad, ih, Int.add_mul]
      by_cases h : c.gen = a
      · simp [bareWeight, h]
      · simp [bareWeight, h, others _ h]
  have h := hc []
  rw [z] at h
  simp only [ite_true] at h
  have ha := congrArg Int.natAbs h
  rw [Int.natAbs_mul] at ha
  have h1 := Nat.eq_one_of_mul_eq_one_left ha
  omega

/-- A word which misses a cannot receive any term containing a. -/
theorem pad_vanish (a : X) (w : List X) (hw : a ∉ w)
    (c : Multiple X) (p : Poly X) (hp : ∀ t ∈ p, a ∈ t.2) :
    coeff (pad c p) w = 0 := by
  induction p with
  | nil => simp [pad, coeff]
  | cons t p ih =>
    have ht := hp t (by simp)
    have hne : c.left ++ t.2 ++ c.right ≠ w := by
      intro h
      apply hw
      rw [← h]
      simp [ht]
    have tail := ih (fun u hu => hp u (by simp [hu]))
    simp only [pad, coeff, List.map_cons, List.sum_cons] at tail ⊢
    simp only [hne, ite_false, tail, Int.zero_add]

/-- Projection to words in the even letters gives a principal-ideal certificate.
The characteristic-zero Freiheitssatz used afterward is external. -/
theorem projected {d : X → Poly X} {cs : List (Multiple X)}
    (a : X) (hc : UnitCert d cs)
    (ho : ∀ x, x ≠ a → ∀ t ∈ d x, a ∈ t.2)
    (w : List X) (hw : a ∉ w) :
    certCoeff d (cs.filter fun c => decide (c.gen = a)) w =
      if w = [] then 1 else 0 := by
  rw [← hc w]
  clear hc
  induction cs with
  | nil => rfl
  | cons c cs ih =>
    by_cases h : c.gen = a
    · simp only [List.filter_cons, h, decide_true, ite_true]
      simp only [certCoeff, List.map_cons, List.sum_cons] at ih ⊢
      rw [ih]
    · simp only [List.filter_cons, h, decide_false, Bool.false_eq_true, ite_false]
      simp only [certCoeff, List.map_cons, List.sum_cons] at ih ⊢
      rw [ih, pad_vanish a w hw c _ (ho _ h), Int.zero_add]

end Words

end Filling

end Immersed

/- Only local arithmetic, cut logic and polynomial signs.
   No virtual cycles, Hahn fields or disk moduli are formalized. -/
namespace Comparison

set_option maxHeartbeats 900000
set_option maxRecDepth 6000

/-- In one collar step, StrictOld, Tie, StrictNew in order. -/
inductive Band where | old | tie | fresh
deriving DecidableEq, Repr

def canMove (p q : Band) : Prop := p = .tie ∨ q = p
def large (oldIsTarget : Bool) (p : Band) : Bool :=
  match p with
  | .tie => true
  | .old => oldIsTarget
  | .fresh => !oldIsTarget

theorem triple (a : Bool) (p q r : Band)
    (pq : canMove p q) (qr : canMove q r) :
    canMove p r ∧ (large a r → large a q) ∧ (large a q → large a p) := by
  unfold canMove at *
  cases a <;> cases p <;> cases q <;> cases r <;> simp_all [large]

/-- Subsequent minima cannot undo a strict cut. -/
theorem path (edges : List Nat) (b c : Nat) (hb : b < c) :
    edges.foldl min b < c := by
  induction edges generalizing b with
  | nil => exact hb
  | cons d ds ih =>
    simp only [List.foldl_cons]
    exact ih (min b d) (by omega)

theorem deepCut (d b c : Nat) (hd : 2*c < d) :
    (min b d < c ↔ b < c) ∧ (min b d = c ↔ b = c) ∧
    (min b d > c ↔ b > c) := by omega

theorem orderBound (k j x y z : Nat) (floorSum : x + y ≤ z) :
    k + j + 2*x + 2*y ≤ k + j + 2*z := by omega

/-- Simultaneous multiple and ordinary costs, including both beta terms. -/
theorem rowBound (B S E qctx qmid beta : Rat)
    (hctx : qctx + beta ≤ 2*B - S) (hmid : qmid + beta ≤ E)
    (he : 0 ≤ E) (hs : S ≤ B) (survive : B - S + E ≤ B) :
    0 ≤ S-E ∧ S-E ≤ B ∧ qctx+qmid+2*beta+(S-E) ≤ 2*B := by grind

/-- Shift the output and input weights without changing marked slots. -/
theorem shift (B S E lctx lmid ly dc dm : Rat)
    (h1 : lmid - ly ≤ E) (h2 : ly + lctx ≤ 2*B - S) :
    dm ≤ E+ly-lmid+dm ∧ dc ≤ 2*B-(S+ly+lctx-dc) ∧
    2*B-(S+ly+lctx-dc)+(E+ly-lmid+dm) =
      2*B-((S-E)+lctx+lmid-(dc+dm)) := by grind

theorem lengthCut (B E M dc dm : Rat)
    (h1 : dm ≤ E) (h2 : dc ≤ M) (h3 : E + M ≤ 2*B) :
    dc + dm ≤ 2*B := by grind

theorem negativeWeight (A U q penalty : Rat)
    (h : penalty < U+q) : A - (U+q-penalty) < A := by grind

theorem strictRadius (u v nu j l k : Rat)
    (hj : 0 ≤ j) (he : nu + j*l = u) (hv : u < v)
    (hk : v ≤ nu + j*k) : l < k := by
  apply Classical.byContradiction
  intro h
  have hkl : k ≤ l := by grind
  have hle := Rat.mul_le_mul_of_nonneg_left hkl hj
  grind

/-- In the formal counterexample the fifth multiplier already costs too much. -/
theorem fifth : (6 : Rat) < 5 + 1/2 + 2 - 5/4 := by grind


/-- Arithmetic of the two active degrees in 07 (22). -/
theorem neighboringPower (u m r top prev : Rat)
    (hm : top + m*r = u) (hp : prev + (m-1)*r = u) :
    r = prev-top := by grind

/-- A smaller nonzero degree blocks a repeat of the top degree. -/
theorem degreeDrop (m j r u : Rat) (hj : j < m) (hr : 0 < r)
    (h : j*r ≥ u) : u < m*r := by
  have hh := Rat.mul_lt_mul_of_pos_left hj hr
  grind

/-- Finite sums of earlier exponents remain in the chosen additive monoid. -/
theorem priorSum (good : Rat → Prop) (zero : good 0)
    (add : ∀ x y, good x → good y → good (x+y)) (r : Nat → Rat)
    (xs : List Nat) (hx : ∀ i ∈ xs, good (r i)) : good (xs.map r).sum := by
  induction xs with
  | nil => exact zero
  | cons i is ih =>
    simp only [List.map_cons, List.sum_cons]
    exact add _ _ (hx i (by simp)) (ih (fun j hj => hx j (by simp [hj])))

/-- If the m-1 coefficient survives, the fixed support controls all radii. -/
theorem monoidTail (good : Rat → Prop) (zero : good 0)
    (add : ∀ x y, good x → good y → good (x+y)) (r : Nat → Rat)
    (step : ∀ n, ∃ (a : Rat) (xs : List Nat), good a ∧ (∀ i ∈ xs, i<n) ∧
                          r n = a + (xs.map r).sum) (n : Nat) : good (r n) := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    obtain ⟨a,xs,ha,hx,he⟩ := step n
    rw [he]
    exact add _ _ ha (priorSum good zero add r xs (fun i hi => ih i (hx i hi)))

theorem leaveFinite (r : Nat → Rat) (strict : ∀ i j, i<j → r i < r j)
    (xs : List Rat) : ∃ n, ∀ k, n ≤ k → r k ∉ xs := by
  induction xs with
  | nil => exact ⟨0, by simp⟩
  | cons a xs ih =>
    obtain ⟨n, hn⟩ := ih
    by_cases hit : ∃ i, r i = a
    · obtain ⟨i, hi⟩ := hit
      refine ⟨max n (i+1), ?_⟩
      intro k hk
      have hne : r k ≠ a := by
        have h := strict i k (by omega)
        grind
      simp [hne, hn k (by omega)]
    · exact ⟨n, fun k hk => by
        have hne : r k ≠ a := fun h => hit ⟨k,h⟩
        simp [hne, hn k hk]⟩

/-- Local finiteness, not discreteness of the group generated by the support. -/
theorem escape (good : Rat → Prop) (r : Nat → Rat)
    (strict : ∀ i j, i<j → r i < r j) (inside : ∀ n, good (r n))
    (finite : ∀ b : Rat, ∃ xs : List Rat, ∀ x, good x → x ≤ b → x ∈ xs)
    (b : Rat) : ∃ n, ∀ k, n ≤ k → b < r k := by
  obtain ⟨xs,hx⟩ := finite b
  obtain ⟨n,hn⟩ := leaveFinite r strict xs
  refine ⟨n, ?_⟩
  intro k hk
  have h : ¬ r k ≤ b := fun hle => hn k hk (hx (r k) (inside k) hle)
  grind

def times {X : Type} (f : X → X) : Nat → X → X
  | 0, x => x
  | n+1, x => f (times f n x)

/-- Quotient iterations commute for every natural exponent. -/
theorem iterQuot {X Y : Type} (u : X → X) (v : Y → Y) (p : X → Y)
    (comm : ∀ x, p (u x) = v (p x)) (h : Nat) (x : X) :
    p (times u h x) = times v h (p x) := by
  induction h with
  | zero => rfl
  | succ h ih => simp [times,comm,ih]

/-- Exact-sequence step for the nilpotent error in the matched cokernel. -/
theorem matched {X Y : Type} (u : X → X) (v : Y → Y) (p : X → Y)
    (x0 : X) (y0 : Y) (comm : ∀ x, p (u x) = v (p x))
    (kernel : ∀ x, p x = y0 → u x = x0)
    (h : Nat) (nil : ∀ y, times v h y = y0) (x : X) :
    times u (h+1) x = x0 := by
  exact kernel _ ((iterQuot u v p comm h x).trans (nil (p x)))

/-- The common source uses the old z coordinate wherever r is active. -/
theorem buffer (s t a x y : Rat) (gate : s ≠ 0 → t = 1)
    (old : a = x*y) : s*x*(t*y) + (1-s)*a = a := by
  by_cases h : s = 0
  · grind
  · have ht := gate h
    grind

def advance (s h : Rat) := 1-(1-s)*(1-h)

theorem rebracket (s a b : Rat) :
    advance (advance s a) b = advance s (advance a b) := by
  unfold advance
  grind

theorem familyPath (xs : List Rat) (s : Rat) (cut : 1 ∈ xs) :
    xs.foldl advance s = 1 := by
  have stay (ys : List Rat) : ys.foldl advance 1 = 1 := by
    induction ys with
    | nil => rfl
    | cons y ys ih =>
      have h : advance 1 y = 1 := by unfold advance; grind
      simp [h,ih]
  induction xs generalizing s with
  | nil => simp at cut
  | cons x xs ih =>
    rcases List.mem_cons.mp cut with h | h
    · subst x
      have e : advance s 1 = 1 := by unfold advance; grind
      simp [e,stay]
    · exact ih (advance s x) h

theorem stabilizingPower (x y : Rat) :
    (1+y^2)*x^2+(-x^2)*y^2=x^2 := by grind


/-- One common exponent for every marked factor in the projected criterion. -/
theorem exponentCancel (src mid dst : Rat) :
    (mid-src)+(dst-mid)+(-dst) = -src := by grind

/-- Stripped differential of a telescoping finite chain, tested by any row. -/
def chainRow (c : Nat → Rat) : Nat → Rat
  | 0 => c 0
  | n+1 => chainRow c n + (c (n+1) - c n)

theorem cycleRow (c : Nat → Rat) (n : Nat) : chainRow c n = c n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [chainRow, ih]; grind

/-- At the first charge violation the last input word is still retained. -/
theorem firstViolation (B A beta alpha d prev : Rat)
    (q : alpha+beta ≤ A+d) (b : 0 ≤ beta)
    (ok : A+beta+prev ≤ 2*B) :
    prev+(alpha-d) ≤ 2*B := by grind


/-- A stable tree with h ternary vertices leaves too few moving parameters. -/
theorem ternaryRank (k h : Nat) (h4 : 4 ≤ k) (count : 2*h ≤ k-1) :
    h < k-2 := by omega

/-- The positive-area vertex needs at least one flag in a split.
    The contradictory flag count excludes every split of a minimal tree. -/
theorem singlePositiveFlags (d : Nat) (positive : 0 < d)
    (flags : 3*(d-1)+1 ≤ 2*(d-1)+1) : d = 1 := by omega

/-- An injective change and a noise reindexing cannot erase a deterministic
    nonzero value at a true chart point. -/
theorem cornerValue {E F I J : Type} (inj : E → F) (hinj : Function.Injective inj)
    (z a : E) (diff : a ≠ z) (pi : J → I) (s : I → E)
    (hs : ∀ i, s i = a) (j : J) : inj (s (pi j)) ≠ inj z := by
  intro h
  exact diff ((hs (pi j)).symm.trans (hinj h))

/-- The quotient eigenvalue in the corank-one average. -/
theorem orientedAverage (u v t : Rat) (hu : 0 < u) (hv : 0 < v)
    (ht : 0 ≤ t) (ht' : t ≤ 1) : 0 < (1-t)*u+t*v := by
  by_cases h : t = 0
  · subst t
    grind
  · have a : 0 ≤ (1-t)*u := Rat.mul_nonneg (by grind) (by grind)
    have b : 0 < t*v := Rat.mul_pos (by grind) hv
    grind

/-- The weighted auxiliary perturbation at a two-piece merge
    cancels its Laplacian terms. -/
theorem laplaceMass (m n x y r t : Rat) (h : (m+n)*r = m*x+n*y) :
    m*(x^2+t*(x-r))+n*(y^2+t*(y-r)) = m*x^2+n*y^2 := by
  have eq : (m+n)*r*t = (m*x+n*y)*t := congrArg (fun z => z*t) h
  grind

/-- A contraction can be performed before, or during, a weighted merge. -/
theorem mergeAverage (m n l x y z r q : Rat)
    (h : (m+n)*r=m*x+n*y) (h' : (m+n+l)*q=(m+n)*r+l*z) :
    (m+n+l)*q=m*x+n*y+l*z := by rw [h', h]

end Comparison
