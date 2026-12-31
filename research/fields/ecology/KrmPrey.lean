import Std
namespace KrmPrey

-- Missing outcomes within analysed fragments. Use cross products.
theorem earlier (x y : Nat) (hx : x ≤ 16) :
    (53+x)*2970 < (383+y)*1048 := by omega

theorem upper (x : Nat) :
    383*822 < (44+x)*2970 ↔ 63 ≤ x := by omega

-- At most 83 omitted denominators across the three middle layers.
theorem layers (a b c : Nat) (h : a+b+c ≤ 83) :
    160*(957-b) < 128*(1374-a) ∧
    128*(639-c) < 95*(957-b) := by omega

theorem plot (n : Nat) (cut : 23400 ≤ 16*n) (percussion : 20*n ≤ 27700) :
    False := by omega
end KrmPrey
