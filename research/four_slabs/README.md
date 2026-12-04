# Explicit first four sorted slabs, all k >= 1

## Result

For the original octant game, sort x<=y<=z and write (x,y,z)=k(i,j,l)+(r,s,t), 0<=r,s,t<k. The exact H=min(G,2) is now expressed without lookup tables whenever i<4, for every positive integer k. The formulas are in classify.py. Query time uses a bounded number of comparisons, divisions and arithmetic operations (unit-cost integer arithmetic model). No DP, proof data or ISL is needed for queries. For example:

    from classify import classify
    print(classify(11, 10**12, 10**12+1, 11))

The first-slab formula is from the preceding result. The main new results are explicit second, third and fourth slab formulas, extracted from the older certified regions and then independently verified. The already proved region for k>=2 is not expanded; the improvement is a table-free representation and new consequences for scaling. The k=1 formula is also independently proved here.

Second slab (i=1, k>=2): G=1 requires j=l. If j=0 mod 4, require t<r or (t=r and s=0). If j=1 mod 4, require all residues positive and at least two of them equal k-1. If j=2 require all residues zero; if j=2 mod 4 and j>=6 require s=t=0. Otherwise there are no Grundy-1 positions.

Third slab (i=2, k>=3): require j even and l odd. Put d=l-j. For d>=5 the block is full. For d=3 it is full if j<=4; for j>=6 with j=2 mod 4 require r<k-1 or t>0 or s=0, and for j=0 mod 4 require t>0 or r=s=0. For d=1, j=2 require t>s or (r=0 and t=s>0), with r<=s because the coordinates are sorted. For d=1, j>=6 with j=2 mod 4 require (t>=r+2 and (t>s or (r=0 and t=s))) or (t=r+1 and s=0). Other nonzero points are excluded. For k=2 there are exactly the following changes to that rule: when j>=5 and j=1 mod 4, d=0 admits residue (0,1,1); when j=2 mod 4, d=1 also admits (0,1,1) and (1,0,1); and d=3 becomes full in those latter blocks. The fourth slab rule and its k=2 exception are written explicitly in classify.py.

## Consequences for integer dilation (k>=3, m>=2)

Multiplying the coordinates and k by m preserves all block indices and the zero class. The first slab is invariant. In the second slab the only changes are losses from G=1 to G>=2: exactly the positives of the odd j=1 mod 4 diagonal blocks. Their upper-endpoint residues k-1 become m(k-1), which is strictly below mk-1. For example:
    H_k(2k-1,2k-1,2k-1)=1
    H_(mk)(m(2k-1),m(2k-1),m(2k-1))=2.
In the third slab all changes for k>=3 are gains from G>=2 to G=1. In the d=3, j>=6, j=2 mod 4 blocks, every excluded point r=k-1,t=0,s>0 becomes positive (k-1 points). In the d=1, j>=6, j=2 mod 4 blocks, the condition t>=r+2 becomes true under scaling at t=r+1; the newly gained points are those with s>0 and (s<t or (r=0 and t=s)), at t=r+1. There are binom(k-1,2)+1 such points. All other comparisons are unchanged. Thus neither monotone direction of the global dilation law is valid. For instance:
    H_k(3k-1,6k+1,9k)=2,
    H_(mk)(m(3k-1),m(6k+1),9mk)=1.
These exact failures occur in the actual game for every k>=3 and m>=2, not just sampled cases. The second and third slabs are respectively the earliest possible losses and gains (in smallest block index) for these parameters.

## Reproduction, no historical ZIP required

From this directory, with Python 3 and libisl.so.23 (Debian libisl23):

    python verify_symbolic.py
    python verify_k1.py

The large-k proof can be run in separate batches if desired:

    python verify_symbolic.py --start 0 --end 7 --skip-formula
    python verify_symbolic.py --start 7 --end 9 --skip-formula
    python verify_symbolic.py --start 9 --end 10 --skip-formula
    python verify_symbolic.py --start 10 --end 11 --skip-formula
    python verify_symbolic.py --start 11 --end 12

support.b64 is the exact earlier support table, compressed with zlib and base64-encoded. It is input evidence, not trusted as a theorem without checking it. All its 681 support representatives, including seam representatives, are freshly verified by the independent integer-set checker. All symbolic formula conditions are taken from the actual classify.py rule source.

