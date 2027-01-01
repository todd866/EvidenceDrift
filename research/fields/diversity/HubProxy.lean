-- Within an unclipped model, changing the eastern reference changes
-- the scaled share comparison even if the observed coordinate is fixed.
namespace HubProxy

-- With all shares in the same integer units and a positive denominator,
-- retaining more than three quarters requires losing less than one quarter.
theorem inclusion (whole basal east west : Int)
    (balance : whole = basal + east + west) :
    4 * west > 3 * whole ↔ 4 * (basal + east) < whole := by omega

theorem crossing (whole basal e₁ e₂ : Int)
    (first : 4 * (basal + e₁) < whole)
    (second : whole ≤ 4 * (basal + e₂)) : e₁ < e₂ := by omega

end HubProxy
