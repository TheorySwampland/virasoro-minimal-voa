"""Actual-metric Z_nm spanning on selected Lee--Yang quotient layers.

This is a rank/cohomology calculation, not a positivity cutoff.
"""

import argparse
import hashlib
import json
import sys
import time
from collections import defaultdict
from functools import cache
from math import prod
from pathlib import Path

from flint import fmpq,fmpq_mat
from sympy import Matrix,Rational

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
WORK=HERE.parent
sys.path.insert(0,str(WORK/'computation'))
from gram import Vacuum
sys.path.insert(0,str(WORK/'cluster-resummation'/'exterior'))
from comparison import pure_image

VACUUM=Vacuum(-fmpq(22,5))
METRIC_RECORD={}


@cache
def weak_partitions(total,length,maximum):
    if length==0:return ((),) if total==0 else ()
    if total<0:return ()
    return tuple((n,)+tail for n in range(min(total,maximum),-1,-1)
                 for tail in weak_partitions(total-n,length-1,n))


@cache
def basis(p,h):
    excess=h-p*(p+1)
    if excess<0:return ()
    return tuple(sorted(tuple(mu[i]+2*(p-i) for i in range(p))
                        for mu in weak_partitions(excess,p,excess)))


def matrix(row_count,column_count,columns=None):
    result=fmpq_mat(row_count,column_count)
    if columns:
        for j,column in enumerate(columns):
            for i,value in enumerate(column):result[i,j]=value
    return result


def encode(a):
    return [[str(a[i,j]) for j in range(a.ncols())] for i in range(a.nrows())]


@cache
def image(word):return dict(pure_image(word))


@cache
def exterior_norm(word):return prod(index for flavor,index in word)


def exterior_inner(left,right):
    return sum((coefficient*right.get(word,0)*exterior_norm(word) for word,coefficient in left.items()),0)


@cache
def reference_inverse(p,h):
    states=basis(p,h)
    q=fmpq_mat([[exterior_inner(image(a),image(b)) for b in states] for a in states])
    return q.inv()


@cache
def coordinates(word):
    word=tuple(sorted(word,reverse=True));p=len(word);h=sum(word);states=basis(p,h)
    if word in states:
        return tuple(fmpq(i==states.index(word)) for i in range(len(states)))
    if not states:return ()
    pure=image(word)
    if not pure:return tuple(fmpq(0) for _ in states)
    pairing=fmpq_mat([[exterior_inner(image(state),pure)] for state in states])
    vector=reference_inverse(p,h)*pairing
    return tuple(vector[i,0] for i in range(len(states)))


@cache
def actual_metric(p,h):
    states=basis(p,h)
    if not states:return fmpq_mat(0,0)
    if (p,h) in METRIC_RECORD:
        return fmpq_mat([[fmpq(x) for x in row] for row in METRIC_RECORD[p,h]['H']])
    if p==1:
        value=fmpq(11,30)*(h**3-h)
        result=fmpq_mat([[value]])
        METRIC_RECORD[p,h]={'source':'exact one-particle formula','basis':[list(s) for s in states],'H':encode(result)}
        return result
    # Reuse already saved actual Schur matrices whenever their basis agrees.
    stored=WORK/'cluster-resummation'/'exterior'/'comparison.json'
    for record in json.loads(stored.read_text()):
        if record['p']==p and record['weight']==h and tuple(tuple(s) for s in record['basis'])==states:
            result=fmpq_mat([[fmpq(x) for x in row] for row in record['H']])
            METRIC_RECORD[p,h]={'source':str(stored.relative_to(WORK)),'basis':[list(s) for s in states],'H':encode(result)}
            return result
    lower=sum((list(basis(r,h)) for r in range(1,p)),[])
    all_states=lower+list(states);k=len(lower);n=len(all_states)
    gram=[[fmpq(0) for _ in range(n)] for _ in range(n)]
    for i,a in enumerate(all_states):
        for j in range(i+1):gram[i][j]=gram[j][i]=VACUUM.inner(a,all_states[j])
    d=fmpq_mat([row[k:] for row in gram[k:]])
    if k:
        a=fmpq_mat([row[:k] for row in gram[:k]])
        b=fmpq_mat([row[k:] for row in gram[:k]])
        d-=b.transpose()*a.inv()*b
    result=(-1)**p*d
    METRIC_RECORD[p,h]={'source':'actual Virasoro FNO Schur complement; no sign test rerun',
                        'basis':[list(s) for s in states],'H':encode(result)}
    return result


