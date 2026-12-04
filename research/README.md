# 3D Castle Nim research

## Goal
Find a global exact constant-time (under an explicitly stated arithmetic model) classification H_k(p) = min(G_k(p), 2) for nonnegative integer positions p=(x,y,z), k>=1. A move p -> q is legal iff max_i |p_i-q_i| = k and sum(q)<sum(p).

## Foundation
Grundy zero holds iff all three floor(p_i/k) are even. A move necessarily changes at least one block parity; from any other parity, subtract k on all odd block coordinates to reach the zero class. On nonzero positions, B(p)=[G_k(p)=1] is equivalent to having no Grundy-1 legal option. This is exact by mex and induction on coordinate sum.

## Research status
The global Grundy-1 classification is unresolved. Earlier work includes dominant-coordinate regions, symbolic certificates for restricted regions, mixed-block propagation and finite-window slab period observations. Do not confuse empirical period measurements or locally consistent infinite strips with proven eventual periodicity of the actual octant. Historical claims and certificates need individual auditing before publication.

## Organization
- [period_sat/](period_sat/README.md): finite-width periodic completion experiment (latest archived research).
- Add subsequent experiments as individually documented source files and proof notes; record exact commands, parameters, verification status, limitations and results. Keep large generated tables separate from source where practical.

## Next research target
Understand selection of the actual solution by the original nonnegative-octant boundary, including feedback between slabs and possible period multiplication. A positive-density exact classification, an explicit period law, or a rigorous obstruction to a candidate global formula is more valuable than another finite-prefix optimization.

## Migration status
This is an initial source/notes migration from the conversation, not the complete historical archive. In particular, the model tables and archived certificate masks required to reproduce the historical periodic experiment have not been imported yet. The original ZIPs remain separate historical artifacts. This repository is intended to be the continuing research workspace.

## Latest result
[Period inheritance and finite-rank boundary implication](period_dynamics/README.md): downward closure of eventual slab periodicity, plus a conditional complement relation for the first period-breaking defect. See the limitations in the linked note.

[Local contradiction certificates](period_local_proofs/README.md): four of the 39 outstanding premises proved for every longitudinal shift in the required progression; period-24 completion extends through slab 14, but actual eventual periodicity remains unresolved.

[Interior uniform-period obstruction](interior_period_obstruction/README.md): every fixed simultaneous pair-translation has infinitely many actual disagreements in the strict triangle, with a quadratic box lower bound. Distinct from the unresolved eventual periods of fixed sorted slabs.

[Complete k=2 classification in slabs 0–7](k2_slabs/README.md): independently certified least eventual periods and earliest cutoffs, with a standalone exact partial classifier and standard-library proof checker. No external archives required.

[Uniform initial slab periods and first-slab formula](uniform_initial_slabs/README.md): exact first-slab formula for every k, minimal periods and earliest cutoffs for slabs 0-3 for k>=2, and geometric explanation of the k<=2 degeneracy.

[Explicit first four slabs, all k](four_slabs/README.md): table-free formulas, exact integer dilation failures, and an in-repository symbolic certificate (no historical ZIP needed).

[Singular scaling limit and two-scale recurrence](scale_limit/README.md): exact unique rank-one witness family for all k>=3, failure of the ordinary continuum Boolean recurrence, and a lexicographic affine model that restores it in the first three slabs.
