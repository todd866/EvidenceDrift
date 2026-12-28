/- Even a flag that never disappears can be recorded late. Times are
ordered ticks. The published notice date can precede the first tick
at which this particular index displays the flag. -/
namespace NoticeHistory

def flag (appears time : Nat) : Bool := decide (appears ≤ time)

def terminal (notice appears stop : Nat) : Nat × Bool :=
  (notice, flag appears stop)

theorem delayed (notice early cutoff late stop : Nat)
    (h₁ : notice ≤ early) (h₂ : early ≤ cutoff)
    (h₃ : cutoff < late) (h₄ : late ≤ stop) :
    terminal notice early stop = terminal notice late stop ∧
    ¬ ∃ read : Nat × Bool → Bool, ∀ t : Nat, notice ≤ t → t ≤ stop →
      read (terminal notice t stop) = flag t cutoff := by
  have he : early ≤ stop := by omega
  have same : terminal notice early stop = terminal notice late stop := by
    simp [terminal, flag, he, h₄]
  refine ⟨same, ?_⟩
  rintro ⟨read, works⟩
  have a := works early h₁ he
  have b := works late (by omega) h₄
  rw [same, b] at a
  have later : ¬ late ≤ cutoff := by omega
  simp [flag, later, h₂] at a

theorem fiveTicks :
    ¬ ∃ read : Nat × Bool → Bool, ∀ t : Nat, 1 ≤ t → t ≤ 5 →
      read (terminal 1 t 5) = flag t 3 :=
  (delayed 1 2 3 4 5 (by decide) (by decide) (by decide) (by decide)).2

/- A trustworthy snapshot stores exactly one additional bit for that cutoff. -/
theorem oneBit :
    ∃ read : (Nat × Bool) × Bool → Bool, ∀ (notice t cutoff stop : Nat) (bit : Bool),
      bit = flag t cutoff → read (terminal notice t stop, bit) = flag t cutoff := by
  exact ⟨Prod.snd, fun _ _ _ _ _ correct => correct⟩

end NoticeHistory
