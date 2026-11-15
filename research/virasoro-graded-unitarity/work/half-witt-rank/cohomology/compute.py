"""Exact graded H^1 of the positive half-Witt algebra on the Yang--Lee E2 module.

No actual metric is used. The full finite set of cocycle equations is checked
alongside the two displayed relation matrices at each requested weight.
"""

import argparse
import hashlib
import json
from functools import cache
from math import factorial,gcd,lcm
from pathlib import Path

import sympy as S

HERE=Path(__file__).resolve().parent
s,t=S.symbols('s t')


@cache
def basis(weight):
    degree=weight-6
    if degree<0:return ()
    return tuple((degree-2*b,b) for b in range(degree//2+1))


@cache
def power_sum(n):
    if n==0:return S.Integer(2)
    if n==1:return s
    return S.expand(s*power_sum(n-1)-t*power_sum(n-2))


@cache
def action(n,weight):
    source=basis(weight);target=basis(weight-n)
    dual=S.zeros(len(source),len(target))
    multiplication=(n+5)*power_sum(n)+sum((power_sum(i)*power_sum(n-i) for i in range(1,n)),S.Integer(0))
    for j,(a,b) in enumerate(target):
        f=s**a*t**b
        g=S.Poly(S.expand(power_sum(n+1)*S.diff(f,s)+t*power_sum(n)*S.diff(f,t)+multiplication*f),s,t)
        for i,(c,d) in enumerate(source):dual[i,j]=g.coeff_monomial(s**c*t**d)
    return dual.T


def a1_power(weight,count):
    result=S.eye(len(basis(weight)))
    for j in range(count):result=action(1,weight-j)*result
    return result


def normalized_vmap(h,n):
    if n==1:return S.zeros(len(basis(h-1)),len(basis(h-2)))
    return (-1)**(n-2)*a1_power(h-2,n-2)/factorial(n-2)


def stack(matrices,columns):
    return S.Matrix.vstack(*matrices) if matrices else S.zeros(0,columns)


def primitive(vector):
    denominator=lcm(*(int(x.q) for x in vector))
    values=[int(x*denominator) for x in vector]
    divisor=0
    for value in values:divisor=gcd(divisor,abs(value))
    values=[x//divisor for x in values]
    if next(x for x in values if x)!=abs(next(x for x in values if x)):values=[-x for x in values]
    return S.Matrix(values)


def encode(matrix):
    return [[str(x) for x in matrix.row(i)] for i in range(matrix.rows)]


def inspect(h):
    w=h-2;dimension=len(basis(w))
    f5=a1_power(w,3)+6*action(2,w-1)*a1_power(w,1)+6*action(3,w)
    f7=3*a1_power(w,5)+20*action(2,w-3)*a1_power(w,3)+120*action(5,w)
    displayed=stack([f5,f7],dimension)
    pairs=[];equations=[]
    for n in range(1,h):
        for m in range(n+1,h-n-6+1):
            block=action(n,h-m)*normalized_vmap(h,m)-action(m,h-n)*normalized_vmap(h,n)
            block-=(n-m)*normalized_vmap(h,n+m)
            pairs.append({'n':n,'m':m,'target_weight':h-n-m,'matrix':encode(block)})
            equations.append(block)
    full=stack(equations,dimension)
    assert full.rank()==displayed.rank()
    assert full.col_join(displayed).rank()==full.rank()
    a1=action(1,h)
    assert a1.rank()==a1.rows
    gauge=S.Matrix.hstack(*a1.nullspace()) if a1.nullspace() else S.zeros(a1.cols,0)
    coboundary=action(2,h)*gauge
    assert full*coboundary==S.zeros(full.rows,coboundary.cols)
    kernel=[primitive(v) for v in full.nullspace()]
    image=coboundary.columnspace()
    span=S.Matrix.hstack(*image) if image else S.zeros(dimension,0)
    representatives=[]
    for vector in kernel:
        if span.row_join(vector).rank()>span.rank():
            representatives.append(vector);span=span.row_join(vector)
    assert len(representatives)==len(kernel)-coboundary.rank()
    cocycles=[]
    for representative in representatives:
        cocycles.append({'v2':[str(x) for x in representative],
                         'components':{str(n):[str(x) for x in normalized_vmap(h,n)*representative]
                                       for n in range(1,h-5)}})
    result={'weight':h,'v2_weight':w,'v2_dual_monomials':[f's^{a} t^{b}' for a,b in basis(w)],
            'v2_dimension':dimension,'F5_rank':f5.rank(),'F5_F7_rank':displayed.rank(),
            'full_cocycle_rank':full.rank(),'cocycle_dimension':len(kernel),
            'residual_coboundary_rank':coboundary.rank(),'H1_dimension':len(representatives),
            'F5':encode(f5),'F7':encode(f7),'full_pair_equations':pairs,
            'cocycle_kernel_basis':[[str(x) for x in v] for v in kernel],
            'gauge_basis':encode(gauge),'coboundary':encode(coboundary),
            'cohomology_representatives':cocycles,
            'presentation_check':'The F5,F7 kernel equals the kernel of every admissible positive-half pair equation at this weight.'}
    print(json.dumps({k:result[k] for k in ['weight','v2_dimension','F5_rank','F5_F7_rank','cocycle_dimension','residual_coboundary_rank','H1_dimension']}),flush=True)
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--weight',type=int,nargs='+',default=[12,13,14])
    parser.add_argument('--append',action='store_true')
    args=parser.parse_args();path=HERE/'result.json'
    records=json.loads(path.read_text()) if args.append else []
    assert not set(args.weight)&{r['weight'] for r in records}
    records.extend(inspect(h) for h in args.weight)
    records.sort(key=lambda r:r['weight'])
    path.write_text(json.dumps(records,indent=2)+'\n')
    certificate={'status':'passed','method':'Exact algebraic half-Witt maps on the dual Delta^2 C[s,t] module; no metric input.',
                 'weights':[r['weight'] for r in records],
                 'H1_dimensions':{str(r['weight']):r['H1_dimension'] for r in records},
                 'full_pair_equations_verified':True,
                 'data_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                 'scope':'Only the displayed finite cohomological degrees; no tail cutoff is inferred solely from these computations.',
                 'review_status':'exact cohomological calculation; not independently reviewed'}
    (HERE/'certificate.json').write_text(json.dumps(certificate,indent=2)+'\n')


if __name__=='__main__':main()
