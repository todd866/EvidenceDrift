import Std
namespace CountReuse

-- Is an originating claim represented anywhere in this list of reports?
def Supported {Claim Report : Type} (derives : Report → Claim → Prop)
    (reports : List Report) (claim : Claim) :=
  ∃ r ∈ reports, derives r claim

-- Adding a report that only repeats covered claims cannot expand coverage.
theorem redundant {C R : Type} (d : R → C → Prop) (rs : List R) (new : R)
    (covered : ∀ c, d new c → Supported d rs c) (c : C) :
    Supported d (new :: rs) c ↔ Supported d rs c := by
  constructor
  · rintro ⟨r, hr, hd⟩
    rcases List.mem_cons.mp hr with h | h
    · subst r
      exact covered c hd
    · exact ⟨r,h,hd⟩
  · rintro ⟨r,h,hd⟩
    exact ⟨r,List.mem_cons.mpr (.inr h),hd⟩

-- Even allocating all plotted participants to surgery cannot produce 468.
theorem infeasible (treated : Nat) (h : treated ≤ 202 + 152) :
    treated < 468 := by omega
end CountReuse
