import Std
namespace Digging

theorem reach (a b distance radius : Nat)
    (triangle : distance ≤ a + b) (nearA : a ≤ radius) (nearB : b ≤ radius) :
    distance ≤ 2 * radius := by omega

-- Deleting any plot outside one optimal pair leaves that optimum available.
theorem outside {Site : Type} (score : Site → Site → Nat) (a b lost : Site)
    (best : ∀ i j, score i j ≤ score a b) (ha : a ≠ lost) (hb : b ≠ lost) :
    ∃ i j, i ≠ lost ∧ j ≠ lost ∧ score i j = score a b ∧
      ∀ x y, score x y ≤ score i j :=
  ⟨a,b,ha,hb,rfl,best⟩
end Digging
