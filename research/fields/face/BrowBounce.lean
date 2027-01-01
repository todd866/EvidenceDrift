-- Centre the contact work across one discrete velocity update.
-- m is mass and j is the magnitude of the opposing impulse.
theorem objectWork (m v w j : Int) (balance : m*v = m*w + j) :
    m*v*v = m*w*w + j*(v+w) := by
  have h1 := congrArg (fun x => x*v) balance
  have h2 := congrArg (fun x => x*w) balance
  grind
