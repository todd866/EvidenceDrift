import Std
namespace Coast

-- PP13B Table 5. The three binary indicators are mixed habitat,
-- 1–2 km band, and dense occupation. The remaining rows include
-- low and moderate occupation. coast_check.py verifies this reduction.
structure Layer where
  mixed : Bool
  band : Bool
  dense : Bool
  deriving DecidableEq

def layers := List.replicate 3 (Layer.mk true true true) ++
              List.replicate 13 (Layer.mk false false false)

-- Competing exact rules, restricted to predicting the dense label.
def fit (rule : Bool → Bool → Bool) (x : Layer) :=
  rule x.mixed x.band == x.dense

def habitat (m : Bool) (_ : Bool) := m
def distance (_ : Bool) (b : Bool) := b

theorem indistinguishable :
    layers.all (fit habitat) ∧ layers.all (fit distance) := by decide

theorem separates (x : Layer) :
    fit habitat x ≠ fit distance x ↔ x.mixed ≠ x.band := by
  obtain ⟨m,b,d⟩ := x
  cases m <;> cases b <;> cases d <;> decide

-- Table 3 supplies a discordant row (Truncation Fill), without the
-- Table 5 outcome. Its lithic density is below two dense layers
-- but exceeds the third, so a simple threshold cannot label it.
theorem noLithicCut (k : Nat) :
    ¬ (k ≤ 75 ∧ 2863 < k) := by omega
end Coast
