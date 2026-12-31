import Std
namespace WanPath

-- Holding the difference at 0.8 and the SD at 5.59 (hundredths),
-- even the uncorrected magnitude is smaller than 0.15.
theorem scale : 80 * 100 < 15 * 559 := by decide

-- With a mean difference rounded from two one-decimal means, allow
-- 0.9 and round the SD down to 5.58. A 2.76 SMD is still impossible.
theorem incompatible (gap sd : Nat) (a : gap ≤ 90) (b : 558 ≤ sd) :
    gap * 100 < 276 * sd := by omega

-- Of eight rows, even if each of the other seven represented its own
-- randomized trial, one registry leaves fewer than eight.
theorem ceiling (trials other : Nat) (h : trials + other = 8)
    (registry : 1 ≤ other) : trials ≤ 7 := by omega
end WanPath
