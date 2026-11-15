"""Exact endpoint certificate for the analytic q=7 mixed-functional tail.

Run with uv run python <this-file>. No conformal-weight scan is performed.
"""

from fractions import Fraction as Q
from math import comb, factorial
import json


def shift(coefficients, center):
    return [sum(coefficients[k]*comb(k,j)*center**(k-j)
                for k in range(j,len(coefficients)))
            for j in range(len(coefficients))]


g = [2822400,-5040,1212,-68,1]
growth = [-8467200,10080,-1212,0,1]
assert all(t>0 for t in shift(g,870))
assert all(t>0 for t in shift(growth,870))
assert shift([420,-95,3],30) == [270,85,3]
assert sum((Q(25,6)**k/factorial(k) for k in range(21)),Q(0)) > 63

h=68
x=h*(h-1)
pg=Q((x-30)*(x-12)*(x-2)*(x**4-68*x**3+1212*x*x-5040*x+2822400),101606400)
b=Q(1568352,8575)
j=Q(37,48)
bound=(4374*b*b*400*Q(comb(h-1,7)*comb(2*h-2,h-1),2*4**(h-8))
       *j**4/(Q(999,1000)*pg))
assert bound < 26000
assert 26000 < 162**2
assert Q(162)+Q(5,4)<164
assert 164**2 < 30000

print(json.dumps({"status":"passed","first_weight":h,
                  "endpoint_squared_bound":str(bound),
                  "endpoint_target":26000,
                  "combined_squared_bound":164**2,
                  "combined_target":30000,
                  "growth_shift":shift(growth,870),
                  "logarithmic_derivative_shift":shift([420,-95,3],30)},indent=2))
