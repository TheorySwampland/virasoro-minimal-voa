"""Exact arithmetic certificate for the analytic Jacobi tail endpoints.

Run: uv run python <this-file>
No weight scan is performed.
"""

from fractions import Fraction as Q
from math import factorial
import json


def exp_lower(x, degree=20):
    return sum((x**j / factorial(j) for j in range(degree+1)), Q(0))


e_upper = sum((Q(1, factorial(j)) for j in range(9)), Q(0)) + Q(10, 9*factorial(9))
assert e_upper < Q(68, 25)

traces = {1: Q(1), 2: Q(1, 2), 3: Q(6, 18), 4: Q(8, 128)+Q(16, 96)}
d3 = 8+12*traces[2]+4*traces[3]
d4 = 16+48*traces[2]+12*traces[2]**2+32*traces[3]+12*traces[4]
assert d3 == Q(46, 3)
assert d4 == Q(677, 12)

records = []
for p,h,log_bound,target,d in [(3,58,Q(65,16),Q(2),d3),
                               (4,212,Q(43,8),Q(41,4),d4)]:
    n = h-2*p
    m = h*h-4*p*p-1
    assert m == n*(n+4*p)-1
    assert n*(n+4*p-1) == m-n+1
    assert exp_lower(log_bound) > h
    exponent_correction = Q(p*(4*p-1),m)
    assert exponent_correction < 1
    assert Q(68,25)/(1-exponent_correction) < Q(11,4)
    constant = Q(3**p*p,factorial(p))*d*d
    tail = constant*Q(11,4)*(1+2*log_bound)**(p-1)/((h-1)*h*(2*h-1))
    assert tail < target
    records.append({"p":p,"first_weight":h,"posterior_size":m,
                    "cycle_envelope":str(d),"constant":str(constant),
                    "rational_tail_bound":str(tail),"target":str(target),
                    "passed":True})

print(json.dumps({"cycle_trace":{str(k):str(v) for k,v in traces.items()},
                  "endpoint":records},indent=2))
