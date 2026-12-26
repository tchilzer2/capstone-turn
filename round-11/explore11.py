"""Round 11, exploratory (after the run, not pre-registered): where does the Hit-walk model miss on V and on primes < 50,000?"""
import json, os, sys
sys.set_int_max_str_digits(0)
from sympy import cyclotomic_poly, factorint, Symbol, divisors, primerange
sys.argv = [sys.argv[0]]
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "study11.py"), encoding="utf-8").read().split("out = {}")[0])
x = Symbol('x'); V = {}
for n in range(1, 61):
    for q in factorint(int(cyclotomic_poly(n, x).subs(x, 10)), use_ecm=True):
        if q not in (2, 3, 5): V[q] = next(d for d in divisors(n) if pow(10, d, q) == 1)
rows = []
for p in sorted(V):
    T, s9, digs = walk(p); l = analyze(p, T, s9, digs)
    if 0 < l["P"] < 1:
        rows.append(dict(p=str(p), T=T, N=l["N"], P=round(l["P"], 4), silent=l["silent"],
                         # state (s mod 3) at tick T/2 and the first non-hold class: what the model treats as free
                         first_class=next((d % 3 for d in digs if d in NONHOLD), None)))
by = {}
for r in rows:
    key = ("even" if r["T"] % 2 == 0 else "odd", r["N"]); b = by.setdefault(str(key), [0, 0, 0.0]); b[0] += 1; b[1] += r["silent"]; b[2] += r["P"]
first = {c: sum(1 for r in rows if r["first_class"] == c) for c in (1, 2)}
res = {"V_fractional": rows, "V_by_parity_and_N": {k: {"loops": v[0], "silent": v[1], "expected": round(v[2], 3)} for k, v in sorted(by.items())},
       "V_first_nonhold_class_counts": first}
json.dump(res, open(os.path.join(HERE, "explore11.json"), "w", encoding="utf-8"), indent=1)
print(json.dumps(res["V_by_parity_and_N"], indent=0)); print("first class:", first)
