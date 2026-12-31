-- The same control IDs contribute once per dose to the grand total.
theorem extraRows (a b rest : Nat) :
    (3*a+2*b+rest) - (a+b+rest) = 2*a+b := by omega

theorem audit :
    2*175+185 = 535 ∧ 1567-535 = 1032 ∧
    322-(2*34+33) = 221 ∧ 522-(2*51+63) = 357 ∧
    436-56-60+55+59 = 434 ∧ 221-33+34 = 222 := by decide
