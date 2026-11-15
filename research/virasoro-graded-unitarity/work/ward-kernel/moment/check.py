"""Necessary mixed-moment positivity for a scalar representing measure.

The polynomial basis is e1^a e2^b e3^c after removing the Vandermonde square.
Run: uv run --with python-flint --with sympy python <this-file>
"""

from functools import cache
from pathlib import Path
import argparse
import json
import sys

import sympy as sp
from flint import fmpq, fmpq_mat

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/"computation"))
from gram import Vacuum, partitions

z=sp.symbols("z0:3")
elementary=(sum(z), z[0]*z[1]+z[0]*z[2]+z[1]*z[2], sp.prod(z))
delta2=sp.Poly(sp.prod(z[i]-z[j] for i in range(3) for j in range(i+1,3))**2,*z)
vacuum=Vacuum("-22/5")


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def degree(a):
    return sum((i+1)*n for i,n in enumerate(a))


@cache
def exponents(d):
    return tuple((a,b,c) for c in range(d//3+1) for b in range((d-3*c)//2+1)
                 for a in [d-2*b-3*c])


@cache
def polynomial(a):
    return delta2*sp.Poly(sp.prod(e**n for e,n in zip(elementary,a)),*z)


@cache
def metric(d):
    h=12+d
    basis=sorted((state for state in partitions(h) if len(state)<=3
                  and all(a-b>=2 for a,b in zip(state,state[1:]))),key=lambda state:(len(state),state))
    lower=sum(len(state)<3 for state in basis)
    g=fmpq_mat([[vacuum.inner(a,b) for b in basis] for a in basis])
    # The bottom-right inverse block is the inverse Schur complement.
    gi=g.inv()
    c_inverse=fmpq_mat([[-gi[i,j] for j in range(lower,len(basis))] for i in range(lower,len(basis))])
    alpha=exponents(d)
    coeff=fmpq_mat([[fmpq(str(polynomial(a).coeff_monomial(tuple(n-2 for n in state))))
                     for a in alpha] for state in basis[lower:]])
    result=coeff.transpose()*c_inverse*coeff
    return alpha,result


@cache
def moment(a,b):
    if degree(a)!=degree(b):
        return fmpq(0)
    alpha,m=metric(degree(a))
    return m[alpha.index(a),alpha.index(b)]


def matrix(max_degree,charge,localize=None):
    labels=[]
    for qdegree in range(max_degree+1):
        pdegree=qdegree+charge
        if pdegree<0 or pdegree+qdegree>max_degree:
            continue
        labels.extend((a,b) for a in exponents(pdegree) for b in exponents(qdegree))
    def entry(a,b,c,d):
        left,right=add(a,d),add(c,b)
        value=moment(left,right)
        if localize is not None:
            shift,bound=localize
            value=bound*value-moment(add(left,shift),add(right,shift))
        return value
    return labels,fmpq_mat([[entry(a,b,c,d) for c,d in labels] for a,b in labels])


def ldlt_witness(matrix):
    """Exact congruence with a vector witnessing the first negative pivot."""
    n=matrix.nrows()
    a=[[matrix[i,j] for j in range(n)] for i in range(n)]
    vectors=[[fmpq(int(i==j)) for j in range(n)] for i in range(n)]
    positive=negative=zero=0
    for k in range(n):
        pivot=next((i for i in range(k,n) if a[i][i]),None)
        if pivot is None:
            pair=next(((i,j) for i in range(k,n) for j in range(i+1,n) if a[i][j]),None)
            if pair is None:
                zero=n-k
                break
            i,j=pair
            for t in range(n):a[i][t]+=a[j][t]
            for t in range(n):a[t][i]+=a[t][j]
            vectors[i]=[x+y for x,y in zip(vectors[i],vectors[j])]
            pivot=i
        if pivot!=k:
            a[k],a[pivot]=a[pivot],a[k]
            for row in a:row[k],row[pivot]=row[pivot],row[k]
            vectors[k],vectors[pivot]=vectors[pivot],vectors[k]
        diagonal=a[k][k]
        if diagonal<0:
            return {"negative_pivot":str(diagonal),"witness":[str(x) for x in vectors[k]],"index":k}
        positive+=1
        for i in range(k+1,n):
            factor=a[i][k]/diagonal
            if factor:
                vectors[i]=[x-factor*y for x,y in zip(vectors[i],vectors[k])]
                for j in range(i,n):
                    a[i][j]-=factor*a[k][j]
                    a[j][i]=a[i][j]
    return {"positive":positive,"zero":zero}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--degree",type=int,default=8)
    parser.add_argument("--output",type=Path)
    parser.add_argument("--localize",choices=["none","e1","e2","e3"],default="none")
    args=parser.parse_args()
    record=[]
    bounds={"e1":((1,0,0),9),"e2":((0,1,0),9),"e3":((0,0,1),1)}
    localize=bounds.get(args.localize)
    for charge in range(args.degree+1):
        labels,m=matrix(args.degree,charge,localize)
        result={"degree":args.degree,"charge":charge,"dimension":len(labels),"localize":args.localize}
        result.update(ldlt_witness(m))
        if "negative_pivot" in result:
            result["labels"]=labels
        record.append(result)
        print(json.dumps(result),flush=True)
        if "negative_pivot" in result:
            break
    if args.output:args.output.write_text(json.dumps(record,indent=2)+"\n")


if __name__=="__main__":main()
