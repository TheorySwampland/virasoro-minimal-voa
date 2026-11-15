"""Four exact q=7 comparisons against the two-color pure exterior reference.

Stops at the first negative direction. No fermion derivation terms are used.
"""

from collections import defaultdict
from functools import cache
import json
from math import prod
from pathlib import Path
import sys

import sympy as s
from flint import fmpq

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
WORK=HERE.parent.parent
sys.path.insert(0,str(WORK/'computation'))
from gram import Vacuum,partitions,inertia

COLORS=2
CHARGE=s.Rational(-68,7)
ALPHA=s.Rational(17,7)


def admissible(state):
    return all(a-b>=2 for a,b in zip(state,state[COLORS:]))


def exterior(word):
    if len(word)!=len(set(word)):
        return None,0
    inversion=sum(word[i]>word[j] for i in range(len(word)) for j in range(i+1,len(word)))
    return tuple(sorted(word)),(-1)**inversion


@cache
def pure_image(modes):
    if not modes:return (((),1),)
    result=defaultdict(int)
    n=modes[0]
    for word,coefficient in pure_image(modes[1:]):
        for color in range(COLORS):
            for i in range(1,n):
                target,sign=exterior(word+((2*color,i),(2*color+1,n-i)))
                if sign:result[target]-=coefficient*sign
    return tuple((word,coefficient) for word,coefficient in result.items() if coefficient)


def reference_gram(basis):
    vectors=[dict(pure_image(state)) for state in basis]
    return s.Matrix([[sum(coefficient*right.get(word,0)*prod(mode for flavor,mode in word)
                          for word,coefficient in left.items())
                     for right in vectors] for left in vectors])


def layer_gram(h,p):
    vacuum=Vacuum(str(CHARGE))
    lower=sorted((word for word in partitions(h) if admissible(word) and len(word)<p),
                 key=lambda word:(len(word),word))
    upper=sorted(word for word in partitions(h) if admissible(word) and len(word)==p)
    basis=lower+upper
    gram=s.Matrix([[s.Rational(str(vacuum.inner(left,right))) for right in basis] for left in basis])
    k=len(lower)
    raw=gram[k:,k:]
    if k:
        assert gram[:k,:k].det()!=0
        raw-=gram[k:,:k]*gram[:k,:k].inv()*gram[:k,k:]
    return lower,upper,(-1)**p*raw


def difference_certificate(matrix):
    counts=list(inertia([[fmpq(str(value)) for value in row] for row in matrix.tolist()]))
    a=matrix.copy();change=s.eye(a.rows);pivots=[]
    for k in range(a.rows):
        index=next((i for i in range(k,a.rows) if a[i,i]!=0),None)
        if index is None:
            pair=next(((i,j) for i in range(k,a.rows) for j in range(i+1,a.rows) if a[i,j]),None)
            if pair is None:
                return {'inertia':counts,'pivots':list(map(str,pivots)),'status':'positive_semidefinite'}
            i,j=pair
            witness=change[:,i]-s.sign(a[i,j])*change[:,j]
            norm=(witness.T*matrix*witness)[0]
            assert norm<0
            return {'inertia':counts,'pivots':list(map(str,pivots)),'status':'negative_direction',
                    'negative_witness':[str(x) for x in witness],'witness_norm':str(norm)}
        if index!=k:
            a.row_swap(index,k);a.col_swap(index,k);change.col_swap(index,k)
        pivot=a[k,k]
        if pivot<0:
            witness=change[:,k];norm=(witness.T*matrix*witness)[0]
            assert norm==pivot<0
            return {'inertia':counts,'pivots':list(map(str,pivots)),'status':'negative_direction',
                    'negative_witness':[str(x) for x in witness],'witness_norm':str(norm)}
        pivots.append(pivot)
        for j in range(k+1,a.rows):
            change[:,j]-=(a[k,j]/pivot)*change[:,k]
        for i in range(k+1,a.rows):
            for j in range(i,a.rows):
                a[i,j]=a[j,i]=a[i,j]-a[i,k]*a[k,j]/pivot
        for i in range(k+1,a.rows):a[i,k]=a[k,i]=0
    return {'inertia':counts,'pivots':list(map(str,pivots)),'status':'positive_definite'}


def strings(matrix):
    return [[str(value) for value in row] for row in matrix.tolist()]


def main():
    records=[]
    for p,h in [(3,8),(3,10),(4,12),(4,14)]:
        lower,basis,H=layer_gram(h,p)
        Q=reference_gram(basis)
        difference=H-ALPHA**p*Q
        certificate=difference_certificate(difference)
        record={'q':7,'colors':COLORS,'c':str(CHARGE),'alpha':str(ALPHA),'p':p,'weight':h,
                'lower_basis':lower,'basis':basis,'H':strings(H),'Q':strings(Q),
                'difference':strings(difference),'certificate':certificate}
        records.append(record)
        (HERE/'comparison.json').write_text(json.dumps(records,indent=2)+'\n')
        print(json.dumps({'p':p,'weight':h,'dimension':len(basis),'certificate':certificate}),flush=True)
        if certificate['status']=='negative_direction':break


if __name__=='__main__':main()
