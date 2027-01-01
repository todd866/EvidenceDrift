namespace Drowned
-- At most 19 mixed-period and 113 undated settlement records can join the six.
theorem countFloor (earlier later : Nat) (m : 160 ≤ earlier)
    (n : later ≤ 6 + 19 + 113) : later + 22 ≤ earlier := by omega

-- x mixed-period settlements and y other mixed-period records assigned earlier.
-- k further undated settlements enter the later period. Cleared share margin.
def margin (x y k : Int) :=
    (160+x)*(161-x-y+k) - (25-x+k)*(683+x+y)

theorem nineSafe : ∀ x : Fin 20, ∀ y : Fin 21,
    ∀ k : Fin 10, 0 < margin x.val y.val k.val := by native_decide

theorem tenReverse : margin 0 20 10 < 0 := by decide
end Drowned
