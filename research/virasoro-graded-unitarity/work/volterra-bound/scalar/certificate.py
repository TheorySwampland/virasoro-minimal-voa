"""Certify the finite scalar prefix needed by an independently derived analytic tail."""

import argparse
import hashlib
import json
from pathlib import Path
from flint import fmpq

HERE=Path(__file__).resolve().parent


def load(name):
    path=HERE/name
    rows=[json.loads(line) for line in path.read_text().splitlines()]
    assert len({r['weight'] for r in rows})==len(rows)
    return path,{r['weight']:r for r in rows}


def check(rows,first,tail,bound):
    maximum=fmpq(0);location=None
    for h in range(first,tail,2):
        assert h in rows,('missing weight',h)
        value=fmpq(rows[h]['raw_qp_two_fermion_norm'])
        assert 0<=value<=bound,('bound failed',h,str(value),str(bound))
        if value>maximum:maximum,location=value,h
    return {'first_even_weight':first,'last_even_weight':tail-2,
            'checked_weight_count':len(range(first,tail,2)),
            'bound':str(bound),'maximum':str(maximum),'maximum_weight':location}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--cubic-tail-start',type=int,default=58)
    parser.add_argument('--quartic-tail-start',type=int,default=212)
    args=parser.parse_args()
    assert args.cubic_tail_start%2==args.quartic_tail_start%2==0
    p3,three=load('cubic.jsonl');p4,four=load('prefix.jsonl');reference,old=load('sequence.jsonl')
    assert sorted(four)==list(range(8,max(four)+1))
    # The labelled coefficient formula is a new implementation. Its overlap
    # with the direct power-series implementation calibrates normalization.
    for h in sorted(set(four)&set(old)):
        assert four[h]['full_functional_norm']==old[h]['full_functional_norm']
        assert four[h]['raw_qp_two_fermion_norm']==old[h]['raw_qp_two_fermion_norm']
    result={'status':'passed','arithmetic':'exact FLINT rational',
            'cubic':check(three,12,args.cubic_tail_start,fmpq(2)),
            'quartic':check(four,20,args.quartic_tail_start,fmpq(41,4)),
            'analytic_tail_start':{'cubic':args.cubic_tail_start,'quartic':args.quartic_tail_start},
            'analytic_tail_constant':{'cubic':'3174','quartic':'1374987/32'},
            'analytic_tail_formula':'C_p*exp(1+p*(4*p-1)/(h*h-4*p*p-1))*(1+2*log(h))**(p-1)/((h-1)*h*(2*h-1))',
            'tail_dependency':'Tail bounds are mathematical inputs proved in the kernel note; this script certifies only the finite prefix.',
            'normalization_overlap_weights':[min(old),min(max(old),max(four))],
            'cubic_sha256':hashlib.sha256(p3.read_bytes()).hexdigest(),
            'quartic_sha256':hashlib.sha256(p4.read_bytes()).hexdigest(),
            'reference_sha256':hashlib.sha256(reference.read_bytes()).hexdigest(),
            'review_status':'computer-assisted scalar bound; not independently reviewed'}
    (HERE/'certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
