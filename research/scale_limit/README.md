# Singular scaling limit and an exact two-scale recurrence

## Exact unique-witness theorem

For every k>=3 and integer 0<r<k, p=(2k+r,6k,7k+r) has G>=2 and its unique G=1 option is q=(3k+r-1,6k,6k+r). The move has displacement (k-1,0,-k) and rank loss exactly 1.

This uses the previously proved first-four-slab formulas in ../four_slabs/classify.py. The new identity is verified by exact ISL integer projection with k and r both symbolic, not by numerical DP. The checker enumerates all possible nonzero target blocks and uses the full permutation-symmetric residue sets when block indices tie. In this run the oriented seed and the first four symbolic support batches and 684 formula identities were also rechecked successfully. The remaining previously checked support batches and small-k proofs are dependencies, not freshly rerun in this turn.

### Direct proof from the formulas

The source has i=2,j=6,l=7, residues (r,0,r), which fails the third-slab G=1 formula.

Every legal option changes each block index by at most one. A displacement with sum of block changes >=2 is impossible: it must have two or three positive block changes and no negative one, and an exact positive k movement face plus another positive displacement cannot be compensated by the remaining coordinate, whose within-block change has magnitude <k. The first-four-slab formulas then leave just three potentially positive target blocks, in original axis order:

* (1,6,6): both larger residues must be zero. The last coordinate decreases by k+r, so the move is illegal.
* (2,7,6): write the destination as (2k+u,7k+w,6k+v). The displacement bound in the second coordinate forces w=0, whereas the third-slab formula in sorted order (2,6,7) requires w>0.
* (3,6,6): write the destination as (3k+u,6k+v,6k+w). The displacement bound gives u<=r and w>=r. The rank condition gives u+v+w<2r. The fourth-slab formula implies either max(v,w)<=u, impossible because u<=r<=w forces u=w=r, or max(v,w)=u+1 and min(v,w)=0. In the latter case w>0 implies v=0, w=u+1; the rank and displacement bounds force u=r-1, w=r. This is indeed a legal option and has G=1.

This proves uniqueness and the asserted rank loss.

## Consequence: ordinary continuous scaling loses the recurrence

For a rational point a with nonnegative coordinates and min(a)<4, let H_inf(a) be the eventual value of H_k(k*a) as k tends to infinity through common multiples of the coordinate denominators. The first-four-slab formulas prove existence: block indices are fixed, each residue is a rational multiple of k, and every comparison is eventually constant. This is independent of the choice of denominator.

For every rational 0<c<1 take a=(2+c,6,7+c). Its limiting label is 2. Yet it has NO legal rational option b with H_inf(b)=1 under the normalized move rule max|a_i-b_i|=1, sum(b)<sum(a). Indeed, such a b has min(b)<4. Choose large k making both k*a and k*b integral. The eventual labels imply that k*b is a G=1 option of k*a; uniqueness forces its rank loss to equal 1. But its loss is k*(sum(a)-sum(b)), which grows without bound, a contradiction.

The same applies to the natural real extension of the limiting formulas: they are finite Boolean combinations of rational linear inequalities in each block, so any feasible real witness could be replaced by a rational one. Only finitely many blocks are reachable from a fixed source. This follows by taking the affine hull of the active rational equalities and using density of rational points within the remaining strict inequalities.

The actual unique scaled witnesses tend to (3+c,6,6+c), a limiting G=1 point whose rank EQUALS that of a. The limiting edge is illegal. Hence the limiting labels do not satisfy the usual Boolean recurrence, even though they remain independent on legal edges. We are NOT claiming that an ordinary real-coordinate game has a well-founded Grundy function.

## Repair: exact lexicographic two-scale model

Represent a position by three pairs (a_i,b_i), with a_i nonnegative rational and b_i integer, requiring each pair to be lexicographically nonnegative. It represents p(k)=k*a+b, for sufficiently large k divisible by the coordinate denominators. Write L(a,b) for the eventual truncated classification where the four-slab classifier applies (the smallest block index is <4 eventually).

