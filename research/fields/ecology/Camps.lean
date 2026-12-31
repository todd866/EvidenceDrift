import Std
namespace Camps

-- Higher intercamp density, lower mean number of intercamp partners.
theorem reversal : 201*1069 > 296*362 ∧ 402*53 < 592*37 := by decide

-- The two means differ by less than a third of a partner.
theorem close : 3*(592*37-402*53) < 37*53 := by decide

-- Known bounds on twice the two medians in the 25 km split.
theorem mobile (near far : Nat) (a : near ≤ 70) (b : 75 ≤ far) :
    near+5 ≤ far := by omega
end Camps
