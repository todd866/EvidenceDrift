namespace ForecastGeometry

-- Integer fixed-point arm errors. Under equal assignment probabilities
-- twice their summed squared error splits into common and contrast error.
def total (a b : Int) := 2 * (a*a + b*b)
def common (a b : Int) := (a+b)*(a+b)
def contrast (a b : Int) := (b-a)*(b-a)

theorem decomposition (a b : Int) :
    total a b = common a b + contrast a b := by
  unfold total common contrast
  grind

theorem tradeoff (a b c d : Int) :
    total c d < total a b ↔
    contrast c d - contrast a b < common a b - common c d := by
  rw [decomposition, decomposition]
  omega

-- A strictly wrong choice requires contrast error at least the true gap.
theorem reversal (u v p q : Int) (truth : u < v) (pick : q < p) :
    v-u < (p-u)-(q-v) ∧ 0 < v-u := by omega

end ForecastGeometry
