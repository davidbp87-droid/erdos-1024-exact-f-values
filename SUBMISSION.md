# Submission — Erdős problem #1024

Repository: https://github.com/davidbp87-droid/erdos-1024-exact-f-values

Exact small values of f(n) in Erdős problem #1024: f(n) is the
largest integer such that every 3-uniform linear hypergraph on n vertices has
an independent set of size f(n). The order f(n) ~ (n log n)^{1/2} is known
(Phelps-Rodl); exact finite values are the subject here. No table of exact
small values was found in searches on 2026-12-24.

## Result

- f(7)=4 (Fano plane, alpha=4; no linear hypergraph on 7 vertices has
  alpha<=3).
- f(9)=4 (witness with alpha=4 in witnesses.json; alpha<=3 infeasible).
- f(10)=5 (witness with alpha=5; alpha<=4 infeasible).
- f(11)>=5 (alpha<=4 infeasible); alpha<=5 on 11 vertices was not decided
  (ILP timeouts; simulated annealing repeatedly reached exactly 2 bad
  6-sets, suggesting f(11)=6 is possible but unproved here).
- Upper bounds f(13)<=6, f(15)<=6 from cyclic Steiner triple systems
  STS(13), STS(15) with alpha=6.

## Method

ILP decision form (pilot1024b.py, SciPy/HiGHS): binary edge variables,
pair constraints for linearity, hitting constraints for every (t+1)-set.
Constructions by ILP / simulated annealing (sa1024.c).

## Verification and caveat

`python3 verify.py` (stdlib) verifies linearity and exact alpha of all
witnesses by enumeration, plus negative controls. **Infeasibility claims
(f(9)>=4, f(10)>=5, f(11)>=5, f(7)>=4) are solver-trusted** (HiGHS
infeasibility reports, no proof certificate). Witness upper bounds are
unconditional. See ADVERSARIAL.md.


## Authorship and disclosure

- Submitted by: David Balsa <davidbp87@gmail.com>
- Consent to publish: yes.
- AI disclosure: this work was carried out with Muse (Meta) Spark 1.3.
  David Balsa authorized the work and did not personally check the mathematics.
- Peer review: none. This is an unrefereed computational partial result;
  it does not claim a complete solution of the problem or any prize.
