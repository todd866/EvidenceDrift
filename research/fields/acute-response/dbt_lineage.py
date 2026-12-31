"""Selected rows from Calle Cadme & Llerena Companioni, Table 1.
Membership in the same trial established from primary texts, not name matching.
"""
families = {
    "FASTER": (240, {"McMain22":240, "Traynor24":240, "Euler25":60}),
    "Oslo": (77, {"Dibaj23":77, "Mehlum26":61, "Dibaj25":61}),
}
for family,(randomised,reports) in families.items():
    assert max(reports.values()) == randomised
    print(family, sum(reports.values()), "report entries from", randomised, "randomised")
print("Selected report entries",sum(sum(r.values()) for _,r in families.values()))
print("Parent enrolments",sum(n for n,_ in families.values()))
print("Report groups after only these merges",25-sum(len(r)-1 for _,r in families.values()))
