namespace Ankle

-- Seven disjoint regions of three patient sets, excluding unaffected people.
structure Regions where
  e : Nat
  a : Nat
  r : Nat
  ea : Nat
  er : Nat
  ar : Nat
  ear : Nat

def margins (x : Regions) :=
  (x.e + x.ea + x.er + x.ear, x.a + x.ea + x.ar + x.ear,
   x.r + x.er + x.ar + x.ear)

def affected (x : Regions) := x.e + x.a + x.r + x.ea + x.er + x.ar + x.ear

theorem bounds (x y : Regions) (hx : margins x = (46,15,12))
    (hy : margins y = (11,8,4)) :
    46 ≤ affected x ∧ affected x ≤ 73 ∧ 11 ≤ affected y ∧ affected y ≤ 23 := by
  simp [margins] at hx hy
  unfold affected
  omega

theorem direction (x y : Regions) (hx : margins x = (46,15,12))
    (hy : margins y = (11,8,4)) :
    263 * affected y ≤ 40 * affected x ↔
      (x.ea + x.er + x.ar + x.ear = 0 ∧ y.a + y.r + y.ar = 0) := by
  have h := bounds x y hx hy
  simp [margins] at hx hy
  unfold affected at *
  omega

theorem endpoints :
    ∃ x y u v : Regions, margins x = (46,15,12) ∧ margins y = (11,8,4) ∧
      margins u = margins x ∧ margins v = margins y ∧
      affected x = 73 ∧ affected y = 11 ∧ affected u = 46 ∧ affected v = 23 := by
  exact ⟨⟨46,15,12,0,0,0,0⟩, ⟨3,0,0,4,0,0,4⟩,
         ⟨31,0,0,3,0,0,12⟩, ⟨11,8,4,0,0,0,0⟩, by decide⟩

end Ankle
