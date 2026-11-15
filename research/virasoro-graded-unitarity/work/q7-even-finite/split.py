"""Exact q=7 even quartic cluster and double-pair Schur observables.

Only the new weights 24 and 26 are used by default. Old checks are not rerun.
"""

import argparse
import hashlib
import json
import sys
from collections import Counter
from itertools import permutations
from math import factorial
from pathlib import Path

from flint import fmpq,fmpq_poly,fmpq_mat
from sympy import Matrix,Rational

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
WORK=HERE.parent
sys.path.insert(0,str(WORK/'quartic'))
from anchor import qp_basis,polynomial_gram,leading_orthogonalize
from gram import Vacuum,inertia


def matrix(data):
    return Matrix(data).applyfunc(lambda x:Rational(str(x)))


def encode(a):
    return [[str(x) for x in a.row(i)] for i in range(a.rows)]


def exact_inertia(a):
    return list(inertia([[fmpq(str(x)) for x in a.row(i)] for i in range(a.rows)]))


def top_evaluation(basis,vector,point):
    value=fmpq(0)
    for word,coefficient in zip(basis,vector):
        if len(word)!=4 or not coefficient:continue
        indices=tuple(n-2 for n in word)
        norm=fmpq(1)
        for mode,multiplicity in Counter(word).items():
            norm*=factorial(multiplicity)*fmpq(mode**3-mode,12)**multiplicity
        evaluation=0
        for exponents in set(permutations(indices)):
            term=1
            for x,power in zip(point,exponents):term*=x**power
            evaluation+=term
        value+=coefficient*norm*evaluation
    return Rational(str(value))


def positive_pivots(a):
    data=[[fmpq(str(x)) for x in a.row(i)] for i in range(a.rows)]
    pivots=[]
    for k in range(len(data)):
        pivot=data[k][k]
        assert pivot>0,('nonpositive pivot',k,str(pivot))
        pivots.append(str(pivot))
        for i in range(k+1,len(data)):
            factor=data[i][k]/pivot
            for j in range(i,len(data)):
                data[i][j]-=factor*data[k][j]
                data[j][i]=data[i][j]
    return pivots


def certified_minimum_interval(form,metric):
    def good(number):
        pos,neg,zero=exact_inertia(form-number*metric)
        return neg==0
    lower=0;upper=1
    while good(upper):lower,upper=upper,2*upper
    while upper-lower>1:
        middle=(lower+upper)//2
        if good(middle):lower=middle
        else:upper=middle
    return [lower,upper]


def pbw_vector(basis,vectors,coefficients):
    result={}
    for value,source in zip(coefficients,vectors):
        if not value:continue
        for word,coefficient in zip(basis,source):
            if coefficient:result[word]=result.get(word,0)+value*Rational(str(coefficient))
    return [[list(word),str(coefficient)] for word,coefficient in sorted(result.items()) if coefficient]


