"""Optional stronger reference comparison using the already computed weight44 forms."""

import hashlib
import json
import sys
import time
from math import prod
from pathlib import Path

from flint import fmpq,fmpq_mat

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'cluster-resummation'/'exterior'))
from comparison import pure_image
from check import positive_certificate,encode,rows
from gram import inertia


def main():
    started=time.monotonic()
    source=HERE/'matrix.json';saved=json.loads(source.read_text());records=[]
    for p in [5,6]:
        basis=[tuple(s) for s in saved['basis_by_length'][str(p)]]
        h=fmpq_mat([[fmpq(x) for x in row] for row in saved[f'H{p}']])
        images=[dict(pure_image(word)) for word in basis]
        support=set().union(*(v.keys() for v in images))
        print(json.dumps({'stage':'exterior_image','p':p,'dimension':len(basis),
                          'exterior_support':len(support),'elapsed_seconds':time.monotonic()-started}),flush=True)
        weighted=[{word:coefficient*prod(index for flavor,index in word) for word,coefficient in v.items()}
                  for v in images]
        q=fmpq_mat([[sum((coefficient*right.get(word,0) for word,coefficient in left.items()),0)
                     for right in images] for left in weighted])
        difference=h-fmpq(11,5)**p*q
        certificate=positive_certificate(difference)
        record={'p':p,'weight':44,'dimension':len(basis),'reference_exterior_support':len(support),
                'Q':encode(q),'difference':encode(difference),'certificate':certificate,
                'reference_inertia':list(inertia(rows(q)))}
        records.append(record)
        print(json.dumps({'p':p,'status':certificate['status'],'elapsed_seconds':time.monotonic()-started}),flush=True)
        if certificate['status']!='positive_definite':break
    output={'q':5,'weight':44,'candidate':'H_p >= (11/5)^p Q_(1,p)',
            'actual_matrix_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'records':records,'scope':'Only this stronger comparison at the already computed frontier weight.',
            'review_status':'exact finite comparison; not independently reviewed'}
    (HERE/'reference.json').write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':main()
