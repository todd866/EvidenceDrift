import Results
open Science

-- A deliberately small rival pair. Both mechanisms have memory.
-- The inputs are signed, standardized cue intensities, not measured FEST variables.
inductive Driver | relational | generic
structure Cue where
  relational : Int
  generic : Int

def input (d : Driver) (u : Cue) : Int :=
  match d with
  | .relational => u.relational
  | .generic => u.generic

abbrev State := Int × Int

def tick (d : Driver) (s : State) (u : Cue) : State :=
  (-s.2 + input d u, s.1)

def trace (d : Driver) (s : State) : List Cue → List State
  | [] => [s]
  | u :: us => s :: trace d (tick d s u) us

-- No amount of additional paired stimulation separates these mechanisms.
theorem aliasing (xs : List Int) (s : State) :
    trace .relational s (xs.map fun x => ⟨x,x⟩) =
    trace .generic s (xs.map fun x => ⟨x,x⟩) := by
  induction xs generalizing s with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map_cons, trace]
    exact congrArg (List.cons s) (ih (-s.2 + x, s.1))

-- Synthetic threshold ranks, calibrated to the published counts.
def responders (n : Nat) (signal : Int) :=
  ((List.range n).filter fun (i : Nat) => decide (Int.ofNat i < signal)).length

def table (d : Driver) : Counts :=
  ⟨responders 25 (tick d (0,0) ⟨5,5⟩).1, 25,
   responders 19 (tick d (0,0) ⟨0,0⟩).1, 19⟩

def probe (d : Driver) := (tick d (0,0) ⟨1,-1⟩).1
def study : Field Driver Counts Int := ⟨fun _ => True, table, probe⟩

theorem arithmetic : joint.tail = 64758 ∧ joint.weights.sum = 1086008 := by decide
theorem verdict : study.cannotAnswer joint.cells := by
  exact ⟨.relational, .generic, trivial, trivial, by decide, by decide, by decide⟩

-- A scalar response suffices for this pair if we vary the inputs separately.
theorem distinguishes (u : Cue) (s : State) :
    (tick .relational s u).1 = (tick .generic s u).1 ↔ u.relational = u.generic := by
  change -s.2 + u.relational = -s.2 + u.generic ↔ _
  omega

example : ({joint with printed := 5}).holds = false := by decide
example : ({joint with cells := ⟨0,19,5,25⟩}).holds = true := by decide
example : ({joint with cells := ⟨1,0,0,19⟩}).holds = false := by decide

-- One endpoint also cannot identify memory. Compare a reset after each cue.
def reset (u : Cue) : State := (u.relational, 0)
theorem sameFirst (u : Cue) : tick .relational (0,0) u = reset u := by
  simp [tick, input, reset]

def quiet : Cue := ⟨0,0⟩
theorem delayed (x : Int) :
    (tick .relational (tick .relational (tick .relational (0,0) ⟨x,x⟩) quiet) quiet).1 = -x ∧
    (reset quiet).1 = 0 := by simp [tick, input, quiet, reset]

namespace Review2024
-- PMID 38695607, Table 1. Label, sample size, female count.
inductive Mode | assumed | varied | other deriving DecidableEq

structure Row where
  label : String
  n : Nat
  women : Nat
  mode : Mode
  marks : Nat

