"""Put the c=-22/5 constant coefficient in the natural e2,e3 symbol basis."""

import json
from itertools import permutations
from math import factorial
from pathlib import Path

from flint import fmpq,fmpq_poly
from sympy import symbols,Matrix,Poly,expand,Rational

HERE=Path(__file__).resolve().parent
x,y=symbols('x y')
variables=[x,y,-x-y]
t=x*x+x*y+y*y
u=-x*y*(x+y)


def top_symbol(vector):
    result=0
    for state,coefficient in vector:
        if len(state)!=3:continue
        indices=[n-2 for n in state]
        denominator=6
        for k in indices:denominator*=factorial(k)
        term=sum(variables[0]**ks[0]*variables[1]**ks[1]*variables[2]**ks[2]
                 for ks in permutations(indices))/denominator
        result+=Rational(coefficient)*term
    return expand(result)


def symbol_matrix(record):
    n=record['weight']-6
    pairs=[(a,b) for b in range(n//3+1) for a in range(n//2+1) if 2*a+3*b==n]
    monomials=[expand(t**a*u**b) for a,b in pairs]
    qp=record['basis'][int(record['weight']%2==0):]
    symbols=[top_symbol(v) for v in qp]
    coefficients=lambda p:[Poly(p,x,y).coeff_monomial(x**k*y**(n-k)) for k in range(n+1)]
    target=Matrix.hstack(*[Matrix(coefficients(p)) for p in monomials]) if monomials else Matrix([])
    columns=[target.gauss_jordan_solve(Matrix(coefficients(p)))[0] for p in symbols]
    return pairs,Matrix.hstack(*columns) if columns else Matrix([])


def inspect(record):
    pairs,change=symbol_matrix(record)
    if not pairs:return {'weight':record['weight'],'dimension':0}
    inverse=change.inv()
    matrix=Matrix([[Rational(str(fmpq_poly([fmpq(s) for s in entry])(-fmpq(22,5))))
                    for entry in row] for row in record['polynomial']])
    natural=inverse.T*matrix*inverse
    positives=[(i,j,str(natural[i,j])) for i in range(len(pairs)) for j in range(i+1,len(pairs))
               if natural[i,j]>0]
    kernel=natural.nullspace()
    return {'weight':record['weight'],'dimension':len(pairs),'monomial_exponent':pairs,
            'positive_offdiagonal':positives,
            'kernel':[[str(x) for x in v] for v in kernel],
            'constant_matrix':[[str(x) for x in natural.row(i)] for i in range(len(pairs))]}


def main():
    records=[json.loads(line) for line in (HERE/'coefficient.jsonl').read_text().splitlines()]
    output=[inspect(r) for r in records]
    (HERE/'laplacian.json').write_text(json.dumps(output,indent=2)+'\n')
    for row in output:print({k:v for k,v in row.items() if k!='constant_matrix'})


if __name__=='__main__':main()
