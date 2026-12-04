# Uniform first-slab formula and the first four slab periods for all k>=2

## Result

Sort x<=y<=z. If x<k, put x=r, y=jk+s, z=lk+t. For every positive integer k, the exact condition G=1 is: j even, l odd, and either l>=j+3, or l=j+1 with t>=A(r,s) if j=0 mod 4, t>=B(r,s) if j=2 mod 4, where

    A(r,s)=max(r,s)+[min(r,s)>0]
    B(r,s)=s+[r>0].

The all-even block parity condition gives G=0, and all remaining points have G>=2. See classify.py for the table-free formula. For k=1, the slab has x=0. To prove its positive set directly, take sorted (0,y,z), y even, z odd. A nonzero legal option staying on x=0 cannot have parity (0,even,odd) after sorting: the order can swap only at y=z-1, and the swap would have equal rank. A move increasing x to 1 must decrease both y and z by 1. In that case y>=2 and z>=3, and the option (1,y-1,z-1) can move to (0,y-2,z-2), a smaller candidate positive. Every nonzero sorted point on x=0 outside the candidate has a move into it: when y odd and z even subtract 1 from both, and when both odd subtract 1 from y. Induction proves the formula for k=1.

For k>=2 the positive difference B<=t<A consists of:
- s=0, 1<=t<r<k;
- 1<=s<t<=r<k.
The counts are binom(k-1,2) and binom(k,3) respectively. Hence the difference is empty for k<=2 and nonempty for k>=3. Period 2 (in block units) holds exactly for k<=2; otherwise period 4 is minimal. Odd periods are ruled out by the zero class, and (r,s,t)=(2,0,1) in the transition block distinguishes the even periods 2 and 4 for every k>=3. This is a geometric explanation of the first parameter-dependent period, not merely a finite-window observation. The formulas use only zero tests and residue order comparisons, so integer dilation preserves H in this slab: H_{mk}(mp)=H_k(p) for all m>=1 when min(p)<k. This is not a claim about other slabs.

For all k>=3, the first four sorted slabs have least eventual block periods (4,4,4,4), and exact earliest integer y cutoffs (0,2k+1,5k,7k-1), for simultaneous translation by 4k in y,z. For k=2 the periods are (2,4,4,8) and cutoffs (0,5,10,17). The newly certified parameter range for slabs 0-3 is k=4,...,8, together with fresh independent fixed-k checks for k=2,3. The prior k>=9 support was rechecked. No new classification of the unbounded-width triangle interior is asserted.

## Verification for k=2,...,8
From this directory:

    g++ -O3 -std=c++17 rolling.cpp -o rolling
    g++ -O3 -std=c++17 discover_small.cpp -o discover_small
    g++ -O3 -std=c++17 verify_small.cpp -o verify_small
    ./rolling 2 300
    ./discover_small 2 300 40 70 16
    ./verify_small masks_2_40_16.txt
    for k in 3 4 5 6 7 8; do
        ./rolling "$k" 80
        ./discover_small "$k" 80 "$((6*k))" "$((8*k+1))" "$((8*k))"
        ./verify_small "masks_${k}_$((6*k))_$((8*k)).txt"
    done

The rolling solver and discovery code are only used to construct a proposed table of positive points. The independent verifier does not use rolling or any earlier numerical data. It enumerates the actual Boolean recurrence at all ranks <=N, checks all finite anchors and all first-slab formulas in that prefix, checks candidate two-move supports and completeness on an entire periodic tail, checks the least periods, and checks every transient comparison. The small-k tables are generated rather than committed. For seed support, use the symbolic check described below. As previously, the oriented seed is symmetric under permutations and is a certified subset of G=1. For sorted coordinates with z-y>=x+4k, it gives the exact exterior formula: all-even blocks have G=0, parity 001 has G=1, and all other nonzero parities have G>=2. For the last assertion subtract k on the coordinates needed to enter parity 001. The deficit of the destination is at least 3k, putting it in the seed.

The candidate table is restricted to x<X, y>=J, 0<=d=z-y<x+4k, with period L in y; the seed is included independently. A candidate with y<J+2k has rank <=2(J+2k-1)+(X-1)+(X+4k-1)<=N, so is anchored by direct DP. Otherwise its two-step neighborhood stays in the tail and the smallest coordinate remains in its role because J>X+2k. Translation by L in the other two coordinates preserves the complete local neighborhood, all parity/seed values and candidate membership (L multiple of 2k). The support tests over one period thus establish all positives by induction on rank. Completeness over the same core tail plus the exact exterior and finite prefix gives every position in the first four slabs. Odd periods fail due to the zero class; testing all even shifts up to L/k gives minimality. Comparing the finite transient against each least period gives the exact earliest cutoff. The code directly checks the explicit first-slab formula on both the finite prefix and the complete tail core. Outside that core the formula is identical to the exterior rule.

## Verification for all k>=9
Restore the historical castle_nim_shifted_cone_research.zip (not duplicated in GitHub). In its shifted_cone_research directory run:

    python check_seed.py
    python slab_verify.py

The first verifies the seed for all k>=2. The second verifies the periodic positive support for all k>=9. This turn the support checks were run in three batches (slabs 0-8, 9-10, 11) due to time limits on individual calls; all 681 representatives and the tied-block symmetry passed. Then copy check_first.py from this directory into that archive directory and run it. It uses the definitions of slab_verify.py (before its execution loop) and proves 684 nonzero block recurrence/completeness identities for slabs 0-3, the formula for the first slab in 92 nonzero representatives, period 4 on the tail, explicit uniform witnesses against period 2, and exact earliest y cutoffs with explicit witness sets at cutoff-1. The earlier support proof checks unbounded k and all the longitudinal translates. In the finite core, blocks with l>j+i+2 are handled by the analytic seed/exterior formula (parity 001 for G=1). In particular every such block has coordinate deficit at least k; the earlier dominant-region classification applies. The support certificate and dominant seed are dependencies of this new theorem, not guesses obtained from samples.

## Limits and negative results

The wider k=2 support experiments (X=40,48,56 and common coordinate periods 16,32,48,64,96,128,144,160) did not close slab 8. For common period 16, precisely 18 core representatives in slab 8 remain unresolved; 312 in slab 9. The remaining counts scale with the tested larger common periods. Disjunctive exclusions and local unit propagation did not eliminate any of those 18 unknowns. Fresh rank-600 DP data show period 8 in slabs 8 and 9 over the sampled tail; that is not a proof of eventual period 8 there. Restricting to positions with two equal coordinates also fails to preserve classifications in direct small finite tests, so that reduction was abandoned.

This turn establishes an exact cross-parameter law for early slab periodicity and a compact first-slab formula. It does not solve the period multiplication deeper in the interior, prove unbounded periods, expand positive-density classification for general k, or establish a global O(1) classifier. The proof is computer-assisted for k>=2, not a Lean formalization.
