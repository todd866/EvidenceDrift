import Std

namespace RevelClock

/-- State after sequential removals. n/q is Kaplan-Meier survival,
r still at risk, d events and c censorings. Process events before censors
at equal times. All participants enter at the start. -/
inductive Trace (N : Nat) : Nat → Nat → Nat → Nat → Nat → Prop where
  | start : Trace N 1 1 N 0 0
  | event {n q r d c} : Trace N n q (r+1) d c →
      Trace N (n*r) (q*(r+1)) r (d+1) c
  | censor {n q r d c} : Trace N n q (r+1) d c →
      Trace N n q r d (c+1)

theorem bound {N n q r d c} (h : Trace N n q r d c) :
    r + d + c = N ∧ 0 < q ∧ n ≤ q ∧ q*r ≤ n*(r+d) := by
  induction h with
  | start => simp
  | @event n q r d c _ ih =>
    obtain ⟨hs,hq,hn,hb⟩ := ih
    refine ⟨by omega, Nat.mul_pos hq (by omega), Nat.mul_le_mul hn (by omega), ?_⟩
    have e := Nat.mul_le_mul_right r hb
    rw [show r+(d+1) = r+1+d by omega, Nat.mul_right_comm n r (r+1+d)]
    exact e
  | @censor n q r d c _ ih =>
    obtain ⟨hs,hq,hn,hb⟩ := ih
    rw [Nat.mul_succ, show r+1+d = r+d+1 by omega, Nat.mul_succ] at hb
    exact ⟨by omega, hq, hn, by omega⟩

theorem atHalf {N n q r d c total} (h : Trace N n q r d c)
    (half : 2*n ≤ q) (events : d ≤ total) : N ≤ c + 2*total := by
  obtain ⟨hs,hq,_,hb⟩ := bound h
  have h1 := Nat.mul_le_mul_right (r+d) half
  rw [Nat.mul_assoc] at h1
  have h2 := Nat.mul_le_mul_left 2 hb
  rw [← Nat.mul_assoc, Nat.mul_comm 2 q, Nat.mul_assoc] at h2
  have h3 : q*(2*r) ≤ q*(r+d) := Nat.le_trans h2 h1
  have h4 := Nat.le_of_mul_le_mul_left h3 hq
  omega

theorem missedDeaths {both deathOnly declineOnly deaths declines : Nat}
    (a : both + deathOnly = deaths) (b : both + declineOnly = declines) :
    deaths - declines ≤ deathOnly := by omega

example {n q r d c : Nat} (h : Trace 628 n q r d c)
    (half : 2*n ≤ q) (events : d ≤ 180) : 268 ≤ c := by
  have := atHalf h half events
  omega

example {n q r d c : Nat} (h : Trace 625 n q r d c)
    (half : 2*n ≤ q) (events : d ≤ 178) : 269 ≤ c := by
  have := atHalf h half events
  omega

end RevelClock
