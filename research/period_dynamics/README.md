# Period inheritance and a finite-rank boundary implication

## Definitions and theorem (all k >= 1)
B(p) = [G_k(p)=1]. Moves have Chebyshev distance k and decrease coordinate sum, by a rank loss in [1,3k]. The zero class consists exactly of all-even block parities. Slab a means ak <= x < (a+1)k. By eventual block period P on a slab we mean equality of B(x,y,z) and B(x,y+Pk,z+Pk) for all x in that slab and all sufficiently large min(y,z). We only require a uniform threshold on the bounded range |z-y| < x+4k; farther outside that range, the known dominant formula has even block period 2. In particular, eventual periodicity at each fixed difference implies this definition after replacing the period by a common multiple over the finitely many differences.

**Downward closure theorem.** If slab a >= 1 has eventual block period P, every lower slab is eventually periodic, with a common period P0*C, where P0=lcm(P,2), X=ak, M=X(X-1)/2+4kX, and 1<=C<=2^(3kM).

Proof: sort y,z (symmetry) and write d=z-y>=0. Restrict x<X and d<x+4k. At rank n, the pair (x,d) determines y=(n-x-d)/2 and z=y+d. Invalid parity slots can be padded with zero. There are at most M slots. For large ranks all these coordinates y,z are far from their zero boundaries. A legal option either belongs to the preceding 3k rank layers, reaches x in [X,X+k-1], or leaves the bounded difference range. Negative x is illegal. For the exterior, the parity-001 dominant formula is exact when z>=x+y+4k (use the earlier verified pure-phase seed and, if not zero or parity 001, subtract k on the coordinates needed to enter parity 001; the resulting difference z-x-y is at least 3k and the block offset at least 3). Zero positions are handled separately. The seed sufficiency was rerun successfully in this research turn.

Thus the preceding 3k layers, stored as <=3kM Boolean bits, determine the next layer given the boundary inputs. The zero rule, validity of slots, exterior values, and all boundary queries repeat after 2kP0 rank increments (simultaneous translation of y,z by kP0). After a sufficiently large initial rank, sample the register once per complete input period. This is iteration of one deterministic map on at most 2^(3kM) states. It eventually cycles with length C in that range. The intervening layers repeat too, by determinism. Translating back from rank gives period kP0*C in both larger coordinates. The exterior is already periodic with that translation. QED.

The set of eventually periodic slab indices is therefore an initial segment (possibly empty) or all nonnegative integers. This theorem does NOT show the actual boundary input is periodic at any new slab, bound C usefully, or establish a uniform global period. It also does not require the slab index itself to be a causal ordering.

## Exact conditional boundary relation (k=3)
p=(38,280,301), q=(41,277,300). The file boundary_masks.txt contains 258 labelled boundary points in slabs 11 and 13, including q with label 0. Each row is x y two hexadecimal bitmasks, encoding the z coordinates (bit j denotes z=288+j) with B=0 and B=1 respectively. Treat the other 257 labels as premises. Then B(p)=1-B(q). The relation holds for every simultaneous shift of y,z by 72n, n>=0 (and for the shift -72), provided the shifted premises hold. These shifts preserve the zero class and the moves. The proof uses only the original nonzero Boolean recurrence and rank loss: no dominant-region theorem, no assumed periodicity, no model labels at internal vertices. verify_defect.py checks both q branches by three-valued recursion over the 22-rank window, leaving all unspecified exterior values unknown. A result 0 or 1 is forced by the recurrence for any completion respecting the premises.

The boundary list was obtained by a min/max rank-delay propagation on the two archived models, collecting a proof tree and greedily deleting redundant leaves using three-valued propagation. This is not a proof of minimality. The original proof tree had 343 leaf labels, 273 from slab 11 and 70 from slab 13; the reduced list has 258 (219 in slab 11 and 39 in slab 13, including q). Both archived periodic models' recurrence checks were rerun, and the period-96 model's four phases at shifts -72,0,72,144 agree on all 257 common premises. q's values are 1,0,0,1. Hence the conditional relation accounts for the observed 0,1,1,0 defect pattern in this model.

We also replayed the archived dominant-seed and nested-support certificate checks: 60,564 positive representatives verified. audit_assumptions.py checks all four shifted copies of each common premise using the archived positive set R, direct exclusions E0, and disjunctive exclusions E2. Of the 257 common premises, 207 have direct exclusions for all four phases and 11 additional premises have disjunctive exclusions for all four phases. 39 remain unproved by these tests (unresolved_premises.txt). Thus the old certificate plus the 39 remaining labels suffice for the relation on the four arithmetic progressions. A failed test is not evidence of a false label. The periodic model comparison is not a proof of the remaining actual octant labels.

## Reproduction
Python 3, standard library only for the self-contained conditional verification:

    python verify_defect.py

Optional audit with historical nested_masks.txt restored from castle_nim_periodic_completion_research.zip or castle_nim_disjunctive_certificate.zip:

    python audit_assumptions.py /path/to/nested_masks.txt

The historical model and nested mask tables are not duplicated in this commit; they remain in the earlier archives. The optional audit relies on the historical nested support proof, freshly rerun in this turn. The core conditional verifier does not need them.

## Limitations / next target
The rank-register theorem is an exact structural result and the conditional boundary implication is independently verified. Neither gives a new complete slab or a new positive-density pointwise region, proves actual period 96, or yields the global O(1) classifier. The next target is to establish the 39 common labels without assuming periodicity and to determine the actual boundary bit q along its progression. Do not infer actual periodicity merely from existence of a periodic completion.
