import Std

namespace ContrastCut

inductive Tx where
  | sham | tDCS | tACS | VNS | taVNS | HUL | BF | BT | LUL
  deriving DecidableEq, Repr
open Tx

def rows : List (Nat × Tx × Tx) :=
  [(16, sham, tACS), (49, sham, tDCS), (17, sham, tACS),
   (54, sham, VNS), (48, sham, tDCS), (13, sham, tDCS),
   (45, HUL, BT), (39, sham, taVNS), (14, sham, tDCS),
   (36, HUL, BF), (57, sham, tDCS), (52, LUL, BT)]

def ect : Tx → Bool
  | HUL | BF | BT | LUL => true
  | _ => false

-- The only algebraic assumption is the exchange law for differences.
variable {A : Type} (d : A → A → A)
def Exchange : Prop :=
  ∀ a b c e, d a b = d c e ↔ d a c = d b e

def Same (p q : Tx → A) : Prop :=
  ∀ i a b, (i,a,b) ∈ rows → d (p a) (p b) = d (q a) (q b)

theorem offsets (law : Exchange d) (p q : Tx → A) (h : Same d p q) (a : Tx) :
    d (p a) (q a) = d (p (if ect a then BT else sham)) (q (if ect a then BT else sham)) := by
  have step := fun i x y mem => (law _ _ _ _).mp (h i x y mem)
  cases a
  · rfl
  · exact (step 49 sham tDCS (by decide)).symm
  · exact (step 16 sham tACS (by decide)).symm
  · exact (step 54 sham VNS (by decide)).symm
  · exact (step 39 sham taVNS (by decide)).symm
  · exact step 45 HUL BT (by decide)
  · exact (step 36 HUL BF (by decide)).symm.trans (step 45 HUL BT (by decide))
  · rfl
  · exact step 52 LUL BT (by decide)

theorem withinPart (law : Exchange d) (p q : Tx → A) (h : Same d p q)
    (a b : Tx) (side : ect a = ect b) : d (p a) (p b) = d (q a) (q b) := by
  apply (law _ _ _ _).mpr
  rw [offsets d law p q h a, offsets d law p q h b, side]

theorem withBridge (law : Exchange d) (p q : Tx → A) (h : Same d p q)
    (extra : d (p BT) (p sham) = d (q BT) (q sham)) (a b : Tx) :
    d (p a) (p b) = d (q a) (q b) := by
  have eq := (law _ _ _ _).mp extra
  apply (law _ _ _ _).mpr
  rw [offsets d law p q h a, offsets d law p q h b]
  split <;> split <;> first | exact eq | exact eq.symm | rfl

def shift (p : Tx → Int) (k : Int) (a : Tx) := p a + if ect a then k else 0

theorem preserves (p : Tx → Int) (k : Int) : Same (· - ·) p (shift p k) := by
  have cut : ∀ r ∈ rows, ect r.2.1 = ect r.2.2 := by decide
  intro i a b mem
  have eq : ect a = ect b := cut (i,a,b) mem
  unfold shift
  rw [eq]
  dsimp only
  omega

theorem anyGap (p : Tx → Int) (a b : Tx) (side : ect a ≠ ect b) (target : Int) :
    ∃ q, Same (· - ·) p q ∧ q a - q b = target := by
  refine ⟨shift p (if ect a then target - p a + p b else p a - p b - target),
    preserves p _, ?_⟩
  unfold shift
  cases ha : ect a <;> cases hb : ect b <;> simp_all <;> omega

theorem exactly (a b : Tx) :
    (∀ p q : Tx → Int, Same (· - ·) p q → p a - p b = q a - q b) ↔ ect a = ect b := by
  constructor
  · intro all
    apply Classical.byContradiction
    intro neq
    obtain ⟨q,h,gap⟩ := anyGap (fun _ => 0) a b neq 1
    have := all _ q h
    omega
  · intro side p q h
    exact withinPart (· - ·) (by intro x y z w; dsimp only; omega) p q h a b side

#print axioms exactly
#print axioms withBridge
end ContrastCut

namespace ContrastCut
open Tx

def nodes := [sham,tDCS,tACS,VNS,taVNS,HUL,BF,BT,LUL]
def pairs : List Tx → List (Tx × Tx)
  | [] => []
  | a :: tail => tail.map (fun b => (a,b)) ++ pairs tail

theorem allIncluded (a : Tx) : a ∈ nodes := by cases a <;> decide

theorem counts : nodes.Nodup ∧ (pairs nodes).length = 36 ∧
    ((pairs nodes).filter fun ab => ect ab.1 != ect ab.2).length = 20 := by decide

-- The node has no remaining incident row if reference 39 is excluded.
theorem noEar : ∀ r ∈ rows, r.1 ≠ 39 → r.2.1 ≠ taVNS ∧ r.2.2 ≠ taVNS := by decide

-- Withholding 39 leaves its potential arbitrary, even given the proposed bridge.
theorem noEarWithBridge (p : Tx → Int) (level : Int) :
    ∃ q : Tx → Int, q taVNS = level ∧ q BT - q sham = p BT - p sham ∧
      ∀ r ∈ rows, r.1 ≠ 39 → q r.2.1 - q r.2.2 = p r.2.1 - p r.2.2 := by
  refine ⟨fun a => if a = taVNS then level else p a, by simp, rfl, ?_⟩
  intro r mem keep
  obtain ⟨l,h⟩ := noEar r mem keep
  simp [l,h]

#print axioms counts
#print axioms noEarWithBridge
end ContrastCut
