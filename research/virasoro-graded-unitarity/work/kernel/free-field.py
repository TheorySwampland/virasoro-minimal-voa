"""Exact Yang--Lee null-vector comparison in the Heisenberg Fock metric."""

import sympy as s

a = s.symbols("a1:5")
q = 3/(2*s.sqrt(5))


def lower(n, polynomial):
    result = sum(j*a[j+n-1]*s.diff(polynomial, a[j-1]) for j in range(1, 5-n))
    result += (s.Rational(1, 2)*sum(a[j-1]*a[n-j-1] for j in range(1, n))
               + q*(n-1)*a[n-1])*polynomial
    return s.expand(result)


def fock_norm(polynomial):
    return s.simplify(sum(coefficient**2 * s.prod(s.factorial(e)*(i+1)**e
                                                for i,e in enumerate(exponents))
                          for exponents, coefficient in s.Poly(polynomial, *a).terms()))


t = lower(2, s.Integer(1))
chi = s.expand(lower(2, t)-s.Rational(3, 5)*lower(4, s.Integer(1)))
print("Q", q)
print("T", t, "Fock norm", fock_norm(t), "Shapovalov norm", -s.Rational(11, 5))
print("chi", chi, "Fock norm", fock_norm(chi), "Shapovalov norm", 0)
