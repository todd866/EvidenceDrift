import Std
namespace Mnasra
-- Two points in one original patch, each displaced by at most drift,
-- can be separated by at most diameter + twice drift (triangle inequality).
theorem distinct_patches {α β : Type} (patch : α → β) (gap : α → α → Nat)
    (diameter drift : Nat) (xs : List α)
    (within : ∀ i j, patch i = patch j → gap i j ≤ diameter + 2 * drift)
    (apart : xs.Pairwise (fun i j => diameter + 2 * drift < gap i j)) :
    (xs.map patch).Nodup ∧ (xs.map patch).length = xs.length := by
  constructor
  · rw [List.Nodup, List.pairwise_map]
    exact apart.imp (fun {i j} h eq => Nat.not_lt_of_ge (within i j eq) h)
  · exact List.length_map patch
end Mnasra
