"""Streaming exact quartic scalar prefix with bounded lower-degree caches.

The degree-four coefficient is evaluated by a labelled set-partition formula,
so no quartic tuples or split tables remain in a cache. Optional worker
processes compute independent weights; the parent performs the exact global
quasiprimary transform and writes each completed weight immediately.
"""

import argparse
import json
import resource
import time
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from math import comb
from pathlib import Path

from flint import fmpq

HERE=Path(__file__).resolve().parent


@cache
def pair(a,b):
    return fmpq(a*(a+1)+b*(b+1),(a+b)*(a+b+1))


@cache
def triple(a,b,c):
    h=a+b+c
    return (a*(a+1)*pair(b,c)+b*(b+1)*pair(a,c)+c*(c+1)*pair(a,b))/(h*(h+1))


def full_norm(h):
    started=time.monotonic()
    total=fmpq(0);count=0
    for a in range(h-6,1,-1):
        for b in range(min(a,h-a-4),1,-1):
            rest=h-a-b
            for c in range(min(b,rest-2),1,-1):
                d=rest-c
                if d>c or d<2:continue
                ab,ac,ad,bc,bd,cd=pair(a,b),pair(a,c),pair(a,d),pair(b,c),pair(b,d),pair(c,d)
                abc,abd,acd,bcd=triple(a,b,c),triple(a,b,d),triple(a,c,d),triple(b,c,d)
                fourth=(a*(a+1)*bcd+b*(b+1)*acd+c*(c+1)*abd+d*(d+1)*abc)/(h*(h+1))
                coefficient=60-12*(ab+ac+ad+bc+bd+cd)+3*(abc+abd+acd+bcd)+3*(ab*cd+ac*bd+ad*bc)-fourth
                if a==d:factorial=24
                elif a==c or b==d:factorial=6
                elif a==b and c==d:factorial=4
                elif a==b or b==c or c==d:factorial=2
                else:factorial=1
                moment=fmpq((a-1)*(b-1)*(c-1)*(d-1),
                             a*(a+1)*b*(b+1)*c*(c+1)*d*(d+1)*factorial)
                total+=moment*coefficient*coefficient
                count+=1
    total*=fmpq(324,(h-1)**2)
    return h,str(total),count,time.monotonic()-started,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss


def projected_norm(h,norms):
    value=fmpq(0);coefficient=fmpq(1)
    for j in range(h-7):
        if j:coefficient*= -fmpq((h-j-1)**2,j*(2*h-j-1))
        value+=coefficient*norms[h-j]
    return comb(2*h-2,h-2)*value


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-weight',type=int,default=120)
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--output',type=Path,default=HERE/'prefix.jsonl')
    parser.add_argument('--resume',action='store_true')
    args=parser.parse_args()
    norms={};start=8
    if args.resume:
        records=[json.loads(line) for line in args.output.read_text().splitlines()]
        assert [r['weight'] for r in records]==list(range(8,8+len(records)))
        norms={r['weight']:fmpq(r['full_functional_norm']) for r in records}
        start=8+len(records)
    beginning=time.monotonic()
    with args.output.open('a' if args.resume else 'w') as output:
        with ProcessPoolExecutor(max_workers=args.workers) as executor:
            for h,value,count,seconds,rss in executor.map(full_norm,range(start,args.max_weight+1),chunksize=1):
                norms[h]=fmpq(value)
                norm=projected_norm(h,norms)
                record={'weight':h,'degree':4,'full_functional_norm':value,
                        'raw_qp_two_fermion_norm':str(norm),'approx':float(norm),
                        'partition_count':count,'worker_seconds':seconds,'worker_max_rss_raw':rss}
                output.write(json.dumps(record)+'\n');output.flush()
                if h%10==0 or h==args.max_weight:
                    print(json.dumps({'weight':h,'norm':float(norm),'elapsed_seconds':time.monotonic()-beginning,
                                      'worker_seconds':seconds,'worker_max_rss_raw':rss}),flush=True)


if __name__=='__main__':main()