For k=2,...,8, use the earlier in-repository discovery/verification sources (G++ C++17, 128-bit integer extension):

    cd ../uniform_initial_slabs
    g++ -O3 -std=c++17 rolling.cpp -o rolling
    g++ -O3 -std=c++17 discover_small.cpp -o discover_small
    ./rolling 2 300
    ./discover_small 2 300 40 70 16
    for k in 3 4 5 6 7 8; do
        ./rolling "$k" 80
        ./discover_small "$k" 80 "$((6*k))" "$((8*k+1))" "$((8*k))"
    done
    cd ../four_slabs
    python verify_small.py ../uniform_initial_slabs/verify_small.cpp ../uniform_initial_slabs/masks_2_40_16.txt ../uniform_initial_slabs/masks_3_18_24.txt ../uniform_initial_slabs/masks_4_24_32.txt ../uniform_initial_slabs/masks_5_30_40.txt ../uniform_initial_slabs/masks_6_36_48.txt ../uniform_initial_slabs/masks_7_42_56.txt ../uniform_initial_slabs/masks_8_48_64.txt

The generator compiles the same Python rule strings into C++ comparisons, checks the complete direct-DP finite prefix independently of the rolling solver, checks every periodic candidate and its two-step support, checks completeness in the first four slabs, and compares the formula on every tail representative and finite-prefix position. The small masks used in this turn were from previous discovery runs; the direct-move verifications were freshly executed. Discovery has no proof role.

## Proof structure

1. Zero class: all-even block parity. No legal move connects two such points; every other parity has a legal option to that class. For any nonzero position, G=1 iff it has no nonzero G=1 option.
2. Support principle: if a set R of nonzero positions has the property that every nonzero legal option of every member has a legal option to R, then R is a subset of the actual G=1 set by strong induction on coordinate sum. An R-option proves G>=2 for nonzero positions. The pure seed and support masks are proved via this principle, not via presumed periodicity.
3. Pure seed: in the oriented phase (even,even,odd), take all blocks with h=l-i-j>=3, and the shape (t>r and t>s) or (r=0 and t>=s) or (s=0 and t>=r) when h=1. Verify two-move support for all k>=1 by reducing i,j to 0 if zero and 2 otherwise, and h to min(h,9), preserving residues. This is translation by even block multiples. All negative-coordinate restrictions within two moves remain the same, because coordinates with block index at least 2 remain at least 2k and smaller block indices are unchanged. Relative offsets are preserved unless h is capped, in which case every two-move endpoint has h>=3 both before and after reduction (h changes by at most 6). The exact projection checks over those finitely many block representatives therefore prove the seed. Symmetry allows sorting coordinates.
4. Exterior: if sorted l>=i+j+3, parity 001 is in the seed. From any other nonzero parity subtract k on the coordinates whose parity differs from 001. This gives a legal move to the seed: if z decreases, at least one transverse coordinate also decreases (otherwise the source is zero). Thus h does not decrease. This classifies every exterior block, including d=z-y>=x+4k in ordinary coordinates.
5. Symbolic transfer: for fixed nonzero block displacement delta in {-1,0,1}^3, the displacement is k*delta+u-r. Legal moves impose each displacement between -k and k, at least one equal to k or -k, and strict negative sum. A face with delta=0 cannot attain k in absolute value. Sum(delta)>=2 cannot produce a legal move: two positive coordinates would require an exact +k face, another positive displacement, and the remaining within-block change cannot compensate. Thus the verifier enumerates exactly the necessary offsets and projects destination residue sets to predecessors. All constraints are integer-linear with k symbolic.
6. Large-k support: the 281 signature cells are exact disjoint sets covering the residue cube for k>=9. Decode each mask as a union of cells. Include the pure seed separately. The candidate masks have common period 24 in block units for j>=20 and occupy i<12, l-j<=i+2. Check each representative through j=45, including seam representatives. Beyond these representatives, a two-move neighborhood reduces by simultaneous translation in y,z by multiples of 24k. The smaller coordinate retains its role since the tail starts sufficiently far beyond the support width; ties among the larger coordinates are handled by checked permutation invariance. This proves R subset of actual G=1. On the target four slabs, exact equality of formula, R and the complement of Pre(R) holds on each nonzero core representative. The remaining exterior is covered by step 4. Hence the formula is exact for every k>=9 and all longitudinal coordinates.
7. For fixed k=2,...,8 use the candidate support certificate and finite anchors (see the previous in-repository verifier and its README). The proof does not assume any unproved period. The formula's own period in the tail follows directly from the rules; the finite transient is compared with the full direct DP. For k=1, verify all core points x<4,y<=9,z-y<x+4; for y>=8 simultaneous shifts by even integers preserve the whole two-move neighborhood and the candidate union with the pure seed. The same support/completeness principle gives the entire strip.

## Scope

No new asymptotically positive-density region, global formula, or deeper period multiplication law is proved. Attempts to construct a much narrower support certificate by pruning to width four were not completed. The value of this turn is the small exact pointwise formulas, the dilation theorem, and a self-contained in-repository proof package. These are computer-assisted integer-set and direct-enumeration proofs, not yet Lean formalizations.
