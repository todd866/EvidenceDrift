-- Any gathering crossing a partition with a supplier can be replaced
-- for this cut by a meeting of the supplier and one opposite member.
theorem pairAcross {α : Type} (present : α → Prop) (side : α → Prop)
    (carrier a b : α) (ha : present a) (hb : present b)
    (left : side a) (right : ¬ side b) :
    ∃ guest, present guest ∧ (side carrier ↔ ¬ side guest) := by
  by_cases h : side carrier
  · exact ⟨b, hb, iff_of_true h right⟩
  · exact ⟨a, ha, iff_of_false h (fun hn => hn left)⟩

-- A pair needs four half-rations.
theorem pairLoad : 3 < 2 * 2 ∧ 4 = 2 * 2 := by decide
