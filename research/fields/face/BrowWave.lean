-- Scalar unit mass and unit time step. v is incoming half-step
-- velocity, x is position, and k is the spring coefficient.
theorem leapfrogEnergy (x v k : Int) :
    (v-k*x)*(v-k*x) + k*x*(x+(v-k*x)) = v*v + k*(x-v)*x := by
  grind
