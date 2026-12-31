import Std
namespace PairedLogit

-- Integer event counts multiplied by arbitrary integer scores.
def stratum (slope base total x : Int) :=
  x * (base + slope) + (total - x) * base

theorem separate (slope base total x : Int) :
    stratum slope base total x = total * base + x * slope := by
  unfold stratum
  rw [Int.mul_add, Int.sub_mul]
  omega

theorem fixed (s u v w i j k a b c d e f : Int)
    (h : a + b + c = d + e + f) :
    stratum s u i a + stratum s v j b + stratum s w k c =
    stratum s u i d + stratum s v j e + stratum s w k f := by
  simp only [separate]
  have hm := congrArg (fun z : Int => z * s) h
  simp only [Int.add_mul] at hm
  omega
end PairedLogit
