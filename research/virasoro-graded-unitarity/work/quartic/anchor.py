"""Structural quartic anchor experiment in c-independent leading-orthogonal lifts."""

import argparse
import json
import sys
from collections import Counter
from itertools import permutations
from math import factorial
from pathlib import Path

from flint import fmpq,fmpq_poly
from sympy import Matrix,Rational

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'computation'))
from gram import Vacuum,partitions,add_scaled,inertia
from certificate import normal_order


def canonical_action(vacuum,mode,word):
    result={}
    for state,coefficient in vacuum.act(mode,word).items():
        add_scaled(result,normal_order(state),coefficient)
    return result


def qp_basis(weight):
    basis=sorted((s for s in partitions(weight) if len(s)<=4),key=lambda s:(len(s),s))
    previous=sorted((s for s in partitions(weight-1) if len(s)<=4),key=lambda s:(len(s),s))
    lookup={s:i for i,s in enumerate(previous)}
    action=[[Rational(0) for _ in basis] for _ in previous]
    vacuum=Vacuum(0)
    for j,state in enumerate(basis):
        for target,coefficient in canonical_action(vacuum,1,state).items():
            action[lookup[target]][j]=Rational(str(coefficient))
    columns=Matrix(action).nullspace()
    vectors=[[fmpq(str(x)) for x in column] for column in columns]
    lengths=[max(len(state) for state,coef in zip(basis,v) if coef) for v in vectors]
    assert lengths==sorted(lengths)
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


def leading_orthogonalize(gram,lengths):
    n=len(gram)
    g=[row[:] for row in gram]
    lift=Matrix.eye(n)
    for degree in [3,4]:
        target=[i for i,p in enumerate(lengths) if p==degree]
        for lower_degree in range(degree-1,1,-1):
            lower=[i for i,p in enumerate(lengths) if p==lower_degree]
            if not lower or not target:continue
            metric=Matrix([[Rational(str(g[i][j][lower_degree])) for j in lower] for i in lower])
            cross=Matrix([[Rational(str(g[i][j][lower_degree])) for j in target] for i in lower])
            correction=metric.inv()*cross
            change=Matrix.eye(n)
            for i,index in enumerate(lower):
                for j,column in enumerate(target):change[index,column]-=correction[i,j]
            entries=[[(i,fmpq(str(change[i,j]))) for i in range(n) if change[i,j]] for j in range(n)]
            g=[[sum((a*b*g[i][j] for i,a in x for j,b in y),fmpq_poly([0]))
                for y in entries] for x in entries]
            lift=lift*change
    return g,lift


def pair_restriction(basis,vector):
    result={}
    for state,coefficient in zip(basis,vector):
        if len(state)!=4 or not coefficient:continue
        indices=tuple(n-2 for n in state)
        multiplicity=Counter(indices)
        norm=fmpq(1)
        for k,count in multiplicity.items():
            norm*=factorial(count)*(fmpq((k+1)*(k+2)*(k+3),12)**count)
        for exponents in set(permutations(indices)):
            key=(exponents[0]+exponents[1],exponents[2],exponents[3])
            result[key]=result.get(key,fmpq(0))+coefficient*norm
    return result


def cluster_basis(basis,vectors,lengths):
    indices=[i for i,p in enumerate(lengths) if p==4]
    restrictions=[pair_restriction(basis,vectors[i]) for i in indices]
    monomials=sorted(set().union(*(r.keys() for r in restrictions)))
    matrix=Matrix([[Rational(str(r.get(m,0))) for r in restrictions] for m in monomials])
    null=matrix.nullspace()
    return indices,Matrix.hstack(*null) if null else Matrix.zeros(len(indices),0)


def exact_inertia(matrix):
    return list(inertia([[fmpq(str(x)) for x in matrix.row(i)] for i in range(matrix.rows)]))


def inspect(weight):
    basis,vectors,lengths=qp_basis(weight)
    vacuum=Vacuum(0);vacuum.c=fmpq_poly([0,1])
    original=polynomial_gram(vacuum,basis,vectors)
    gram,lift=leading_orthogonalize(original,lengths)
    quartic,cluster=cluster_basis(basis,vectors,lengths)
    quadratic=[i for i,p in enumerate(lengths) if p==2]
    cubic=[i for i,p in enumerate(lengths) if p==3]
    n=len(lengths);k=cluster.cols
    cluster_lift=Matrix.zeros(n,k)
    for i,index in enumerate(quartic):
        for j in range(k):cluster_lift[index,j]=cluster[i,j]
    even_lift=Matrix.hstack(*(Matrix.eye(n)[:,i] for i in quadratic),cluster_lift)
    polynomial_even=[]
    for power in range(5):
        coefficient=Matrix([[Rational(str(entry[power])) for entry in row] for row in gram])
        polynomial_even.append(even_lift.T*coefficient*even_lift)
    evaluations=[]
    for charge in [fmpq(-2),-fmpq(22,5),fmpq(1)]:
        q=Rational(str(charge))
        even=sum((q**power*m for power,m in enumerate(polynomial_even)),Matrix.zeros(even_lift.cols))
        raw=even[len(quadratic):,len(quadratic):]
        schur=raw
        if quadratic:
            a=even[:len(quadratic),:len(quadratic)]
            v=even[:len(quadratic),len(quadratic):]
            schur=raw-v.T*a.inv()*v
        evaluations.append({'c':str(charge),'raw_inertia':exact_inertia(raw),
                            'even_joint_inertia':exact_inertia(even),
                            'after_quadratic_inertia':exact_inertia(schur),
                            'raw':[[str(x) for x in raw.row(i)] for i in range(raw.rows)],
                            'after_quadratic':[[str(x) for x in schur.row(i)] for i in range(schur.rows)]})
    record={'weight':weight,'qp_dimensions':{str(p):lengths.count(p) for p in [2,3,4]},
            'cluster_dimension':k,'evaluations':evaluations,
            'even_coefficient':[[[str(x) for x in m.row(i)] for i in range(m.rows)] for m in polynomial_even],
            'cluster_coordinates':[[str(x) for x in cluster.row(i)] for i in range(cluster.rows)],
            'qp_basis':[[[list(state),str(coef)] for state,coef in zip(basis,v) if coef] for v in vectors],
            'lift':[[str(x) for x in lift.row(i)] for i in range(n)]}
    Vacuum.insert.cache_clear();Vacuum.act.cache_clear();Vacuum.inner.cache_clear()
    return record


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--weight',type=int,nargs='+',default=[20,22,24])
    parser.add_argument('--output',type=Path,default=HERE/'anchor.jsonl')
    args=parser.parse_args()
    with args.output.open('w') as handle:
        for weight in args.weight:
            record=inspect(weight)
            handle.write(json.dumps(record)+'\n');handle.flush()
            print(json.dumps({k:v for k,v in record.items() if k not in ['even_coefficient','cluster_coordinates','qp_basis','lift']}),flush=True)


if __name__=='__main__':main()
