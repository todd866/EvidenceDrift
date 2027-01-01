namespace CountBound
-- Synthetic witnesses only. Scores are (before, after), sorted by improvement.
def ageT : List (List Int) := [[25,32,33,33,35,62,63,63,63,63,64,64,64,64,64,64],
  [18,19,34,56,56,57,59,61,61,61,61,61,61,61,63,67],
  [19,23,54,54,54,54,54,54,54,54,54,54,57,57,80,80],
  [22,24,38,38,54,54,54,54,60,61,61,62,64,67,67,76],
  [30,30,30,35,38,59,59,59,59,59,59,59,69,69,69,73],
  [38,38,38,38,38,38,38,57,57,57,57,69,71,71,75,76],
  [19,23,43,51,51,51,51,51,51,57,66,67,68,68,69,70],
  [38,38,38,38,38,38,38,44,63,68,68,68,69,69,70,71],
  [28,38,38,38,38,38,40,64,66,66,66,67,67,67,67,68],
  [19,37,37,38,38,47,51,65,65,65,65,65,65,66,66,67],
  [31,34,34,34,35,38,65,65,65,65,65,65,65,65,65,65]]
def ageC : List (List Int) := [[30,44,44,51,52,62,63,63,63,63,64,64,64,64,64,64],
  [40,40,48,57,57,57,57,57,57,58,59,60,61,62,63,86],
  [40,44,50,51,54,54,54,54,57,61,61,61,61,61,73,83],
  [38,38,38,57,57,57,57,59,63,63,64,64,64,65,67,68],
  [38,38,38,57,57,59,59,59,59,60,64,64,65,67,67,68],
  [30,40,54,54,54,54,57,60,60,60,63,65,65,66,68,69],
  [30,51,52,52,52,52,52,52,60,63,66,66,67,67,67,70],
  [38,38,45,54,54,54,54,57,57,65,66,67,67,67,67,69],
  [34,39,44,54,55,55,55,63,65,65,65,65,65,65,65,65],
  [29,50,50,51,51,51,52,65,65,65,65,65,65,65,65,65],
  [40,43,43,46,47,50,65,65,65,65,65,65,65,65,65,65]]
def t9 : List (Int × Int) := [(2,1),(6,3),(13,9),(13,9),(13,9),(13,9),(16,11),(8,2),(15,9),(16,6),(16,6),(17,7),(17,7),(17,7),(17,7),(19,8)]
def c9 : List (Int × Int) := [(7,10),(6,8),(6,8),(10,12),(15,17),(16,18),(1,2),(10,7),(17,13),(18,14),(11,6),(13,8),(14,9),(14,9),(14,9),(14,9)]
def t10 : List (Int × Int) := [(10,6),(10,6),(10,6),(10,6),(10,6),(10,6),(15,11),(5,0),(12,7),(17,12),(14,4),(17,6),(19,8),(19,8),(20,9),(20,9)]
def c10 : List (Int × Int) := [(1,5),(17,20),(8,10),(8,10),(8,10),(8,10),(18,15),(9,5),(11,7),(14,10),(15,11),(17,13),(17,13),(9,4),(13,8),(13,8)]

def fits (xs : List Int) (m s : Int) : Bool :=
  let u := xs.sum
  let v := (xs.map fun x => x*x).sum
  let w := 40000*(16*v-u*u)
  decide (xs.length = 16 ∧ (2*m-1)*16 ≤ 200*u ∧ 200*u ≤ (2*m+1)*16 ∧
    240*(2*s-1)^2 ≤ w ∧ w ≤ 240*(2*s+1)^2)


def ages (rows : List (List Int)) (m s : Int) : Bool :=
  rows.length == 11 && rows.zipIdx.all fun (xs,k) =>
    fits xs m s && (xs.filter (· ≥ 65)).length == k

def changes (ps : List (Int × Int)) := ps.map fun p => p.1 - p.2
def trial (ps : List (Int × Int)) (a b c d e f : Int) : Bool :=
  fits (ps.map Prod.fst) a b && fits (ps.map Prod.snd) c d &&
  fits (changes ps) e f

set_option maxRecDepth 8192
set_option maxHeartbeats 4000000
theorem ages_fit : ages ageT 5350 1539 ∧ ages ageC 5744 1029 := by decide +kernel
theorem scores_fit :
    [t9,t10].all (fun p => trial p 1363 462 688 278 675 330) ∧
    [c9,c10].all (fun p => trial p 1163 467 994 406 169 342) := by decide +kernel

-- Cross-multiply sample means to avoid integer division.
def both (k j : Nat) : Bool :=
  let t := changes (if k == 10 then t10 else t9)
  let c := changes (if j == 10 then c10 else c9)
  decide ((t.take k).sum * (j : Int) < (c.reverse.take j).sum * (k : Int) ∧
          (t.reverse.take k).sum * (j : Int) > (c.take j).sum * (k : Int))
def counts := List.range' 1 10
theorem grid : counts.all (fun k => counts.all (fun j =>
    (k == 10 && j == 10) || both k j)) := by decide +kernel

-- Arithmetic for the finite-sample subset bound in the note.
theorem eleven : 75 * 15395^2 < 176 * (65000 - 53505)^2 ∧
    75 * 10295^2 < 176 * (65000 - 57445)^2 := by decide
theorem ten : 4 * (6745 - 1695) > 3 * (3305 + 3425) := by decide
end CountBound
