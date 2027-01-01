namespace HubArchive
-- Calendar BP and a signed calendar-year convention.
theorem interval (older younger t : Int) :
    (1950 - older ≤ t ∧ t ≤ 1950 - younger) ↔
    (younger ≤ 1950 - t ∧ 1950 - t ≤ older) := by omega

theorem paglicci :
    (1950 - 29104 : Int) ≤ -26941 ∧ (-26941 : Int) ≤ 1950 - 28678 ∧
    (-28678 : Int) < -26941 := by decide
end HubArchive
