"""Canonical null-reduced absolute Gaussian metric, q=5, p=3, h=12 and 14.

Run: uv run --with python-flint --with sympy python <this-file>
Uses actual colored negative Virasoro actions, including derivations.
"""

from collections import defaultdict
from functools import cache
import json
from math import prod
from pathlib import Path
import sys

import sympy as s

HERE=Path(__file__).resolve().parent
WORK=HERE.parents[1]
sys.path.insert(0,str(WORK/"computation"))
from gram import Vacuum,partitions
sys.path.insert(0,str(WORK/"cluster-resummation"/"exterior"))
from comparison import reference_gram


def rational(x):
    return s.Rational(str(x))


def exterior(word):
    if len(word)!=len(set(word)):
        return None,0
    inversion=sum(word[i]>word[j] for i in range(len(word)) for j in range(i+1,len(word)))
    return tuple(sorted(word)),(-1)**inversion


class ColoredFermion:
    def __init__(self,colors):
        self.colors=colors

    @cache
    def action(self,n,word):
        out=defaultdict(int)
        for position,(color,flavor,mode) in enumerate(word):
            changed=list(word)
            changed[position]=(color,flavor,mode+n)
            target,sign=exterior(changed)
            if sign:
                out[target]+=mode*sign
        for color in range(self.colors):
            for i in range(1,n):
                target,sign=exterior(word+((color,0,i),(color,1,n-i)))
                if sign:
                    out[target]-=sign
        return tuple((word,value) for word,value in out.items() if value)

    @cache
    def image(self,modes):
        if not modes:
            return (((),1),)
        out=defaultdict(int)
        for word,value in self.image(modes[1:]):
            for target,factor in self.action(modes[0],word):
                out[target]+=value*factor
        return tuple((word,value) for word,value in out.items() if value)

    def grams(self,basis,p):
        vectors=[dict(self.image(modes)) for modes in basis]
        result=[]
        for pairs in range(1,p+1):
            result.append(s.Matrix([[sum(value*right.get(word,0)*prod(mode for color,flavor,mode in word)
                                         for word,value in left.items() if len(word)==2*pairs)
                                     for right in vectors] for left in vectors]))
        return result


def strings(matrix):
    return [[str(value) for value in row] for row in matrix.tolist()]


def scalar(matrix,vector):
    return s.factor((vector.T*matrix*vector)[0])


