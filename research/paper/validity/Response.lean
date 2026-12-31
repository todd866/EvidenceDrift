import Std

namespace Response

-- Counts on a common probability grid. c and t are adverse totals under
-- control and treatment. h is helped, b harmed, d adverse under both, g neither.
def Joint (n c t h b d g : Nat) : Prop :=
  c = h + d ∧ t = b + d ∧ n = h + b + d + g

theorem net {n c t h b d g : Nat} (p : Joint n c t h b d g) :
    c + b = t + h := by
  unfold Joint at p
  omega

theorem sharp (n c t h : Nat) (hc : c ≤ n) (ht : t ≤ n) :
    (∃ b d g, Joint n c t h b d g) ↔ c - t ≤ h ∧ h ≤ min c (n - t) := by
  constructor
  · rintro ⟨b,d,g,p⟩
    unfold Joint at p
    omega
  · intro bound
    refine ⟨t + h - c, c - h, n - t - h, ?_⟩
    unfold Joint
    omega

-- At nondegenerate marginals two populations agree on everything in
-- both observed arms and disagree on both response counts.
theorem ambiguity (n c t : Nat) (hc : 0 < c) (ht : 0 < t)
    (lc : c < n) (lt : t < n) :
    ∃ h b d g h' b' d' g', Joint n c t h b d g ∧
      Joint n c t h' b' d' g' ∧ h < h' ∧ b < b' := by
  obtain ⟨b,d,g,p⟩ := (sharp n c t (c-t) (by omega) (by omega)).2 (by omega)
  obtain ⟨b',d',g',q⟩ := (sharp n c t (min c (n-t)) (by omega) (by omega)).2 (by omega)
  refine ⟨_,_,_,_,_,_,_,_,p,q,?_⟩
  have := net p
  have := net q
  unfold Joint at p q
  omega

-- A policy selects treatment for a whole band. Its event count is
-- identified given both marginals, even though the response counts vary.
def events (take : Bool) (h b d : Nat) := if take then b+d else h+d

theorem samePolicy {n c t h b d g h' b' d' g' : Nat} (take : Bool)
    (p : Joint n c t h b d g) (q : Joint n c t h' b' d' g') :
    events take h b d = events take h' b' d' := by
  unfold Joint at p q
  cases take <;> simp [events] <;> omega

#print axioms sharp
#print axioms ambiguity
#print axioms samePolicy
end Response

namespace Response
-- If one could distinguish the patients specifically helped from all others,
-- treating only those helped leaves d events. The best uniform policy has
-- min c t events. The difference is the smaller discordant cell.
theorem oracleGain {n c t h b d g : Nat} (p : Joint n c t h b d g) :
    min c t = d + min h b := by
  unfold Joint at p
  omega

-- Sharp range of incremental benefit from perfect response information.
theorem gainRange (n c t gain : Nat) (hc : c ≤ n) (ht : t ≤ n) :
    (∃ h b d g, Joint n c t h b d g ∧ min h b = gain) ↔
      gain ≤ min (min c t) (min (n - c) (n - t)) := by
  constructor
  · rintro ⟨h,b,d,g,p,a⟩
    unfold Joint at p
    omega
  · intro bound
    obtain ⟨b,d,g,p⟩ := (sharp n c t (c - t + gain) hc ht).2 (by omega)
    refine ⟨_,_,_,_,p,?_⟩
    unfold Joint at p
    omega

-- Splitting a recorded class can never worsen the optimal uniform-per-class
-- action when true risks are known. It helps strictly only across a reversal.
theorem splitGain (c₁ t₁ c₂ t₂ : Nat) :
    min c₁ t₁ + min c₂ t₂ < min (c₁+c₂) (t₁+t₂) ↔
      (c₁ < t₁ ∧ t₂ < c₂) ∨ (t₁ < c₁ ∧ c₂ < t₂) := by omega

theorem splitWeak (c₁ t₁ c₂ t₂ : Nat) :
    min c₁ t₁ + min c₂ t₂ ≤ min (c₁+c₂) (t₁+t₂) := by omega

#print axioms gainRange
#print axioms splitGain
#print axioms splitWeak
#print axioms oracleGain
end Response