@cache
def positive_mode(p,h,n):
    source=basis(p,h);target=basis(p,h-n);columns=[]
    for word in source:
        column=[fmpq(0) for _ in target]
        for index,part in enumerate(word):
            if part<n+2:continue
            changed=tuple(sorted(word[:index]+(part-n,)+word[index+1:],reverse=True))
            for i,value in enumerate(coordinates(changed)):column[i]+=(part+n)*value
        columns.append(column)
    return matrix(len(target),len(source),columns)


@cache
def negative_same_length(p,h,n):
    source=basis(p,h);target=basis(p,h+n)
    if not source:return matrix(len(target),0)
    return actual_metric(p,h+n).inv()*positive_mode(p,h+n,n).transpose()*actual_metric(p,h)


@cache
def creation(p,h,n):
    source=basis(p,h);target=basis(p+1,h+n)
    if n==1:return matrix(len(target),len(source))
    return matrix(len(target),len(source),[coordinates(tuple(sorted((n,)+word,reverse=True))) for word in source])


def translation(p,h):
    source=basis(p,h);target=basis(p,h+1);columns=[]
    for word in source:
        column=[fmpq(0) for _ in target]
        for index,part in enumerate(word):
            changed=tuple(sorted(word[:index]+(part+1,)+word[index+1:],reverse=True))
            for i,value in enumerate(coordinates(changed)):column[i]+=(part-1)*value
        columns.append(column)
    return matrix(len(target),len(source),columns)


def inspect(p,h):
    started=time.monotonic();target=basis(p,h);d=translation(p,h-1)
    columns=[[d[i,j] for i in range(d.nrows())] for j in range(d.ncols())]
    descendants=len(columns);blocks=[];r=p-1
    for n in range(2,h):
        for m in range(n+1,h-n-r*(r+1)+1):
            weight=h-n-m;source=basis(r,weight)
            if not source:continue
            z= -creation(r,weight+n,m)*negative_same_length(r,weight,n)
            z+=creation(r,weight+m,n)*negative_same_length(r,weight,m)
            z+=(n-m)*creation(r,weight,n+m)
            blocks.append({'n':n,'m':m,'source_weight':weight,'source_dimension':len(source),'Z':encode(z)})
            columns.extend([[z[i,j] for i in range(z.nrows())] for j in range(z.ncols())])
    spanning=matrix(len(target),len(columns),columns)
    rank=spanning.rank();translation_rank=d.rank()
    cokernel=[]
    if rank<len(target):
        sym=Matrix(encode(spanning)).applyfunc(Rational)
        cokernel=[[str(x) for x in vector] for vector in sym.T.nullspace()]
    result={'q':5,'c':'-22/5','p':p,'weight':h,'basis':[list(s) for s in target],
            'target_dimension':len(target),'translation_dimension':d.ncols(),'translation_rank':translation_rank,
            'new_quasiprimary_dimension':len(target)-translation_rank,
            'Z_pair_count':len(blocks),'Z_source_column_count':len(columns)-descendants,
            'total_span_rank':rank,'new_Z_rank_mod_translation':rank-translation_rank,
            'cokernel_dimension':len(target)-rank,'cokernel_dual_basis':cokernel,
            'translation':encode(d),'Z_blocks':blocks,'elapsed_seconds':time.monotonic()-started}
    print(json.dumps({k:v for k,v in result.items() if k not in ['basis','translation','Z_blocks','cokernel_dual_basis']}),flush=True)
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--block',type=str,nargs='+',default=['3:18'])
    parser.add_argument('--append',action='store_true')
    args=parser.parse_args();path=HERE/'rank.jsonl'
    records=[json.loads(line) for line in path.read_text().splitlines()] if args.append else []
    if args.append and (HERE/'metric.json').exists():
        old=json.loads((HERE/'metric.json').read_text())
        for record in old:METRIC_RECORD[record['p'],record['weight']]={k:v for k,v in record.items() if k not in ['p','weight']}
    with path.open('a' if args.append else 'w') as output:
        for item in args.block:
            p,h=map(int,item.split(':'))
            assert (p,h) not in {(r['p'],r['weight']) for r in records}
            record=inspect(p,h);records.append(record)
            output.write(json.dumps(record)+'\n');output.flush()
    metrics=[{'p':p,'weight':h,**value} for (p,h),value in sorted(METRIC_RECORD.items())]
    (HERE/'metric.json').write_text(json.dumps(metrics,indent=2)+'\n')
    summary={'status':'computed','blocks':[{k:r[k] for k in ['p','weight','target_dimension','translation_rank','new_quasiprimary_dimension','new_Z_rank_mod_translation','cokernel_dimension']} for r in records],
             'rank_data_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
             'scope':'Actual lower-metric Z images modulo translation on the displayed blocks only.',
             'review_status':'exact structural calculation; not independently reviewed'}
    (HERE/'certificate.json').write_text(json.dumps(summary,indent=2)+'\n')


if __name__=='__main__':main()