def rows : List Row := [
  ⟨"Connolly99", 29, 22, .other, 2⟩,
  ⟨"Hoglend06", 52, 26, .varied, 0⟩,
  ⟨"Clarkin01", 17, 17, .assumed, 2⟩,
  ⟨"Clarkin07", 90, 83, .assumed, 7⟩,
  ⟨"Doering10", 104, 104, .assumed, 3⟩,
  ⟨"Hoglend93", 43, 29, .varied, 0⟩,
  ⟨"FischerKern15", 92, 92, .assumed, 2⟩,
  ⟨"Milbrath99", 20, 20, .other, 0⟩,
  ⟨"Perez16", 10, 10, .assumed, 2⟩,
  ⟨"Klein03", 21, 14, .other, 2⟩,
  ⟨"Malan76", 30, 16, .other, 1⟩,
  ⟨"Marziali84", 25, 21, .other, 2⟩,
  ⟨"Ogrodniczuk99", 40, 24, .other, 0⟩,
  ⟨"Levy06", 90, 84, .assumed, 2⟩,
  ⟨"Marmar89", 52, 50, .other, 0⟩,
  ⟨"Ryum10", 49, 24, .other, 1⟩,
  ⟨"Piper86", 21, 15, .other, 2⟩,
  ⟨"Piper99", 44, 26, .other, 1⟩,
  ⟨"Sahin18", 106, 106, .assumed, 1⟩,
  ⟨"Piper91", 64, 40, .other, 0⟩,
  ⟨"Schut05", 14, 9, .other, 1⟩]

def total (rs : List Row) := ((rs.map Row.n).sum, (rs.map Row.women).sum)
def withoutSubset := rows.filter fun r => r.label != "FischerKern15"

theorem reproduce : rows.length = 21 ∧ total rows = (1013,832) ∧
    total withoutSubset = (921,740) := by decide +kernel

-- Conditional on the documented subset link. More overlap can only lower these bounds.
theorem ceilings (people women otherRepeats otherFemaleRepeats : Nat)
    (hp : people + otherRepeats = (total withoutSubset).1)
    (hw : women + otherFemaleRepeats = (total withoutSubset).2) :
    people ≤ 921 ∧ women ≤ 740 := by
  rw [reproduce.2.2] at hp hw
  simp only at hp hw
  omega

def marked (rs : List Row) := (rs.filter fun r => r.marks > 0).length
def report (m : Mode) :=
  let rs := rows.filter fun r => r.mode == m
  (marked rs, rs.length)

theorem audit : marked rows = 15 ∧ report .assumed = (7,7) ∧
    report .varied = (0,2) ∧ report .other = (8,12) := by decide +kernel

-- Conditional on every favourable vote having at least one star.
theorem minimumAssumed (a v o : Nat) (totalVotes : a + v + o = 13)
    (hv : v ≤ (report .varied).1) (ho : o ≤ (report .other).1) : 5 ≤ a := by
  rw [audit.2.2.1] at hv
  rw [audit.2.2.2] at ho
  simp only at hv ho
  omega

end Review2024

namespace PooledInterpretations
-- Assuming ordinary rounding of the two session means to hundredths.
def totals (hundredths : Nat) :=
  (List.range 349).filter fun n => Science.rounds n 14 100 hundredths

theorem countCheck : totals 2486 = [348] ∧ totals 229 = [32] ∧
    Science.rounds (348-32) 348 1000 908 = true := by decide +kernel

-- With a common denominator per session and linear residualization,
-- outcome cross-products add. Their sum alone does not give a component sign.
def pooled : Field (Int × Int) Int Prop :=
  ⟨fun _ => True, fun s => s.1 + s.2, fun s => 0 < s.1⟩
theorem ambiguous (k : Int) : pooled.cannotAnswer k := by
  refine ⟨(1,k-1),(-1,k+1),trivial,trivial,?_,?_,?_⟩
  · change 1 + (k-1) = k
    omega
  · change -1 + (k+1) = k
    omega
  · intro h
    change ((0 : Int) < 1) = (0 < (-1 : Int)) at h
    exact (by decide : ¬ ((0 : Int) < -1)) (h ▸ (by decide : (0 : Int) < 1))
end PooledInterpretations

namespace Review2024

-- The linkage is external evidence. Distinct keys need not imply distinct people.
def cohort (label : String) : String :=
  match label with
  | "FischerKern15" => "Doering10"
  | "Levy06" => "Clarkin07"
  | x => x

def groups (rs : List Row) := (rs.map (fun r => cohort r.label)).eraseDups

theorem linked :
    (groups rows).length = 19 ∧
    total (withoutSubset.filter (fun r => r.label != "Levy06")) = (831,656) ∧
    total (withoutSubset.filter (fun r => r.label != "Clarkin07")) = (831,657) := by
  decide +kernel

