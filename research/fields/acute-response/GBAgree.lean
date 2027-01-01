import Std
namespace GBAgree
/- At a fixed risk set, a is the number treated, n total at risk,
   b treated events, d total events. k of N recommendations are
   positive. Each patient has the same marginal probability k/N.
   Expected agreement counts below are multiplied by N. -/
def scaled (N k a n : Int) := k*a + (N-k)*(n-a)

theorem riskTerm (N k a n b d : Int) :
    n * scaled N k b d - d * scaled N k a n =
    (2*k-N) * (n*b - d*a) := by
  unfold scaled
  grind

/- After clearing denominators, the common factor survives summation.
   Weights can include a common denominator divided by the risk size. -/
structure Risk where
  a : Int
  n : Int
  b : Int
  d : Int
  w : Int

theorem score (N k : Int) (rows : List Risk) :
    (rows.map (fun r => r.w * (r.n * scaled N k r.b r.d -
       r.d * scaled N k r.a r.n))).sum =
    (2*k-N) * (rows.map (fun r => r.w * (r.n*r.b-r.d*r.a))).sum := by
  induction rows with
  | nil => simp
  | cons r rs ih =>
    simp only [List.map_cons, List.sum_cons]
    rw [ih, riskTerm]
    grind
end GBAgree
