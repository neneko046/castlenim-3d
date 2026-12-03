# Local contradiction proofs and extended periodic completion

## Main result (actual octant, k=3)

Let B(p)=[G_3(p)=1]. The following four nonzero positions have B=0 after adding (0,72n,72n), for every integer n>=-1:

    (35,277,293)
    (39,276,298)
    (39,277,298)
    (39,278,298)

They are four of the 39 outstanding common premises in ../period_dynamics/unresolved_premises.txt, leaving 35 outstanding relative to that earlier audit. They were not proved by its R/E0/E2 checks. The result uses the previously verified positive set R (nested_masks.txt), not any assumption that the actual game is periodic. The old support verifier and symbolic dominant seed were rerun in this turn: 60,564 positive representatives passed; the seed's unsupported set was empty.

The method uses the following two consequences of the exact Boolean recurrence:
- If B(p)=1, every nonzero position adjacent to p in either move direction has B=0.
- For every nonzero p, at least one member of C(p)={p} union N(p) has B=1, where N(p) is its nonzero legal options.

Assume the opposite of a target label. Propagate these two rules until a domination clause has all its literals false (or another contradiction is found). Unknown positions not needed for the proof remain unknown. This is sound even when the original game is not periodic, and does not require knowing an individual winning witness in advance.

proofs.txt contains four small contradiction traces, with 10, 8, 8 and 36 lines respectively (including assumption and final empty clause). A = assume B(p)=1; N = infer B(p)=0 from an adjacent B(q)=1; D = infer B(p)=1 because it is the only possible positive member of C(q); E = assert C(p) has all members false, a contradiction. The direct verifier uses only the earlier R/E0/E2 facts and the trace. It does NOT use the numerical model, a guessed periodic value, the local SAT solver, or the quotient closure output.

The same four traces were checked at shifts -72,0,72,144 in the two larger coordinates. Every lookup of the certified positive set R was in its true period-288 tail, with the small coordinate first. Zero positions and the move geometry are preserved by that translation. Therefore the four verified phases prove the statement for all n>=-1. The result is 16 disjoint period-288 arithmetic progressions, equivalently the four period-72 progressions stated above.

The experiment also found other candidate exclusions by local unit contradiction, but the count of additional facts relative to the complete historical certificates was not audited, so only the four independently checked premises are claimed here.

## Period-24 completion extends one slab farther

Recompiled the archived period_sat/quotient.cpp and fixed the same lower11.txt data and archived positive masks. At width 16 it found SAT. The old width-15 model had enforced recurrence through slab 13; the new model enforces it through slab 14. The independent direct enumerator in period_sat/verify_models.py passed 123,600 nonzero recurrence representatives and 14,688 boundary representatives for independence, as well as all 76,464 lower-slab values and 22,792 archived positive checks. No verification errors or conflict edges. This new width-16 model was NOT checked against the full set of disjunctive exclusions, and no claim that it satisfies all earlier exclusions is made. Width 17 returned UNKNOWN (timeout). Neither outcome establishes or rules out eventual period 24 in the actual game. The lower-slab complete patterns are numerical inputs, not newly proved eventual-periodicity facts.

## Failed experiments (recorded to avoid repetition)

- On the period-288 quotient with certified positive and direct/nested exclusions, ordinary forward and backward unit propagation gave no new labels at width 20. This computation uses orbit-wise universal facts, not an assumption of periodicity: a finite chain of universally valid unit consequences remains valid sufficiently far in the tail.
- Tested possible signed disagreements B(p)-B(p+T), for T=(0,3P,3P), P=12,24,48,96. At each step retain a possible sign only if some legal option has the opposite possible sign; unknown exterior boundary signs remain possible. This is sound by the alternating disagreement lemma for all sufficiently large longitudinal coordinates. In every test the first pruning pass removed zero signs beyond those already ruled out by the known labels. It does not certify another slab's eventual period.
- Local (non-quotiented) SAT in radius 12 around the phase-0 target neighborhood found the opposite values feasible for every remaining common premise and both defect sites; the four proved premises were already refuted by unit propagation. This is evidence about that partial local constraint system only, not actual octant values.

## Reproduction

Restore nested_masks.txt from the historical castle_nim_disjunctive_certificate.zip or castle_nim_periodic_completion_research.zip. Before relying on the archive, run its check_seed.py and verify_nested.cpp, as documented in its README. These input masks are not duplicated in GitHub. Then, from this directory:

    python verify_traces.py /path/to/nested_masks.txt proofs.txt

For the width-16 model, restore lower11.txt and the nested masks, compile the existing research/period_sat/quotient.cpp, and run:

    ./quotient 24 16 /path/to/nested_masks.txt 1 /path/to/lower11.txt model24w16.txt

Use the existing verify_models.py Model.verify() and Model.check_inputs() with the restored paths. The large generated model is not committed. See verification.log for the actual execution outputs.

## Scope and next question

This establishes four new infinite families of exact 2+ classifications and reduces the conditional defect identity's outstanding premises from 39 to 35. It does not determine the varying bit, prove period 96, solve a new slab, expand positive-density coverage, or establish the global O(1) classifier. The pure local periodic-completion strategy and ordinary disagreement pruning did not close the problem. A useful next target would need to exploit the actual initial rank boundary or deeper slab interaction rather than repeat these saturated local rules.
