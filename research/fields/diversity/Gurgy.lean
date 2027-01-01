import Std
namespace Gurgy

/-- Count a link once per patch containing it. Within a fully recovered
group every pair is linked. These counts use doubled weights to split ties. -/
theorem partial_majority (links complete2 complete3 complete4 complete5 partialLinks : Nat)
    (account : links = complete2 + 3*complete3 + 6*complete4 + 10*complete5 + partialLinks)
    (total : links = 234) (two : complete2 = 38) (three : complete3 = 6)
    (four : complete4 = 0) (five : complete5 = 4) :
    partialLinks = 138 ∧ 2*partialLinks > links := by omega

end Gurgy
