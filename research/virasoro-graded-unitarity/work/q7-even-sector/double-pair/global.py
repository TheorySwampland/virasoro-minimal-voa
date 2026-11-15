"""Global-block polynomials for the exact Q4 correlator."""

from pathlib import Path
import json
from math import factorial
import sympy as s

HERE = Path(__file__).resolve().parent
z, u, x = s.symbols("z u x")


def invariant_polynomial(expression, degree):
    remainder = s.series(expression, z, 0, 2 * degree + 1).removeO().expand()
    result = 0
    for j in range(degree + 1):
        coefficient = remainder.coeff(z, 2 * j)
        result += coefficient * u ** j
        remainder -= coefficient * s.series((z ** 2 / (1 - z)) ** j,
                                            z, 0, 2 * degree + 1).removeO()
        remainder = remainder.expand()
    assert s.cancel(expression - result.subs(u, z ** 2 / (1 - z))) == 0
    return s.factor(result)


def block_polynomial(poly):
    result = 0
    for j in range(1, s.degree(poly, u) + 1):
        factor = s.prod(x - 2 * m * (2 * m - 1) for m in range(1, j))
        result += poly.expand().coeff(u, j) * factor / factorial(j - 1) ** 2
    return s.factor(result)


def main():
    source = json.loads((HERE / "fourpoint.json").read_text())
    c = s.Rational(source["central_charge"])
    fqq = z ** 8 * s.sympify(source["qqqq_rational"])
    fm = z ** 8 * s.sympify(source["ttqq_rational"])
    ft = c ** 2 / 4 * (1 + z ** 4 + z ** 4 / (1 - z) ** 4) + 2 * c * z ** 2 * (1 - z + z ** 2) / (1 - z) ** 2
    fg = z ** 8 * (1 + 4 / (1 - z) ** 4 + 1 / (1 - z) ** 8) / 4
    fb = s.Rational(9, 4) * z ** 8 * (1 + 16 / (1 - z) ** 2 + 36 / (1 - z) ** 4 + 16 / (1 - z) ** 6 + 1 / (1 - z) ** 8)
    polys = {"qq": invariant_polynomial(fqq, 8), "mixed": invariant_polynomial(fm, 4),
             "tt": invariant_polynomial(ft, 4), "oscillator": invariant_polynomial(fg, 8),
             "boson_eight": invariant_polynomial(fb, 8)}
    blocks = {key: block_polynomial(value) for key, value in polys.items()}
    reduced = s.factor(blocks["qq"] - blocks["mixed"] ** 2 / blocks["tt"])
    numerator, denominator = s.fraction(reduced)
    result = {"invariant_polynomial": {k: str(v) for k, v in polys.items()},
              "block_polynomial": {k: str(v) for k, v in blocks.items()},
              "quadratic_schur": str(reduced),
              "relative_quadratic_schur": str(s.factor(reduced / blocks["oscillator"])),
              "boson_eight_minus_nine": str(s.factor(blocks["boson_eight"] - 9 * blocks["oscillator"]))}
    result["new_line_values"] = [{"weight": h, "value": str(reduced.subs(x, h * (h - 1))),
                                   "relative": str(s.cancel(reduced / blocks["oscillator"]).subs(x, h * (h - 1)))}
                                  for h in range(8, 22, 2)]
    for h in (8, 10, 12, 14, 16, 20):
        shift = h * (h - 1)
        result[f"shift_{h}"] = {"numerator_positive": all(a >= 0 for a in s.Poly(numerator.subs(x, x + shift), x).all_coeffs()),
                                   "numerator_coefficients": [str(a) for a in s.Poly(numerator.subs(x, x + shift), x).all_coeffs()],
                                   "denominator_positive": all(a > 0 for a in s.Poly(denominator.subs(x, x + shift), x).all_coeffs())}
    relative = s.factor(reduced / blocks["oscillator"])
    for h, lower in ((12, 1000), (20, 2500), (24, 2600)):
        num, den = s.fraction(s.factor(relative - lower))
        shift = h * (h - 1)
        nc = s.Poly(num.subs(x, x + shift), x).all_coeffs()
        dc = s.Poly(den.subs(x, x + shift), x).all_coeffs()
        result[f"lower_bound_{lower}_from_{h}"] = {
            "shift": shift, "numerator": str(num), "denominator": str(den),
            "shifted_numerator_coefficients": [str(a) for a in nc],
            "shifted_denominator_coefficients": [str(a) for a in dc],
            "positive": all(a >= 0 for a in nc) and all(a > 0 for a in dc),
        }
    (HERE / "global.json").write_text(json.dumps(result, indent=2) + "\n")
    for key, value in result.items():
        if not key.startswith("shift"):
            print(key, value)


if __name__ == "__main__":
    main()
