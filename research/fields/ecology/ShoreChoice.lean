-- One cell, four homes in order. A traveller needs any reachable other home.
def chainAccess (c m h d : Bool) :=
  [c && m, m && (c || h), h && (m || d), d && h]

def openAccess (c m h d : Bool) :=
  [c && (m || h || d), m && (c || h || d),
   h && (c || m || d), d && (c || m || h)]

def gap (c m h d : Bool) :=
  (c && !m && (h || d)) || ((c || m) && !h && d)

theorem access_iff_no_gap : ∀ c m h d : Bool,
    chainAccess c m h d = openAccess c m h d ↔ gap c m h d = false := by
  decide
