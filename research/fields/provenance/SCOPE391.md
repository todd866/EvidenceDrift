# Which conclusions transfer from the arithmetic and Newtonian theorems?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fprovenance%2FSCOPE391.md). Please use public evidence only.

[Family 389](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/389.md) and [family 391](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/391.md) at OpenAI/math a2bbc6fd79ca59f967fa6599169d1e688ca75185. The [source check](scope391.py) found three matching theorem signatures after whitespace normalization. It pins eleven files, reads the comparator configurations, lists direct solution imports and checks selected names in the proof text. Run with Python 3 and network access. This compares text only. Definitions, implicit arguments, transitive dependencies and actual axiom use still require independent checking. The three configured permitted axioms are propext, Quot.sound and Classical.choice. No Lean build or Comparator run is claimed here.

## When does a prime coefficient have a real phase?

[Target and definitions](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/GeneralizedRamanujan.lean#L189-L322) · [solution bridge](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Challenges/GeneralizedRamanujan.lean#L216-L273)

For each number field, generalizedRamanujan chooses completions C and a family of atlases A. For each positive rank it asserts Sound, existence of a cusp and conclusions for every cusp in that atlas. The solution imports Carta.HilbertSpaceFormulation and uses Carta.exists_autRH, regularity, h.ramanujan and r.eigen. Sound constrains the quotient, measures, subgroups and representatives. A cusp requires an irreducible unitary representation with a cuspidal L² embedding after an imaginary norm twist. A local component requires an irreducible unitary representation with an intertwining isometric embedding. AlmostL2 includes a matrix coefficient estimate on a determinant shell.

At a finite place, exhibit a component and a nonzero compact-subgroup fixed vector. The conclusion identifies a unique multiset of unit roots. Its size follows by applying the Hecke equivalence to that very multiset and reading Hecke.card. The separate cofinite claim alone cannot certify a particular prime.

For residue size q (absolute ideal norm), the rank-r cell sum has eigenvalue q^(r(n−r)/2) times the r-th elementary symmetric function. In GL₂ this gives

* λ₁ = √q (α + β)
* λ₂ = αβ

The second exponent is zero. If λ₂ = 1, then β = conjugate(α), so c = λ₁/√q is real and |c| ≤ 2. Without that condition the unit pair (i,i) gives c = 2i. This is an algebraic counterexample to the implication from unit modulus alone. For natural k, the power sum has modulus at most n by the triangle inequality. In rank two it starts at 2, c and continues by pₖ = c pₖ₋₁ − λ₂ pₖ₋₂. Already p₂ = c² − 2λ₂ differs from the complete symmetric coefficient c² − λ₂ of the reciprocal Euler polynomial.

To use this for a proposed oscillator sequence, identify a single global cusp in the chosen atlas, transport the local actions and fixed vectors, exclude or handle ramified places, check the central character at each place and match the actual coefficients including twists, scaling and the prime-power convention. Over ℚ at p, q = p. Choosing a new pair independently at every prime cannot supply that global identification. We have no such identification for an arbitrary oscillator.

## Which limit loses mass?

[Escape target](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/NewtonianSemiclassicalEscape.lean#L82-L113) · [solution](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/NewtonianGravity/Five/NewtonianSemiclassicalEscape.lean#L191-L237)

For n ≥ 2, dimension two or three and positive masses, semiclassicalEscape supplies an evolution. It takes a normalized countable ensemble whose Husimi laws converge weakly to a probability μ absolutely continuous with respect to phase volume. At fixed positive time, taking h down to zero first in a fixed phase-space ball and then expanding the radius gives classical survival. Reaching the ball requires collision-free evolution over the whole interval. Expanding first gives one at each positive h. The exact equivalence between lost mass and n ≥ 6 additionally requires volume absolutely continuous with respect to μ. A density supported on a restricted region need not qualify. The solution imports Five, Five.Hamilton and Five.Observable and uses Five.limitsDiagram.

## Does the same threshold govern entanglement?

[Entanglement target](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/NewtonianEntanglement.lean#L80-L126) · [solution](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/NewtonianGravity/Five/NewtonianEntanglement.lean#L102-L160)

sixBodyEntanglement fixes six masses of 1/6 in three dimensions and a Gaussian limit in mass-scaled coordinates. It supplies initially unentangled product families. For every normalized pure family with that limit, entropy eventually exceeds any fixed finite bound as h decreases to zero, uniformly over nontrivial splits and compact time sets excluding zero. This gives neither a minimum body count nor growth in time at fixed h. The solution imports NewtonianSemiclassicalEscape and invokes Example.entanglement.product and Example.gaussianPure. Sharing an import does not establish that escape causes entanglement.
