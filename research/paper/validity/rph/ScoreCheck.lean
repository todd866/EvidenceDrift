namespace ScoreCheck

-- Upper endpoints of closed age bins, from 90–94 down to 0–4.
-- The open 95+ bin and the unknown-age category contribute zero lower bound.
-- The four lists are digitised counts, not exact patient records.
def menNo := [15,25,44,39,43,31,33,33,22,12,13,7,7,2,1,2,6,0,0]
def menYes := [15,22,39,48,78,65,74,66,91,75,55,52,59,55,50,67,16,14,9]
def womenNo := [66,112,82,50,55,31,21,14,11,4,3,2,1,0,2,0,0,0,0]
def womenYes := [21,32,37,27,21,25,28,33,26,17,25,16,12,12,14,15,5,3,5]

-- From exp(-eta) ≥ (1-eta/16)^16, valid for eta ≤ 16.
-- Verify a ceiling in thousandths for p = 1/(1+exp(-eta)).
-- Use the most positive end of each printed coefficient's rounding band.
def base (a : Nat) (female : Bool) : Nat :=
  if female then 1969400 - 4385*a else 1908550 - 2635*a

def covers (female : Bool) (i tick : Nat) : Bool :=
  let b := base (95-5*i) female
  decide (1000*1600000^16 ≤ tick*(1600000^16 + b^16))

def men := [361,333,305,280,255,233,212,192,174,158,143,129,117,105,95,86,77,70,63]
def women := [642,589,534,479,425,374,326,282,243,207,176,150,126,107,90,76,64,54,45]

theorem ceilings :
    (men.zipIdx.all fun p => covers false p.2 p.1) = true ∧
    (women.zipIdx.all fun p => covers true p.2 p.1) = true := by decide

-- Sum of lower bounds on the predicted complement in thousandths.
def mass (a b ticks : List Nat) (d : Nat) :=
  (((a.zip b).zip ticks).map fun z =>
    ((z.1.1-d) + (z.1.2-d)) * (1000-z.2)).sum

def floorMass (d : Nat) :=
  mass menNo menYes men d + mass womenNo womenYes women d

theorem certificate :
    floorMass 0 = 1512713 ∧ floorMass 3 = 1361665 ∧ floorMass 4 = 1316058 ∧
    floorMass 1 = 1459988 := by
  decide

theorem incompatible (observed predicted : Nat)
    (h : observed ≤ 1336) (p : floorMass 3 ≤ predicted) :
    observed*1000 + 25665 ≤ predicted := by
  have := certificate.2.1
  omega

-- Deleting a case can remove at most one unit of complement probability.
-- Deleting a noncase also lowers the observed complement count by one.
theorem deletions (cases noncases remaining : Nat)
    (total : remaining + noncases ≤ 1336)
    (fit : floorMass 3 ≤ 1000*(remaining+cases+noncases)) :
    26 ≤ cases := by
  have := certificate.2.1
  omega

theorem tighter (cases noncases remaining : Nat)
    (total : remaining + noncases ≤ 1336)
    (fit : floorMass 1 ≤ 1000*(remaining+cases+noncases)) :
    124 ≤ cases := by
  have := certificate.2.2.2
  omega

end ScoreCheck