Define a legal move by lexicographic Chebyshev distance (1,0) and strict lexicographic decrease in rank (sum(a),sum(b)). This is equivalent to the original move between the two affine trajectories at every sufficiently large common-denominator k: each distance comparison is the sign of a linear function of k, and equality of the exact movement face means both coefficients agree.

The limiting label exists, and can be evaluated at the explicit scale k=D*(2M+3), where D is the least common multiple of the denominators of a and M=max_i|b_i|. For larger multiples of D the sorted order and block indices are fixed, and all residue comparisons in the k>=3 rules have leading coefficients in (1/D)Z and integer offsets bounded in absolute value by 2M+2. If the leading coefficient is nonzero, its sign is therefore fixed at this scale; otherwise the offset decides. This also handles coordinates approaching an integer block boundary from below.

**Theorem (exact limiting Boolean recurrence).** At every such formal position whose eventual smallest block index is <3, the two-scale labels satisfy the same zero test and G=1 Boolean recurrence on formal legal options. Options may enter the fourth slab, whose labels are also given by L. Here "recurrence" means that no label-1 point has a label-1 option, and every label-2 point has a label-1 option (and every nonzero point has a zero option). This does not assert existence or uniqueness of a Grundy function on the non-well-founded formal domain.

Proof:
- Independence follows by choosing large common-denominator k for any two formal positions with a legal edge. Their lattice realizations have the same labels and a legal edge.
- The zero class and its witnesses follow from eventual block parity and subtracting k on odd block coordinates. In formal coordinates this subtracts (1,0).
- For a label-2 source p(k), the ordinary game has at least one label-1 option for each sufficiently large permitted k. Every option is in the first four slabs. The possible target block indices are finite, because they differ from source indices by at most one per coordinate. Fix target block indices, a movement face, sorting permutation, and one conjunctive branch of the target G=1 formula (expand its finite Boolean expression into a union of conjunctions, splitting disequalities). For k>=3 every atomic residue constraint in those formulas is a difference bound or individual upper/lower bound with integer-affine right-hand side in k. Sorting and movement face constraints are also of that form, with rational-affine right-hand sides and integer constant terms because p(k)=ka+b. Separate the additional strict rank inequality. Include the cube constraints 0<=u_i<=k-1.

For this fixed branch, write the difference constraints in lower-bound form u_i>=u_j+c_ij(k), with a dummy u_0=0. If feasible, the componentwise least solution is the vector of maximum path weights from vertex 0; it suffices to consider simple paths, since a positive cycle would violate feasibility. Every variable is reachable from 0 by its lower bound. Feasibility is equivalent to all directed cycle weights being nonpositive; the least solution then has u_0=0 and satisfies all constraints, including upper bounds. This follows by extending a maximum-weight path by each edge, removing nonpositive cycles if needed. All path and cycle weights are rational-affine in k with integer constant terms. Their order is eventually fixed, and the path maxima are eventually affine. On common-denominator k they are integers. The separated rank inequality is satisfied by some feasible vector iff it is satisfied by the componentwise minimum. Consequently feasibility of the branch, including rank, is eventually constant; when feasible it has a witness affine in k, with rational slope and integer intercept. At least one of the finitely many branches must be feasible infinitely often, hence eventually always. Its affine witness defines a formal legal option of label 1. QED.

This is a genuine two-scale repair of the failed continuum limit, not a proof that a finite collection of such formulas suffices everywhere. It uses the special difference-bound structure of the certified slabs.

## Reproduce

From this directory, Python 3 and libisl.so.23 (already required by ../four_slabs/verify_symbolic.py):

    python verify_witness.py

Standard library only for the two-scale classifier and smoke tests:

    python lex_model.py

The proof of the unique-witness identity is both analytic (above) and independently checked by integer projection. The finite smoke tests of the scale formula do not replace its algebraic proof. No new numerical DP prefix was computed for the main result.

## Scope and next target

This proves that ordinary continuous scaling is an invalid reduction even in an already solved strip, and gives a precise alternative representation that retains the indispensable rank-one losses. It does not enlarge the pointwise classified region, prove global affine stabilization or a global two-scale recurrence, or settle unbounded slab periods. To extend this approach, one would need a global description of the limit labels or a closed rule for their difference-bound regions, rather than further manually extracted slab tables.
