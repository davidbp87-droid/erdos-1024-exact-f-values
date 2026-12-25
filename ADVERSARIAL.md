# Adversarial checks — #1024

- Witnesses verified by direct enumeration: linearity (no pair in two edges)
  and exact independence number.
- Negative controls (all rejected): nonlinear edge set, wrong claimed alpha,
  vertex out of range.
- ILP formulation double-checked: pair constraints <=> linear; hitting all
  (t+1)-sets <=> alpha<=t. Small cases (n=7,8,9 alpha<=3) infeasible in
  <0.1 s, consistent with Fano optimality.
- Solver-trusted caveat: infeasibility results have no independently
  checkable certificate; they rest on HiGHS. If a solver bug existed, the
  lower bounds f(9)>=4, f(10)>=5, f(11)>=5 would be affected; witness upper
  bounds f(9)<=4, f(10)<=5, f(13)<=6, f(15)<=6 stand regardless.
- Novelty risk: exact values f(9)=4, f(10)=5 may be folklore; no published
  table was found. Claim is the explicit witnesses + solver infeasibility,
  presented as finite data.
