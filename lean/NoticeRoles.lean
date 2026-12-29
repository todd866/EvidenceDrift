namespace NoticeRoles

-- One row per citing DOI in the intersection. Edges refer to flagged
-- references only. A missing identifier must survive as unresolved.
inductive Edge where
  | target
  | other
  | unresolved
  deriving DecidableEq

def residual (xs : List Edge) := xs.filter (· != .target)

theorem preserveOther (xs : List Edge) (e : Edge) :
    e ∈ residual xs ↔ e ∈ xs ∧ e ≠ .target := by
  simp [residual]

theorem emptyExactly (xs : List Edge) :
    residual xs = [] ↔ ∀ e ∈ xs, e = .target := by
  induction xs with
  | nil => simp [residual]
  | cons x xs ih =>
    unfold residual at *
    cases x <;> simp [ih]

-- The same number of outgoing links is compatible with no residual
-- evidence at all or with any number of other links up to that degree.
theorem anyRemaining (n m : Nat) (h : m ≤ n) :
    ∃ xs : List Edge, xs.length = n ∧ (residual xs).length = m := by
  refine ⟨List.replicate (n-m) .target ++ List.replicate m .other, ?_, ?_⟩
  · simp; omega
  · simp [residual]

def parseEdge (c : Char) : Except String Edge :=
  match c with
  | 'T' => .ok .target
  | 'O' => .ok .other
  | '?' => .ok .unresolved
  | _ => .error "invalid edge"

end NoticeRoles

def main (args : List String) : IO Unit := do
  let [path] := args | throw (IO.userError "expected one edge file")
  let rows ← IO.FS.lines path
  let mut removed := 0
  let mut mixed := 0
  for row in rows do
    if row.isEmpty then throw (IO.userError "missing row")
    let xs ← IO.ofExcept (row.toList.mapM NoticeRoles.parseEdge)
    if (NoticeRoles.residual xs).isEmpty then removed := removed + 1
    else if xs.contains .target then mixed := mixed + 1
  IO.println s!"rows={rows.size} only_targets={removed} mixed_or_unresolved={mixed} remaining={rows.size-removed}"
