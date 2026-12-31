import Std
namespace Persistence

-- Each age bin exchanges the same fraction in both directions.
-- Inputs are nonnegative counts, outputs are in hundredths of a person.
theorem transfer (a b : Nat) :
    (99*a + b) + (99*b + a) = 100*(a+b) := by omega

-- Thresholds expressed in half-person units.
theorem local_low (a b : Nat) (regional : a+b < 50) :
    a < 25 ∨ b < 25 := by omega

-- On a shared path, halving only the survival part leaves
-- twice the next census above the unshocked census whenever births occur.
theorem shock (survivors births : Nat) (positive : 0 < births) :
    survivors + births < survivors + 2 * births := by omega

-- When both sites see the same proportional loss, the combined
-- population falls below twice a local target iff the equal site does.
theorem equal_sites (a target : Nat) : a+a < 2*target ↔ a < target := by omega

-- Shared environmental histories can change the risk comparison
-- without changing the number of people who originally arrived.
theorem discordant (single split saved added common : Nat)
    (a : single = common + saved) (b : split = common + added) :
    split < single ↔ added < saved := by omega
end Persistence
