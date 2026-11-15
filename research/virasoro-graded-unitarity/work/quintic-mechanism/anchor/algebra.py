"""Exact polynomial identities for the quintic anchor mechanism.

Run: uv run --with sympy python <this-file>
"""

import sympy as s


c, t = s.symbols("c t")
a4 = t*(t-2)*(t+1)/40
a2 = t*(t-4)*(t+1)/12
a1 = t*(t-2)*(t-4)/15
R = t*(t-2)*(t-4)*(t+1)

for degree in range(1, 6):
    remainder = s.factor((-t)**degree
                         - (a4*(-4)**degree-a2*(-2)**degree-a1))
    print("degree", degree, "remainder", remainder)
    expected = 0 if degree <= 3 else (R if degree == 4 else -R*(t+5))
    assert s.expand(remainder-expected) == 0


def gaussian(partition, charge):
    return s.prod(charge+2*j-i-1
                  for i, row in enumerate(partition, 1)
                  for j in range(1, row+1))


def pair_cartan(partition):
    degree = sum(partition)
    contents = sum(j-i for i, row in enumerate(partition, 1)
                   for j in range(1, 2*row+1))
    return s.Rational(contents+degree*(degree-2), 6)


quartic = [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]
for partition in quartic:
    combined = s.factor(a4*gaussian(partition, -4)
                        - a2*gaussian(partition, -2)
                        - a1*gaussian(partition, 1))
    assert s.expand(combined-gaussian(partition, -t)+R) == 0
    print("eight-current channel", partition, combined)

quintic = [(5,), (4, 1), (3, 2), (3, 1, 1), (2, 2, 1),
           (2, 1, 1, 1), (1, 1, 1, 1, 1)]
for partition in quintic:
    h = pair_cartan(partition)
    difference = s.factor(R*(3*h-t-15)-gaussian(partition, -t))
    print("top channel", partition, "Cartan sum", h, "upper-bound difference", difference)

print("Lee-Yang top negative margin", s.factor((R*(t+3)).subs(t, s.Rational(22,5))))
print("Lee-Yang interpolation margin",
      s.factor((R*(t+5-s.Rational(29,7))).subs(t, s.Rational(22,5))))

countermodels = {
    "three-anchor sign model": c**5-200*c*(c+4)*(c-1),
    "positive-charge sign model": c*(c+5)*(c+s.Rational(21,5))*((c-3)**2+1),
}
for name, polynomial in countermodels.items():
    print(name, s.expand(polynomial))
    print("anchor and target values",
          [(str(charge), str(s.factor(polynomial.subs(c, charge))))
           for charge in [-4, -2, 1, -s.Rational(22,5)]])
