-- x,u and y,v are shares and misses among hunters and bystanders.
-- With unit loss, always predict bystander. At double loss for missing
-- a hunter, the two outcomes call for opposite predictions.
theorem tai_decision (x u y v : Nat)
    (h1 : 193*(x+u) ≤ 200*x) (h2 : 200*x < 195*(x+u))
    (b1 : 139*(y+v) ≤ 200*y) (b2 : 200*y < 141*(y+v))
    (a1 : 159*(x+u+y+v) ≤ 200*(x+y))
    (a2 : 200*(x+y) < 161*(x+u+y+v)) :
    x < y ∧ y < 2*x ∧ 9*u < v := by omega
