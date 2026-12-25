#!/usr/bin/env python3
"""Generate DIMACS CNFs for the infeasibility sides of Erdős #1024
(added 2026-12-25 for DRAT certificates).  For (n,t) in
(7,3),(9,3),(10,4),(11,4): no 3-uniform linear hypergraph on n vertices
has independence number <= t, i.e. f(n) >= t+1.
Encoding: one variable per triple (edge); linearity clauses forbidding
two edges sharing >=2 vertices; one clause per (t+1)-set requiring an
edge inside it.  No symmetry breaking.  Stdlib only.  Check:
  python3 make_cnf.py
  cadical proofs/n11_a4.cnf proofs/n11_a4.drat    # UNSAT
  drat-trim proofs/n11_a4.cnf proofs/n11_a4.drat  # s VERIFIED
All four shipped proofs (CaDiCaL 3.1.1, binary DRAT) were checked with
drat-trim: s VERIFIED."""
import itertools, os
HERE=os.path.dirname(os.path.abspath(__file__))
def main():
    out=os.path.join(HERE,"proofs"); os.makedirs(out,exist_ok=True)
    for n,t in [(7,3),(9,3),(10,4),(11,4)]:
        triples=list(itertools.combinations(range(n),3))
        eid={e:i+1 for i,e in enumerate(triples)}; clauses=[]
        for a,b in itertools.combinations(triples,2):
            if len(set(a)&set(b))>=2: clauses.append([-eid[a],-eid[b]])
        for X in itertools.combinations(range(n),t+1):
            clauses.append([eid[e] for e in itertools.combinations(X,3)])
        path=os.path.join(out,f"n{n}_a{t}.cnf")
        with open(path,"w") as f:
            f.write(f"p cnf {len(triples)} {len(clauses)}\n")
            for c in clauses: f.write(" ".join(map(str,c))+" 0\n")
        print(path,"vars",len(triples),"clauses",len(clauses))
if __name__=="__main__": main()