def inspect(weight):
    basis,vectors,lengths=qp_basis(weight)
    vacuum=Vacuum(0);vacuum.c=fmpq_poly([0,1])
    original=polynomial_gram(vacuum,basis,vectors)
    polynomials,lift=leading_orthogonalize(original,lengths)
    charge=-fmpq(68,7)
    gram=matrix([[entry(charge) for entry in row] for row in polynomials])
    n2=lengths.count(2);n3=lengths.count(3);n4=lengths.count(4);lower=n2+n3
    a2=gram[:n2,:n2];cross23=gram[:n2,n2:lower];cross24=gram[:n2,lower:]
    a3=gram[n2:lower,n2:lower]-cross23.T*a2.inv()*cross23
    mixed34=gram[n2:lower,lower:]-cross23.T*a2.inv()*cross24
    after2=gram[lower:,lower:]-cross24.T*a2.inv()*cross24
    cubic_correction=-mixed34.T*a3.inv()*mixed34
    target=after2+cubic_correction
    oscillator=matrix([[polynomials[i][j][4] for j in range(lower,len(lengths))]
                       for i in range(lower,len(lengths))])
    quartic_vectors=vectors[lower:]
    triple=Matrix([top_evaluation(basis,v,(0,0,0,1)) for v in quartic_vectors])
    double=Matrix([top_evaluation(basis,v,(0,0,1,1)) for v in quartic_vectors])
    cluster=Matrix.hstack(*(triple.T).nullspace())
    radical=oscillator.inv()*triple
    assert target*radical==Matrix.zeros(n4,1)
    metric=cluster.T*oscillator*cluster
    form=cluster.T*target*cluster
    assert form.rows==n4-1
    pivots=positive_pivots(form)
    functional=cluster.T*double
    line=metric.inv()*functional
    line_norm=(line.T*metric*line)[0]
    assert line_norm>0
    kernel=Matrix.hstack(*(functional.T).nullspace())
    kernel_metric=kernel.T*metric*kernel
    kernel_form=kernel.T*form*kernel
    assert kernel.T*metric*line==Matrix.zeros(kernel.cols,1)
    cross=kernel.T*form*line
    diagonal=(line.T*form*line)[0]/line_norm
    off_oscillator=(cross.T*kernel_metric.inv()*cross)[0]/line_norm
    off_actual=(cross.T*kernel_form.inv()*cross)[0]/line_norm
    scalar_schur=diagonal-off_actual
    cubic_on_line=(line.T*cluster.T*cubic_correction*cluster*line)[0]/line_norm
    full_line=cluster*line
    raw_coordinates=lift[:,lower:]*full_line
    projected_coordinates=raw_coordinates-lift[:,:lower]*(gram[:lower,:lower].inv()*gram[:lower,lower:]*full_line)
    record={'q':7,'c':'-68/7','weight':weight,
            'qp_dimension_by_length':{'2':n2,'3':n3,'4':n4},
            'cluster_dimension':cluster.cols,'double_pair_kernel_dimension':kernel.cols,
            'lower_inertia':exact_inertia(gram[:lower,:lower]),
            'quartic_universal_schur_inertia':exact_inertia(target),
            'cluster_positive_pivots':pivots,
            'double_pair_line_oscillator_norm':str(line_norm),
            'double_pair_line_target_rayleigh':str(diagonal),
            'offdiagonal_oscillator_dual_norm_squared':str(off_oscillator),
            'offdiagonal_target_dual_norm_squared':str(off_actual),
            'double_pair_scalar_schur':str(scalar_schur),
            'positive_cubic_correction_on_line':str(cubic_on_line),
            'kernel_minimum_interval_relative_oscillator':certified_minimum_interval(kernel_form,kernel_metric),
            'cluster_oscillator':encode(metric),'cluster_target':encode(form),
            'kernel_oscillator':encode(kernel_metric),'kernel_target':encode(kernel_form),
            'line_coordinate':[str(x) for x in line],'kernel_coordinate':encode(kernel),
            'line_kernel_target_cross':[str(x) for x in cross],
            'cluster_coordinate':encode(cluster),
            'quartic_oscillator':encode(oscillator),'quartic_target':encode(target),
            'triple_evaluation':[str(x) for x in triple],'double_pair_evaluation':[str(x) for x in double],
            'canonical_raw_double_pair_pbw':pbw_vector(basis,vectors,raw_coordinates),
            'fully_orthogonal_double_pair_pbw':pbw_vector(basis,vectors,projected_coordinates),
            'canonical_lift':encode(lift),
            'qp_basis':[[[list(word),str(value)] for word,value in zip(basis,vector) if value] for vector in vectors]}
    assert record['lower_inertia']==[n2,n3,0]
    assert record['quartic_universal_schur_inertia']==[n4-1,0,1]
    assert scalar_schur>0
    Vacuum.insert.cache_clear();Vacuum.act.cache_clear();Vacuum.inner.cache_clear()
    return record


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--weight',type=int,nargs='+',default=[24,26])
    parser.add_argument('--append',action='store_true')
    args=parser.parse_args()
    path=HERE/'split.jsonl'
    records=[json.loads(line) for line in path.read_text().splitlines()] if args.append else []
    assert not set(args.weight)&{r['weight'] for r in records}
    with path.open('a' if args.append else 'w') as output:
        for h in args.weight:
            record=inspect(h);records.append(record)
            output.write(json.dumps(record)+'\n');output.flush()
            summary={key:record[key] for key in ['weight','qp_dimension_by_length','cluster_dimension',
                     'quartic_universal_schur_inertia','kernel_minimum_interval_relative_oscillator']}
            for key in ['double_pair_line_target_rayleigh','offdiagonal_oscillator_dual_norm_squared',
                        'offdiagonal_target_dual_norm_squared','double_pair_scalar_schur','positive_cubic_correction_on_line']:
                summary[key]=float(Rational(record[key]))
            print(json.dumps(summary),flush=True)
    certificate={'status':'passed','q':7,'central_charge':'-68/7','new_even_quasiprimary_weights':[r['weight'] for r in records],
                 'arithmetic':'exact rational and rational-polynomial',
                 'cluster_dimensions':[r['cluster_dimension'] for r in records],
                 'conclusion':'The quartic Schur form has exactly the triple-channel radical and is positive definite on its oscillator-orthogonal cluster complement.',
                 'double_pair_scalar_schur_positive':True,
                 'data_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                 'scope':'Only the requested new structural sample weights; no all-weight rational fit or analytic sign claim is inferred.',
                 'review_status':'exact exploration result; not independently reviewed'}
    (HERE/'certificate.json').write_text(json.dumps(certificate,indent=2)+'\n')
    print(json.dumps(certificate,indent=2),flush=True)


if __name__=='__main__':main()
