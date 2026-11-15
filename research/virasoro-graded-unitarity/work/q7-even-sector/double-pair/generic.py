"""Exact polynomial central-charge dependence of the finite OPE pole data."""

from pathlib import Path
import importlib.util
import json
import sympy as s

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    calc = load("fourpoint", HERE / "fourpoint.py")
    glob = load("global_polynomial", HERE / "global.py")
    c, x = s.symbols("c x")
    z, u = glob.z, glob.u
    data = []
    # Virasoro commutators bound the degree of every required correlator
    # coefficient by four. Five rational evaluations reconstruct that known
    # finite polynomial exactly; no conformal-weight extrapolation is used.
    for central in range(5):
        calc.V = calc.Vacuum(central)
        q = [calc.rat(calc.inner(calc.qq_state(h), calc.qq_state(h))) for h in range(8)]
        m = [calc.rat(calc.inner(calc.tt_state(h), calc.qq_state(h))) for h in range(12)]
        data.append((central, q, m))
    q = [s.interpolate([(cc, qq[h]) for cc, qq, mm in data], c).factor() for h in range(8)]
    m = [s.interpolate([(cc, mm[h]) for cc, qq, mm in data], c).factor() for h in range(12)]
    norm = c * (5 * c + 22) / 10
    f = norm ** 2 + sum(q[h] * (z ** (h - 8) + (1 - z) ** (h - 8)) for h in range(8))
    b = s.symbols("b1:5")
    sol = s.solve([sum(b[k - 1] * s.binomial(k + j - 1, j) for k in range(1, 5)) - m[8 + j]
                   for j in range(4)], b)
    mixed = sum(m[h] * z ** (h - 8) for h in range(8)) + sum(sol[b[k - 1]] / (1 - z) ** k for k in range(1, 5))
    pqq = glob.block_polynomial(glob.invariant_polynomial(z ** 8 * f, 8))
    pm = glob.block_polynomial(glob.invariant_polynomial(z ** 8 * mixed, 4))
    pt = glob.block_polynomial(glob.invariant_polynomial(
        c ** 2 / 4 * (1 + z ** 4 + z ** 4 / (1 - z) ** 4)
        + 2 * c * z ** 2 * (1 - z + z ** 2) / (1 - z) ** 2, 4))
    pg = glob.block_polynomial(glob.invariant_polynomial(z ** 8 * (1 + 4 / (1 - z) ** 4 + 1 / (1 - z) ** 8) / 4, 8))
    schur = s.factor(pqq - pm ** 2 / pt)
    inverse = s.symbols("v")
    expansion = s.series(schur.subs(c, 1 / inverse) * inverse ** 4, inverse, 0, 2).removeO().expand()
    c4 = s.factor(expansion.coeff(inverse, 0))
    c3 = s.factor(expansion.coeff(inverse, 1))
    relative = s.factor(c3 / pg)
    result = {"qqqq_poles": [str(v) for v in q], "ttqq_coefficients": [str(v) for v in m],
              "qq_block": str(pqq), "mixed_block": str(pm), "tt_block": str(pt),
              "quadratic_schur": str(schur), "c4_coefficient": str(c4),
              "oscillator_block": str(pg), "c4_equals_oscillator": s.cancel(c4 - pg) == 0,
              "c3_coefficient": str(c3), "relative_c3": str(relative),
              "relative_c3_minus_44_over_5": str(s.factor(relative - s.Rational(44, 5)))}
    defect = s.factor(relative - s.Rational(44, 5))
    bound_num, bound_den = s.fraction(s.factor(s.Rational(70000) / x ** 2 - defect))
    result["defect_tail_certificate"] = {
        "bound": "70000/x**2", "shift": 380,
        "numerator": str(bound_num), "denominator": str(bound_den),
        "shifted_numerator_coefficients": [str(a) for a in s.Poly(bound_num.subs(x, x + 380), x).all_coeffs()],
        "shifted_denominator_coefficients": [str(a) for a in s.Poly(bound_den.subs(x, x + 380), x).all_coeffs()],
    }
    (HERE / "generic.json").write_text(json.dumps(result, indent=2) + "\n")
    for key in ("c4_equals_oscillator", "relative_c3", "relative_c3_minus_44_over_5"):
        print(key, result[key])


if __name__ == "__main__":
    main()
