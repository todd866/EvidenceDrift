import Std

namespace LayoutAlias

-- A coordinate can be a probe, a time point, or a score.
-- The class label is determined by the block on this sample support.
theorem shift_preserves_observations
    {Sample Block Label Coord : Type}
    (block : Sample → Block) (label : Sample → Label)
    (decode : Block → Label) (pureBlock : ∀ i, label i = decode (block i))
    (signal shift : Label → Coord → Int) (offset : Block → Coord → Int)
    (i : Sample) (k : Coord) :
    signal (label i) k + offset (block i) k =
    (signal (label i) k + shift (label i) k) +
      (offset (block i) k - shift (decode (block i)) k) := by
  rw [pureBlock i]
  omega

-- For an indicator, a mixed block rules out the pure block-only description.
theorem mixed_refutes_decoder
    {Sample Block Label : Type}
    (block : Sample → Block) (label : Sample → Label)
    (i j : Sample) (same : block i = block j) (different : label i ≠ label j) :
    ¬ ∃ decode : Block → Label, ∀ s, label s = decode (block s) := by
  rintro ⟨decode, h⟩
  exact different ((h i).trans ((congrArg decode same).trans (h j).symm))

end LayoutAlias

#print axioms LayoutAlias.shift_preserves_observations
#print axioms LayoutAlias.mixed_refutes_decoder
