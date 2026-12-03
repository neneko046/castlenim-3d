# Complete k=2 classification in the first eight sorted slabs

## Theorem

For the original three-dimensional Castle Nim on the nonnegative octant with k=2, the exact truncated Grundy classification H=min(G,2) is known for every position with min(x,y,z)<16. Sort coordinates x<=y<=z and put i=floor(x/2). The least eventual positive integer block period P for simultaneous translation (y,z) -> (y+2P,z+2P), and the earliest uniform integer y cutoff for this period (among sorted points in the slab), are:

| i | P | y cutoff |
|---|---|---|
| 0 | 2 | 0 |
| 1 | 4 | 5 |
| 2 | 4 | 10 |
| 3 | 8 | 17 |
| 4 | 8 | 16 |
| 5 | 8 | 18 |
| 6 | 8 | 24 |
| 7 | 8 | 26 |

These are exact periods and thresholds for H, not merely finite-window measurements. All coordinates y>=x are included when testing the cutoff. The slab periods differ from the older k>=9 classification (not re-audited in this turn). There is no claim about slab indices >=8 except for the usual zero and exterior formulas.

## Reproduce

Python 3, standard library only, no historical archives or packages needed:

    python verify_k2.py

To classify a point with no DP at query time:

    from classify import classify
    print(classify(15, 123456789, 123456799))

The return value is 0, 1, 2 (meaning >=2), or None for an unresolved point. masks.txt contains the support certificate, not necessarily the actual G=1 set in slabs 8 through 15. prefix.txt contains the exact small transient data. All masks use hexadecimal integers; bit d represents z-y=d.

## Proof

Write B(p)=[G(p)=1]. The all-even block parity class is exactly the zero class: moves flip some block parity, and every other parity can reach zero by subtracting k from every odd block coordinate. On nonzero positions B(p)=1 iff no legal option has B=1. All moves strictly decrease coordinate sum.

### 1. Independent finite verification of the oriented seed

For block indices i,j even and l odd, with residues r,s,t in [0,k), let S consist of points with offset h=l-i-j>=3, or h=1 and t>=max(r,s)+[min(r,s)>0]. This is the known pure-phase seed. We independently verify it here for k=2, without relying on the earlier Presburger certificate.

Any two-move neighborhood of a point of S can be reduced to the representatives i,j in {0,2}, h in {1,3,5,7,9}. Replace each positive even transverse block index by 2; cap h at 9; set the representative l=i+j+h using the new indices. Keep the residues. This is translation by even multiples of k in each coordinate, so move displacements, rank differences, and zero parity are preserved. The nonnegative-coordinate restrictions for two moves are unchanged: each source coordinate with block index >=2 remains >=2k, and each coordinate with smaller block index is left unchanged. If h was capped, every point in the two-move neighborhood still has offset >=3, since each of the three block indices can change by at most two. Otherwise every relative offset is preserved exactly. Consequently S membership of all response points is preserved under this reduction.

verify_k2.py exhaustively checks that every nonzero option of each representative in S has an option into S. Strong induction proves S is contained in the true G=1 set. Coordinate permutations preserve the game, and the union of the permuted seeds is therefore also certified. Call this union R0.

The exterior z-y>=x+4k (sorted coordinates) has the simple classification G=0 for all-even block parity, G=1 for parity 001, G>=2 otherwise. To see the last case, subtract k from each coordinate whose parity differs from 001. This is a legal move (at least one subtraction, all nonnegative, including z when its parity is even). The resulting coordinate deficit z-x-y is >=3k, hence its block offset is >=3, so the destination lies in the seed in the same orientation.

### 2. Periodic positive certificate with finite anchors

The mask table has X=32 rows and L=16 columns. For sorted p=(x,y,y+d), the candidate set C consists of x<X, y>=J=50, d<x+8, and a set bit d in masks[x][(y-J) mod L]. Let R=R0 union C.

The table was discovered by running the earlier rolling Boolean DP afresh at k=2 through rank 400 (1,824,812 sorted positions), intersecting positive values across translates with common coordinate period 16, then deleting every candidate orbit that failed the exact two-move support check. After seven removal rounds the table stabilized at 803 candidate representatives. Discovery is not the proof.

The independent verifier recomputes the true Boolean recurrence by direct move enumeration through rank A=180 (171,616 sorted points). It checks every candidate within that finite rank prefix is truly positive. Any candidate with y<J+2k has rank <=A: x<=31, y<=53, d<=38, hence rank<=175. For a candidate with y>=J+2k, every legal two-move neighborhood remains with the small coordinate in its original role and the other two coordinates >=J. Hence simultaneous translation by L preserves candidate membership, zero parity, oriented seed membership in the sorted orientation, and the entire local move relation. One period of such neighborhoods is enough to check that every nonzero option of a candidate has a legal option in R. All checks pass. Induction on rank proves R is contained in G=1: use the exact finite anchors at rank<=A, the seed theorem, and the support property elsewhere.

### 3. Completeness and exact least periods

For each nonzero point of the bounded difference core d<x+8 in the first eight slabs, the verifier checks that either it belongs to R or has a legal option in R. It checks the whole common period at y>=54; the neighborhood of a point there stays in the tail, so the check lifts to arbitrarily large y. This gives exact H values in the tail. The exterior formula handles d>=x+8. At y<54 the core of the requested eight slabs lies within rank 180 and is already exactly known.

For each slab, compare its entire verified common-period word against every shift of 1 through 8 blocks. Any eventual period must preserve that word, since each phase occurs arbitrarily far in the tail. The first successful shift is even, so it also preserves the exact exterior formula. The least periods are therefore exactly those in the table.

For each least period, compare every sorted core point with y<54 against its translate, using the direct DP (the translated positions still have rank<=180). The maximum y at which equality fails, plus one (or zero if there are no failures), is the exact earliest uniform cutoff. The exterior has period 2 blocks everywhere. The verified thresholds permit reducing y by a multiple of 16 to a tail representative, or using the tiny transient prefix table when y is below its cutoff. This is the constant-operation classifier in classify.py.

### 4. Verification results

The independently executed checker reported 2,616 seed option checks; 171,616 direct DP states; 1,234 finite candidate anchors; 30,312 candidate support option checks; 3,968 complete tail core representatives; 992 seam checks; and 137,095 exact comparisons of the standalone partial classifier against the directly computed values. All assertions passed.

## Scope

This is a complete, independently reproducible infinite-region theorem at a new fixed parameter k=2. It does not enlarge the positive-asymptotic-density region for general k, prove an unbounded period sequence, or settle global O(1) classification. Attempts to close slab 8 with wider masks, common block period 24, or a later tail start left unresolved points. Such failures do not prove the conjectured period is wrong. The new discovery and verification runs were fresh; no earlier numerical data were treated as ground truth.
