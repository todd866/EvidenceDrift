namespace KamWater

-- Extra E flakes have other scars, extra D flakes are convergent.
private theorem bounded :
    ∀ e d : Fin 22, e.val + d.val < 22 →
    (3 + d.val) * (14 + e.val) < 7 * (39 + d.val) := by
  decide +kernel

theorem minimum (e d : Nat)
    (h : 7 * (39 + d) ≤ (3 + d) * (14 + e)) : 22 ≤ e + d := by
  by_cases small : e + d < 22
  · have less : (3 + d) * (14 + e) < 7 * (39 + d) :=
      bounded ⟨e, by omega⟩ ⟨d, by omega⟩ small
    omega
  · omega

theorem witness : 7 * (39 + 15) = (3 + 15) * (14 + 7) := by decide
end KamWater
