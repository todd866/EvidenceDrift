-- Scaled integer inner products for equally normalized predictors.
namespace HubPower

-- Half the squared contrast equals the expected score advantage
-- at unit signal, whichever of the two locations generated it.
theorem symmetric (uu vv uv : Int) (equal : uu = vv) :
    2 * (uu - uv) = uu + vv - 2 * uv ∧
    2 * (vv - uv) = uu + vv - 2 * uv := by omega

-- Adding a common component to the two scores cannot change the call.
theorem shift (first second shared : Int) :
    first + shared > second + shared ↔ first > second := by omega

end HubPower
