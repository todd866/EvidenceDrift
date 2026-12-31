import Reliance

open Reliance ClaimTransport

namespace mortality
-- MED 22972110 and 29025194, reported hundredths
def lower (v : Bool) : Int := if v then 70 else 71
def point (v : Bool) : Int := if v then 83 else 94
def upper (v : Bool) : Int := if v then 99 else 123
theorem point_above : Exact forget (fun v => point v > 100) ∧ (∀ v : Bool, ¬ (fun v => point v > 100) v) := by rw [survives]; decide
theorem point_below : Exact forget (fun v => point v < 100) ∧ (∀ v : Bool,  (fun v => point v < 100) v) := by rw [survives]; decide
theorem interval_above : Exact forget (fun v => lower v > 100) ∧ (∀ v : Bool, ¬ (fun v => lower v > 100) v) := by rw [survives]; decide
theorem interval_below : ¬ Exact forget (fun v => upper v < 100) := by rw [survives]; decide
theorem magnitude : ¬ (point false = point true) := by decide
theorem bounds (t : Int) : ((∀ v : Bool, lower v > t) ↔ 70 > t) ∧ ((∀ v : Bool, upper v < t) ↔ 123 < t) := by
  simp [lower, upper] <;> omega
end mortality

namespace weight
-- MED 27155888 and 35658821, reported hundredths
def lower (v : Bool) : Int := if v then 130 else 123
def point (v : Bool) : Int := if v then 176 else 181
def upper (v : Bool) : Int := if v then 222 else 240
theorem point_above : Exact forget (fun v => point v > 0) ∧ (∀ v : Bool,  (fun v => point v > 0) v) := by rw [survives]; decide
theorem point_below : Exact forget (fun v => point v < 0) ∧ (∀ v : Bool, ¬ (fun v => point v < 0) v) := by rw [survives]; decide
theorem interval_above : Exact forget (fun v => lower v > 0) ∧ (∀ v : Bool,  (fun v => lower v > 0) v) := by rw [survives]; decide
theorem interval_below : Exact forget (fun v => upper v < 0) ∧ (∀ v : Bool, ¬ (fun v => upper v < 0) v) := by rw [survives]; decide
theorem magnitude : ¬ (point false = point true) := by decide
theorem bounds (t : Int) : ((∀ v : Bool, lower v > t) ↔ 123 > t) ∧ ((∀ v : Bool, upper v < t) ↔ 240 < t) := by
  simp [lower, upper] <;> omega
end weight

namespace length
-- MED 27155888 and 35658821, reported hundredths
def lower (v : Bool) : Int := if v then 8 else 7
def point (v : Bool) : Int := if v then 11 else 12
def upper (v : Bool) : Int := if v then 15 else 17
theorem point_above : Exact forget (fun v => point v > 0) ∧ (∀ v : Bool,  (fun v => point v > 0) v) := by rw [survives]; decide
theorem point_below : Exact forget (fun v => point v < 0) ∧ (∀ v : Bool, ¬ (fun v => point v < 0) v) := by rw [survives]; decide
theorem interval_above : Exact forget (fun v => lower v > 0) ∧ (∀ v : Bool,  (fun v => lower v > 0) v) := by rw [survives]; decide
theorem interval_below : Exact forget (fun v => upper v < 0) ∧ (∀ v : Bool, ¬ (fun v => upper v < 0) v) := by rw [survives]; decide
theorem magnitude : ¬ (point false = point true) := by decide
theorem bounds (t : Int) : ((∀ v : Bool, lower v > t) ↔ 7 > t) ∧ ((∀ v : Bool, upper v < t) ↔ 17 < t) := by
  simp [lower, upper] <;> omega
end length