def compute_weight(h):
    p=3
    alpha=s.Rational(11,5)
    full_basis=sorted(partitions(h),key=lambda x:(len(x),x))
    basis=[x for x in full_basis if len(x)<=p]
    vacuum=Vacuum("-22/5")
    full=s.Matrix([[rational(vacuum.inner(a,b)) for b in full_basis] for a in full_basis])
    indices=[full_basis.index(x) for x in basis]
    full_columns=full[:,indices]
    S=full.extract(indices,indices)
    N=s.Matrix.hstack(*full_columns.nullspace())
    assert full_columns*N==s.zeros(len(full_basis),N.cols)
    assert S*N==s.zeros(len(basis),N.cols)

    sector_at_color={}
    for colors in (1,2,3):
        fermion=ColoredFermion(colors)
        sectors=fermion.grams(basis,p)
        signed=sum(((-1)**(k+1)*matrix for k,matrix in enumerate(sectors)),s.zeros(len(basis)))
        vm=Vacuum(-2*colors)
        expected=s.Matrix([[rational(vm.inner(a,b)) for b in basis] for a in basis])
        assert signed==expected
        sector_at_color[colors]=sectors

    # Lagrange weights at alpha=11/5 for nodes 0,1,2,3; node0 is zero.
    interpolation={1:s.Rational(-22,125),2:s.Rational(132,125),3:s.Rational(11,125)}
    sectors_alpha=[sum((interpolation[m]*sector_at_color[m][k] for m in (1,2,3)),s.zeros(len(basis)))
                   for k in range(p)]
    A=sum(sectors_alpha,s.zeros(len(basis)))
    assert sum(((-1)**(k+1)*sectors_alpha[k] for k in range(p)),s.zeros(len(basis)))==S
    _,diag=A.LDLdecomposition(hermitian=False)
    assert all(diag[i,i]>0 for i in range(diag.rows))

    admissible=lambda x:all(a-b>=2 for a,b in zip(x,x[1:]))
    lower=[i for i,x in enumerate(basis) if len(x)<p and admissible(x)]
    upper=[i for i,x in enumerate(basis) if len(x)==p and admissible(x)]
    v=s.zeros(len(basis),len(upper))
    for j,i in enumerate(upper):
        v[i,j]=1
    lower_coeff=S.extract(lower,lower).inv()*S.extract(lower,upper)
    for j,i in enumerate(lower):
        for k in range(len(upper)):
            v[i,k]=-lower_coeff[j,k]
    assert S.extract(lower,list(range(len(basis))))*v==s.zeros(len(lower),len(upper))

    null_gram=N.T*A*N
    null_shift=-null_gram.inv()*N.T*A*v
    w=v+N*null_shift
    assert N.T*A*w==s.zeros(N.cols,len(upper))
    A_red=A-A*N*null_gram.inv()*N.T*A
    assert A_red*N==s.zeros(len(basis),N.cols)
    H=-v.T*S*v
    A_before=v.T*A*v
    A_after=v.T*A_red*v
    assert A_after==w.T*A*w
    negative_before=(A_before-H)/2
    negative_after=(A_after-H)/2
    assert negative_after==w.T*sectors_alpha[1]*w
    assert H==-w.T*S*w
    Q=reference_gram([basis[i] for i in upper])
    sector_norms=[w.T*matrix*w for matrix in sectors_alpha]
    # Null shifts preserve the class of the top symbol in the exterior quotient.
    all_top=[i for i,state in enumerate(basis) if len(state)==p]
    Q_all_top=reference_gram([basis[i] for i in all_top])
    assert w.extract(all_top,list(range(len(upper)))).T*Q_all_top*w.extract(all_top,list(range(len(upper))))==Q
    negative_over_Q=Q.inv()*negative_after
    eigenvalues=negative_over_Q.eigenvals()
    output={"q":5,"p":p,"weight":h,"alpha":str(alpha),
            "universal_dimension":len(full_basis),"filtered_dimension":len(basis),
            "full_radical_intersection_dimension":N.cols,
            "filtered_quotient_dimension":len(basis)-N.cols,"layer_dimension":len(upper),
            "basis":basis,"fno_lower":[basis[i] for i in lower],"fno_top":[basis[i] for i in upper],
            "S":strings(S),"A":strings(A),"A_red":strings(A_red),
            "N":strings(N),"N_gram_A":strings(null_gram),
            "A_positive_pivots":[str(diag[i,i]) for i in range(diag.rows)],
            "S_orthogonal_representative":strings(v),
            "canonical_null_shift":strings(null_shift),
            "canonical_representative":strings(w),
            "H_matrix":strings(H),"Q_reference_matrix":strings(Q),
            "A_before_matrix":strings(A_before),"A_after_matrix":strings(A_after),
            "negative_before_matrix":strings(negative_before),"negative_after_matrix":strings(negative_after),
            "absolute_sector_matrices_after_null_reduction":[strings(x) for x in sector_norms],
            "negative_over_Q_operator":strings(negative_over_Q),
            "negative_over_Q_eigenvalues":{str(x):mult for x,mult in eigenvalues.items()},
            "normalization_checks":{"integer_color_signed_gram":True,"interpolated_signed_gram":True,
                                    "full_radical_columns":True,"A_positive_definite":True,
                                    "canonical_A_orthogonality":True,"sector_two_identity":True,
                                    "reference_invariant_under_null_shift":True}}
    if len(upper)==1:
        output.update({"H":str(H[0,0]),"Q_reference":str(Q[0,0]),
                       "scaled_Q_reference":str(alpha**p*Q[0,0]),
                       "A_before_null_reduction":str(A_before[0,0]),
                       "A_after_null_reduction":str(A_after[0,0]),
                       "negative_before_null_reduction":str(negative_before[0,0]),
                       "negative_after_null_reduction":str(negative_after[0,0]),
                       "absolute_sector_norms_after_null_reduction":[str(x[0,0]) for x in sector_norms],
                       "negative_over_H":str(s.factor(negative_after[0,0]/H[0,0])),
                       "negative_over_scaled_Q":str(s.factor(negative_after[0,0]/(alpha**p*Q[0,0]))),
                       "negative_over_Q":str(s.factor(negative_after[0,0]/Q[0,0])),
                       "reduction_fraction":str(s.factor(negative_after[0,0]/negative_before[0,0]))})
    filename={12:"weight-twelve.json",14:"weight-fourteen.json"}[h]
    (HERE/filename).write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps({"weight":h,"filtered_dimension":len(basis),"null_dimension":N.cols,
                      "H":strings(H),"Q":strings(Q),"negative_after":strings(negative_after),
                      "negative_over_Q_eigenvalues":output["negative_over_Q_eigenvalues"],
                      "negative_over_Q_approximate":[float(x) for x in eigenvalues]},indent=2),flush=True)


def main():
    compute_weight(12)
    compute_weight(14)


if __name__=="__main__":
    main()
