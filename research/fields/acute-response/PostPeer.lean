import Std
namespace PostPeer

-- Rows by baseline EPDS status. Columns positive, negative, missing at week 12.
structure Flow where
  pp : Nat
  pn : Nat
  pm : Nat
  np : Nat
  nn : Nat
  nm : Nat

def fits (x : Flow) (n base seen pos : Nat) : Prop :=
  x.pp+x.pn+x.pm = base ∧ x.np+x.nn+x.nm+base = n ∧
  x.pp+x.np = pos ∧ x.pp+x.pn+x.np+x.nn = seen

-- Fixed loss within baseline strata across both worlds.
def peer (i : Nat) : Flow := ⟨40-i,71+i,20,i,186-i,32⟩
def usual (j : Nat) : Flow := ⟨78-j,46+j,20,j,191-j,17⟩

theorem feasible (i j : Nat) (hi : i ≤ 40) (hj : j ≤ 78) :
    fits (peer i) 349 131 297 40 ∧ fits (usual j) 352 144 315 78 := by
  simp only [fits, peer, usual]
  omega

theorem opposite :
    (peer 10).np * 191 < (usual 50).np * 186 ∧
    (peer 30).np * 191 > (usual 15).np * 186 := by decide

-- Matched denominators, arbitrary overlap of the two endpoints.
theorem discordance (p c : Nat) (hp : p ≤ 14) (hc : c ≤ 23) :
    (40-p)+(78-c) ≥ 81 ∧ (78-c)*297 > (40-p)*315 := by omega
end PostPeer