namespace head
-- MED 27155888 and 35658821, reported hundredths
def lower (v : Bool) : Int := if v then 3 else 4
def point (v : Bool) : Int := if v then 6 else 8
def upper (v : Bool) : Int := if v then 8 else 12
theorem point_above : Exact forget (fun v => point v > 0) ∧ (∀ v : Bool,  (fun v => point v > 0) v) := by rw [survives]; decide
theorem point_below : Exact forget (fun v => point v < 0) ∧ (∀ v : Bool, ¬ (fun v => point v < 0) v) := by rw [survives]; decide
theorem interval_above : Exact forget (fun v => lower v > 0) ∧ (∀ v : Bool,  (fun v => lower v > 0) v) := by rw [survives]; decide
theorem interval_below : Exact forget (fun v => upper v < 0) ∧ (∀ v : Bool, ¬ (fun v => upper v < 0) v) := by rw [survives]; decide
theorem magnitude : ¬ (point false = point true) := by decide
theorem bounds (t : Int) : ((∀ v : Bool, lower v > t) ↔ 3 > t) ∧ ((∀ v : Bool, upper v < t) ↔ 12 < t) := by
  simp [lower, upper] <;> omega
end head

namespace infection
-- MED 15495077 and 25218725, reported hundredths
def lower (v : Bool) : Int := if v then 61 else 61
def point (v : Bool) : Int := if v then 83 else 83
def upper (v : Bool) : Int := if v then 113 else 113
theorem point_above : Exact forget (fun v => point v > 100) ∧ (∀ v : Bool, ¬ (fun v => point v > 100) v) := by rw [survives]; decide
theorem point_below : Exact forget (fun v => point v < 100) ∧ (∀ v : Bool,  (fun v => point v < 100) v) := by rw [survives]; decide
theorem interval_above : Exact forget (fun v => lower v > 100) ∧ (∀ v : Bool, ¬ (fun v => lower v > 100) v) := by rw [survives]; decide
theorem interval_below : Exact forget (fun v => upper v < 100) ∧ (∀ v : Bool, ¬ (fun v => upper v < 100) v) := by rw [survives]; decide
theorem magnitude :  (point false = point true) := by decide
theorem bounds (t : Int) : ((∀ v : Bool, lower v > t) ↔ 61 > t) ∧ ((∀ v : Bool, upper v < t) ↔ 113 < t) := by
  simp [lower, upper] <;> omega
end infection

namespace death
-- MED 30284724 and 33118160, reported hundredths
def lower (v : Bool) : Int := if v then 51 else 51
def point (v : Bool) : Int := if v then 77 else 77
def upper (v : Bool) : Int := if v then 118 else 118
theorem point_above : Exact forget (fun v => point v > 100) ∧ (∀ v : Bool, ¬ (fun v => point v > 100) v) := by rw [survives]; decide
theorem point_below : Exact forget (fun v => point v < 100) ∧ (∀ v : Bool,  (fun v => point v < 100) v) := by rw [survives]; decide
theorem interval_above : Exact forget (fun v => lower v > 100) ∧ (∀ v : Bool, ¬ (fun v => lower v > 100) v) := by rw [survives]; decide
theorem interval_below : Exact forget (fun v => upper v < 100) ∧ (∀ v : Bool, ¬ (fun v => upper v < 100) v) := by rw [survives]; decide
theorem magnitude :  (point false = point true) := by decide
theorem bounds (t : Int) : ((∀ v : Bool, lower v > t) ↔ 51 > t) ∧ ((∀ v : Bool, upper v < t) ↔ 118 < t) := by
  simp [lower, upper] <;> omega
end death

namespace eskd
-- MED 30284724 and 33118160, reported hundredths
def lower (v : Bool) : Int := if v then 73 else 73
def point (v : Bool) : Int := if v then 105 else 105
def upper (v : Bool) : Int := if v then 153 else 153
theorem point_above : Exact forget (fun v => point v > 100) ∧ (∀ v : Bool,  (fun v => point v > 100) v) := by rw [survives]; decide
theorem point_below : Exact forget (fun v => point v < 100) ∧ (∀ v : Bool, ¬ (fun v => point v < 100) v) := by rw [survives]; decide
theorem interval_above : Exact forget (fun v => lower v > 100) ∧ (∀ v : Bool, ¬ (fun v => lower v > 100) v) := by rw [survives]; decide
theorem interval_below : Exact forget (fun v => upper v < 100) ∧ (∀ v : Bool, ¬ (fun v => upper v < 100) v) := by rw [survives]; decide
theorem magnitude :  (point false = point true) := by decide
theorem bounds (t : Int) : ((∀ v : Bool, lower v > t) ↔ 73 > t) ∧ ((∀ v : Bool, upper v < t) ↔ 153 < t) := by
  simp [lower, upper] <;> omega
end eskd
