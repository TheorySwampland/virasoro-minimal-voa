"""Exact endpoint certificate for the per_8 mixed functional."""

from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import json


def shift(coefficient, origin):
    return [sum(coefficient[j] * comb(j, i) * origin ** (j - i)
                for j in range(i, len(coefficient)))
            for i in range(len(coefficient))]


origin = 870
g = [2822400, -5040, 1212, -68, 1]
remainder = [-11289600, 15120, -2424, 68]
g_shift = shift(g, origin)
remainder_shift = shift(remainder, origin)
pg = F((origin - 30) * (origin - 12) * (origin - 2)
       * sum(value * origin ** i for i, value in enumerate(g)), 101606400)
nq, cycle = F(6324, 245), F(17585, 3)
endpoint = F(1000, 999) * F(27, 4) * nq**2 * cycle**2 * 3 * 8**3 / (59 * pg)
exp_lower = sum(F(7, 2)**j / factorial(j) for j in range(9))
checks = {
    "G_shift_positive": all(value > 0 for value in g_shift),
    "log_derivative_shift_positive": all(value > 0 for value in remainder_shift),
    "log_30_less_than_7_over_2": exp_lower > 30,
    "e_less_than_11_over_4": sum(F(1, factorial(j)) for j in range(5)) + F(1, 100) < F(11, 4),
    "exponential_endpoint_less_than_3": F(11, 4) * F(167, 155) < 3,
    "norm_endpoint_less_than_5_over_4": endpoint < F(5, 4),
    "cluster_projection_factor": 1 - F(12, 45000) > F(999, 1000),
}
record = {"weight_endpoint": 30, "cycle_constant": str(cycle),
          "P_G_endpoint": str(pg), "G_shift": g_shift,
          "log_derivative_shift": remainder_shift,
          "squared_norm_bound": str(endpoint), "checks": checks,
          "passed": all(checks.values())}
Path(__file__).with_name("mixed-certificate.json").write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"passed": record["passed"], "squared_norm_bound": str(endpoint)}))