-- Conditional sensitivity only. Each way to omit two marked entries appears twice.
def stars := rows.filter fun r => r.marks > 0
def tally (score : List Row → Nat) := stars.flatMap fun x =>
  (stars.filter fun y => x.label != y.label).map fun y =>
    score (stars.filter fun z => z.label != x.label && z.label != y.label)

def alternatives := tally fun rs => (groups rs).length
def screened (rs : List Row) := rs.filter fun r => r.mode != .assumed
def retainedVotes := tally fun rs => (screened rs).length

set_option maxHeartbeats 8000000 in
theorem exposureSensitivity :
    (screened rows).length = 14 ∧ (groups (screened rows)).length = 14 ∧
    retainedVotes.length = 210 ∧ retainedVotes.count 6 = 56 ∧
    retainedVotes.count 7 = 112 ∧ retainedVotes.count 8 = 42 ∧
    (screened (stars.filter fun r => r.label != "Schut05" && r.label != "Connolly99")).length = 6 := by
  decide +kernel

set_option maxHeartbeats 8000000 in
theorem possibilities :
    alternatives.length = 210 ∧ alternatives.count 11 = 110 ∧
    alternatives.count 12 = 92 ∧ alternatives.count 13 = 8 := by decide +kernel

theorem adverseOmissions :
    (groups (stars.filter fun r => r.label != "Schut05" && r.label != "Connolly99")).length = 11 := by
  decide +kernel
end Review2024

namespace Review2024
-- Sensitivity to declared eligibility rules, not inferred reviewer votes.
def candidates (exclude : List String) :=
  stars.filter fun r => !exclude.contains r.label

def disputed := ["Piper99", "Schut05", "Connolly99"]

theorem directionalCeilings :
    (screened (candidates ["Piper99"])).length = 7 ∧
    (candidates ["Piper99", "Schut05"]).length = 13 ∧
    (candidates disputed).length = 12 ∧
    (screened (candidates disputed)).length = 5 ∧
    (groups (candidates disputed)).length = 10 := by decide +kernel

-- Every assignment of the headline's 13 votes to starred rows uses a disputed row.
set_option maxHeartbeats 8000000 in
theorem needsAdjudication :
    (tally (fun rs => (rs.filter fun r => disputed.contains r.label).length)).all
      (fun n => n > 0) = true := by decide +kernel
end Review2024

namespace FestHistory

-- Date windows use YYYYMMDD. Do not invent a day for a month-only source.
structure Window where
  earliest : Nat
  latest : Nat

def beforeWindow (a b : Window) : Bool :=
  a.earliest ≤ a.latest && a.latest < b.earliest && b.earliest ≤ b.latest

def start : Window := ⟨19930101,19930131⟩
def meeting : Window := ⟨20050622,20050625⟩
def completion : Window := ⟨20051201,20051231⟩
def paper : Window := ⟨20061001,20061031⟩
def submitted : Window := ⟨20070116,20070116⟩

theorem chronology : beforeWindow start meeting = true ∧
    beforeWindow meeting completion = true ∧ beforeWindow completion paper = true ∧
    beforeWindow paper submitted = true := by decide

inductive Moderator | relations | education | personalityDisorder deriving DecidableEq
open Moderator
def conference := [relations, education, personalityDisorder]
def describedAsPrior := [relations, personalityDisorder]
theorem difference :
    conference.filter (fun x => !describedAsPrior.contains x) = [education] ∧
    describedAsPrior.all conference.contains = true := by decide

-- A later public statement does not date the original decision.
def history : Field Nat Window Bool :=
  ⟨fun chosen => chosen ≤ meeting.earliest, fun _ => meeting, fun chosen => chosen < start.earliest⟩
theorem timingUnknown : history.cannotAnswer meeting := by
  exact ⟨19921201, 20040101, by change 19921201 ≤ 20050622; decide, by change 20040101 ≤ 20050622; decide, rfl, rfl, by decide⟩

end FestHistory
