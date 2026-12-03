# Uniform pair-translation periodicity fails inside the triangle

## Scope
B_k(p)=[G_k(p)=1], for the original octant game. Let T_P=(0,Pk,Pk), and let T be the strict triangle region 2 max(p)<sum(p). For every k>=9 and P>=1, there are disagreements B_k(p)!=B_k(p+T_P) with both endpoints in T and arbitrarily large minimum coordinate.

More quantitatively, for every even P>=2 and integer N>=max(10,P), the box [kN,k(4N+2))^3 contains at least

    binom(k,3) floor(N/P) (floor(N/2)+1)

distinct sources of such disagreements, with both endpoints in the box and in T. Here N is in block units. This is a quadratic lower bound for each fixed k,P. It applies to the actual Grundy indicator, not an alternative periodic completion.

## Inputs
We use the translated-cone theorem from castle_nim_shifted_cone_research.zip. For k>=9 and transverse block indices >=10:
- a block of even transverse indices and odd largest index with largest index equal to transverse sum+1 is full;
- at largest index equal to transverse sum-1, every nonzero block other than the phase with even transverse indices and odd largest index is excluded from G=1.
Coordinate permutations preserve these statements.

The archive was freshly rechecked: check_seed.py, affine/verify_finite.py with CASTLE_KMIN=9, affine/export_symbolic.py, slab_verify.py, and verify_extension.py. The exported table was byte-for-byte unchanged. See verification.log. The archive's proof dependencies are not yet migrated to GitHub.

## Proof
Fix even P, N>=max(10,P), choose j divisible by P and l even in [N,2N]. Choose residues r=(r_x,r_y,r_z) in [0,k-1]^3 with r_y+r_z>k+r_x. Their number is binom(k,3), by setting a=k-1-r_y, b=k-1-r_z and counting nonnegative triples a+b+r_x<=k-3.

Define
    p_m = k(j+l+1-mP, j, l+mP)+r,  0<=m<=j/P.

The block parity is always 100. At m=0, x is the largest block index, equal to j+l+1, with even transverse indices, so B_k(p_0)=1 by the first input theorem. At m=j/P, z is the largest block index, equal to l+j, one below the sum of the transverse indices l+1 and j. Its parity is even and x is odd, so B_k(p_{j/P})=0 by the second input theorem.

All p_m are strict triangle points: the x-deficit x-y-z starts negative by the residue inequality and decreases monotonically; the z-deficit z-x-y increases monotonically but ends at -k+r_z-r_x-r_y<0. The y-deficit is constant and negative since l>=10. Let U_P=(Pk,Pk,0). Between consecutive p_m, insert the intermediate point p_m+T_P=p_{m+1}+U_P. This point is also in T: relative to p_m only the x-deficit decreases by 2Pk. The y- and z-deficits are unchanged. All coordinates of every vertex lie in [kN,k(4N+2)).

Since the initial and final B values differ, some edge of the resulting path has unequal B values. It is either a T_P edge starting at p_m, or a U_P edge starting at p_{m+1}. Swapping x,z in the second case turns that edge into a T_P edge, preserving B, T, and the box.

The possible T_P source sets for distinct paths are disjoint: sources of the first kind have block parity 100 and those of the swapped kind 001. Undo the swap in the latter case. Then y/k rounded down recovers j, the sum of the x and z block indices is j+2l+1 and recovers l, and the residues recover r. Thus distinct (j,l,r) cannot yield the same source. There are at least floor(N/P) choices of j and floor(N/2)+1 choices of l. The claimed bound follows.

For odd P, apply the even-period theorem to 2P. The intermediate point p+T_P lies in the strict triangle by convexity, with all coordinates between the endpoints, and at least one of the two P-translation edges disagrees. This establishes the qualitative assertion for odd P as well.

## Rank-wise refinement
For even P and even integer M>=30, choose j divisible by P in [M/3,2M/3] and l=M-j, with r=(0,k-1,k-1). Both transverse indices are even and >=10. The same proof (without the box bounds) gives at least floor(M/(3P)) distinct disagreement sources on the single rank
    n = k(2M+1)+2k-2.
Both endpoints have minimum coordinate >=kM/3. Every possible source, before or after the swap, has this rank. This shows a linear lower bound on infinitely many rank layers, not just the box result.

## Interpretation and limitations
No fixed simultaneous translation period with a common spatial cutoff works even throughout the strict triangle. There must be infinitely many interior interfaces to any global periodic model in this sense. The lower bound is surface order, not volume order. It does not prove that minimal eventual periods of individual slabs are unbounded, or that any particular slab is nonperiodic: the fixed coordinate of the disagreements can grow with N. In particular the translation here may act on the two smaller coordinates, whereas the historical sorted-slab experiments translate the two larger coordinates only. This also does not rule out Presburger formulas with separate affine regions, or general constant-time classifiers. The argument does not give a new pointwise label in the unresolved bulk or settle period 96.

## Reproduction
check_paths.py checks the geometric construction and pairwise disjointness of all potential sources for representative parameters; it does not compute Grundy labels or replace the proof. Run python check_paths.py (standard library). The actual labels at the endpoints are from the translated-cone certificate, verified separately. No new DP prefix was generated. The proof above is analytic conditional only on that previously proved theorem; all of its archived verification commands passed again.
