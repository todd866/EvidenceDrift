import Results
open Science

-- Rows predicted nonresponse and response, columns actual nonresponse and response.
def countries : List (List Nat) :=
  [[4,7,8,16],[10,10,14,23],[8,1,8,8],[16,10,20,20],[32,24,56,77]]

theorem pooled : countries.foldl (List.zipWith (· + ·)) [0,0,0,0] =
    [70,52,106,144] := by decide

-- S3. Ordinary accuracy rounds to 57.53%. Balanced accuracy does not.
theorem label :
    rounds (70+144) 372 10000 5753 = true ∧
    rounds (70*196+144*176) (2*176*196) 10000 5662 = true ∧
    rounds (70*196+144*176) (2*176*196) 10000 5753 = false := by decide

theorem enrichment : 70*372 > 122*176 := by decide

-- A new fixed action added to usual care, never harming a responder.
-- Even give the analyst its total number of rescues under universal use.
structure Rescue where
  flagged : Nat
  others : Nat

def targeting : Field Rescue Nat Bool where
  possible x := x.flagged ≤ 70 ∧ x.others ≤ 106
  record x := x.flagged + x.others
  question x := decide (372*x.flagged > 122*(x.flagged+x.others))

theorem verdict : targeting.cannotAnswer 40 :=
  ⟨⟨40,0⟩, ⟨0,40⟩, by simp [targeting], by simp [targeting], rfl, rfl, by decide⟩

-- Even non-extreme allocations reverse the decision.
theorem adjacent : targeting.cannotAnswer 40 :=
  ⟨⟨14,26⟩, ⟨13,27⟩, by simp [targeting], by simp [targeting], rfl, rfl, by decide⟩

-- Sharp boundary under this no-harm model. At 158 rescues even the
-- worst allocation must favor targeting, since only 106 failures are outside.
theorem forced (x : Rescue) (possible : targeting.possible x)
    (many : 158 ≤ targeting.record x) : targeting.question x = true := by
  simp [targeting] at possible many ⊢
  omega

theorem lastAmbiguous : targeting.cannotAnswer 157 :=
  ⟨⟨51,106⟩, ⟨52,105⟩, by simp [targeting], by simp [targeting], rfl, rfl, by decide⟩

theorem sensitivity :
    rounds 70 176 10000 3977 = true ∧ rounds 70 176 10000 3987 = false := by decide
