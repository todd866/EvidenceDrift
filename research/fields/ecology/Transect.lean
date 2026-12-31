import Std
namespace Transect
-- Distances in metres, speed in metres/hour.
-- In 8 hours with 2.5 collecting, at most 5.5 hours remain for travel.
theorem late (d speed : Nat) (far : 14000 ≤ d) (cap : speed ≤ 5000) :
    11*speed < 4*d := by omega
theorem earlier (d speed : Nat) (near : d ≤ 5700) (pace : 3000 ≤ speed) :
    4*d ≤ 11*speed := by omega
end Transect
