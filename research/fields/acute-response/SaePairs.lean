import Std

namespace SaePairs

-- a,b,c,d count people with exactly 1,2,3,4 distinct labels.
-- The total of pairwise intersections weights a row by choose(load,2).
theorem residual (a b c d e f g h : Nat)
    (affected : a+b+c+d = e+f+g+h)
    (terms : a+2*b+3*c+4*d = e+2*f+3*g+4*h)
    (pairs : b+3*c+6*d = f+3*g+6*h) :
    b+c+d+h = f+g+h+d := by omega

theorem cap_three (a b c e f g : Nat)
    (affected : a+b+c = e+f+g)
    (terms : a+2*b+3*c = e+2*f+3*g)
    (pairs : b+3*c = f+3*g) :
    b+c = f+g := by omega

-- With a four-label cap, the sum of triple intersections fixes the remainder.
theorem add_triples (a b c d e f g h : Nat)
    (affected : a+b+c+d = e+f+g+h)
    (terms : a+2*b+3*c+4*d = e+2*f+3*g+4*h)
    (pairs : b+3*c+6*d = f+3*g+6*h)
    (triples : c+4*d = g+4*h) :
    b+c+d = f+g+h := by omega

end SaePairs
