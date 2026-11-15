"""Investigate shifted coefficient-matrix positivity in the length-three QP block.

Run: uv run --with python-flint --with sympy python coefficient.py --max-weight 20
This imports the previous exact commutator engine without changing its files.
"""

import argparse
import json
import sys
from pathlib import Path

from flint import fmpq,fmpq_poly
from sympy import Matrix,Rational

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'computation'))
from gram import Vacuum,partitions,add_scaled,inertia
from certificate import normal_order


def canonical_action(vacuum,mode,word):
    result={}
    for state,coefficient in vacuum.act(mode,word).items():
        add_scaled(result,normal_order(state),coefficient)
    return result


def qp_basis(weight):
    basis=sorted((s for s in partitions(weight) if len(s)<=3),key=lambda s:(len(s),s))
    previous=sorted((s for s in partitions(weight-1) if len(s)<=3),key=lambda s:(len(s),s))
    lookup={s:i for i,s in enumerate(previous)}
    action=[[Rational(0) for _ in basis] for _ in previous]
    vacuum=Vacuum(0)
    for j,state in enumerate(basis):
        for target,coefficient in canonical_action(vacuum,1,state).items():
            action[lookup[target]][j]=Rational(str(coefficient))
    columns=Matrix(action).nullspace()
    # RREF free columns are ordered by PBW length, hence the possible G2
    # quasiprimary is first. Check the nesting explicitly.
    vectors=[[fmpq(str(x)) for x in column] for column in columns]
    lengths=[max(len(state) for state,coef in zip(basis,v) if coef) for v in vectors]
    assert lengths==sorted(lengths)
    assert lengths.count(2)==int(weight%2==0)
    return basis,vectors,lengths


def polynomial_gram(vacuum,basis,vectors):
    n=len(basis)
    gram=[[fmpq_poly([0]) for _ in basis] for _ in basis]
    for i in range(n):
        for j in range(i+1):
            gram[i][j]=gram[j][i]=fmpq_poly(vacuum.inner(basis[i],basis[j]))
    sparse=[[(i,x) for i,x in enumerate(v) if x] for v in vectors]
    return [[sum((x*y*gram[i][j] for i,x in a for j,y in b),fmpq_poly([0]))
             for b in sparse] for a in sparse]


def inspect(weight):
    basis,vectors,lengths=qp_basis(weight)
    vacuum=Vacuum(0);vacuum.c=fmpq_poly([0,1])
    gram=polynomial_gram(vacuum,basis,vectors)
    c=fmpq_poly([0,1])
    if weight%2==0:
        a=gram[0][0]
        polynomial=[[(gram[0][i]*gram[0][j]-a*gram[i][j])/(c*c)
                     for j in range(1,len(gram))] for i in range(1,len(gram))]
        dimension=len(gram)-1
    else:
        polynomial=[[entry/c for entry in row] for row in gram]
        dimension=len(gram)
    shifts=[]
    for threshold in [fmpq(0),fmpq(22,5),fmpq(68,7)]:
        substitution=fmpq_poly([-threshold,-1])
        transformed=[[entry(substitution) for entry in row] for row in polynomial]
        degree=max((entry.degree() for row in transformed for entry in row),default=-1)
        coefficient_inertia=[]
        for power in range(degree+1):
            matrix=[[entry[power] for entry in row] for row in transformed]
            coefficient_inertia.append(list(inertia(matrix)))
        shifts.append({'threshold':str(threshold),'coefficient_inertia':coefficient_inertia,
                       'all_coefficients_psd':all(x[1]==0 for x in coefficient_inertia)})
    record={'weight':weight,'dimension':dimension,'shifts':shifts,
            'basis':[[[list(state),str(coef)] for state,coef in zip(basis,v) if coef]
                     for v in vectors],
            'polynomial':[[[str(x) for x in entry] for entry in row] for row in polynomial],
            'gram':[[[str(x) for x in entry] for entry in row] for row in gram]}
    Vacuum.insert.cache_clear();Vacuum.act.cache_clear();Vacuum.inner.cache_clear()
    return record


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-weight',type=int,default=20)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    handle=args.output.open('w') if args.output else None
    try:
        for weight in range(6,args.max_weight+1):
            record=inspect(weight)
            print(json.dumps({k:v for k,v in record.items() if k not in ['basis','polynomial']}),flush=True)
            if handle:
                handle.write(json.dumps(record)+'\n');handle.flush()
    finally:
        if handle:handle.close()


if __name__=='__main__':main()
