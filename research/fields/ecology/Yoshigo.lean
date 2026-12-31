import Std
namespace Yoshigo
-- Centered cross product multiplied by count, in tenths of a per mil.
-- An offset of +3 per mil in all bone carbon readings leaves it unchanged.
theorem shift (bone products : Int) :
    25*(products + 30*(-2809)) - (-2809)*(bone+25*30)
      = 25*products - (-2809)*bone := by omega

-- Denominators cleared for the two within-group cross products.
def pooled : Int := 25*462597 - (-2809)*(-4088)
def withinSum : Int :=
  14*(11*217813 - (-1282)*(-1851)) +
  11*(14*(462597-217813) - (-2809+1282)*(-4088+1851))
theorem retained :
    87*154*pooled < 100*25*withinSum ∧ 100*25*withinSum < 89*154*pooled := by decide
end Yoshigo
