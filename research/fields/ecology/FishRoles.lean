namespace FishRoles

-- Partition into successful, attempted without harvest, and no attempt.
-- For each group separate receipt and no receipt. Under closure only
-- non-attempters without receipts and failed non-recipients are outside use.
theorem failed_floor (hr hn fr fn nr nn : Nat) :
    (hr+hn+fr+fn) + (hr+hn+fr+nr) ≤
      (hr+hn+fr+fn+nr+nn) + (hr+hn) + fr := by omega

-- Within users, the harvest and receipt lists must overlap.
theorem caught_receiving (both caughtOnly receivedOnly extra : Nat) :
    (both+caughtOnly) + (both+receivedOnly) ≤
      (both+caughtOnly+receivedOnly+extra) + both := by omega

end FishRoles
