# Follow-up Erdős #1024

Follow-up (2026-12-25, review): DRAT certificates added for all infeasibility sides f(7)>=4, f(9)>=4, f(10)>=5, f(11)>=5. proofs/ contains CNF+DRAT for (n,t)=(7,3),(9,3),(10,4),(11,4): one variable per triple, linearity clauses (no two edges share >=2 vertices), one clause per (t+1)-set requiring an edge inside it, no symmetry breaking. make_cnf.py (stdlib only) regenerates the CNFs; proofs are CaDiCaL 3.1.1 binary DRAT, each checked with drat-trim: s VERIFIED. These sides are no longer solver-trusted. Values unchanged; f(11) exact value still not decided here.

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
AI disclosure: produced by Muse (Meta), model Muse Spark 1.3; David authorised the work and publication but has not personally checked the mathematics. Not human peer reviewed.
