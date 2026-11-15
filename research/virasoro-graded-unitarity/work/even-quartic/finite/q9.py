"""Exact q=9 quasiprimary certificate at the two missing even weights 24,26.

Run with uv run --with python-flint==0.9.0 --with sympy python q9.py.
Only length-at-most-four PBW spaces are used, never the full weight space.
"""

import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
WORK=HERE.parent.parent
sys.path.insert(0,str(WORK/'quartic'))
from anchor import qp_basis
from gram import Vacuum,inertia
from flint import fmpq,fmpq_mat


def matrix_rows(matrix):
    return [[matrix[i,j] for j in range(matrix.ncols())] for i in range(matrix.nrows())]


def encode(matrix):
    return [[str(x) for x in row] for row in matrix_rows(matrix)]


def positive_pivots(matrix):
    data=matrix_rows(matrix)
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


def inspect(weight):
    basis,vectors,lengths=qp_basis(weight)
    vacuum=Vacuum(-fmpq(46,3))
    size=len(basis)
    pbw=[[fmpq(0) for _ in basis] for _ in basis]
    for i,left in enumerate(basis):
        for j in range(i+1):
            pbw[i][j]=pbw[j][i]=vacuum.inner(left,basis[j])
    sparse=[[(i,x) for i,x in enumerate(vector) if x] for vector in vectors]
    gram=fmpq_mat([[sum((x*y*pbw[i][j] for i,x in left for j,y in right),fmpq(0))
                    for right in sparse] for left in sparse])
    dimensions={p:lengths.count(p) for p in [2,3,4]}
    assert lengths==[2]*dimensions[2]+[3]*dimensions[3]+[4]*dimensions[4]
    n2=dimensions[2];n3=n2+dimensions[3];n4=n3+dimensions[4]
    lower=fmpq_mat([[gram[i,j] for j in range(n3)] for i in range(n3)])
    mixed=fmpq_mat([[gram[i,j] for j in range(n3,n4)] for i in range(n3)])
    quartic=fmpq_mat([[gram[i,j] for j in range(n3,n4)] for i in range(n3,n4)])
    assert lower.det()!=0
    schur=quartic-mixed.transpose()*lower.inv()*mixed
    pivots=positive_pivots(schur)
    lower_inertia=list(inertia(matrix_rows(lower)))
    full_inertia=list(inertia(matrix_rows(gram)))
    assert lower_inertia==[n2,dimensions[3],0]
    assert full_inertia==[n2+dimensions[4],dimensions[3],0]
    record={'q':9,'c':'-46/3','weight':weight,
            'filtered_pbw_dimension':size,'qp_dimension':n4,
            'qp_dimension_by_length':{str(p):dimensions[p] for p in dimensions},
            'lower_qp_inertia':lower_inertia,'full_qp_inertia':full_inertia,
            'quartic_schur_inertia':[dimensions[4],0,0],
            'quartic_schur_positive_pivots':pivots,
            'qp_basis':[[[list(word),str(value)] for word,value in zip(basis,vector) if value]
                        for vector in vectors],
            'qp_gram':encode(gram),'quartic_schur':encode(schur)}
    Vacuum.insert.cache_clear();Vacuum.act.cache_clear();Vacuum.inner.cache_clear()
    return record


def main():
    records=[]
    path=HERE/'q9.jsonl'
    with path.open('w') as handle:
        for weight in [24,26]:
            record=inspect(weight)
            records.append(record)
            handle.write(json.dumps(record)+'\n');handle.flush()
            print(json.dumps({k:record[k] for k in ['weight','filtered_pbw_dimension','qp_dimension_by_length',
                                                  'lower_qp_inertia','full_qp_inertia','quartic_schur_inertia']}),flush=True)
    # Identify the existing prefix, without recomputing or extending it.
    old=WORK/'computation'/'scan.jsonl'
    previous=[json.loads(line) for line in old.read_text().splitlines()]
    prefix={row['weight']:row for row in previous if row['q']==9}
    assert set(range(23)).issubset(prefix)
    assert all(step['nondegenerate'] and step['sign_correct']
               for h in range(23) for step in prefix[h]['filtration'])
    certificate={'status':'passed','arithmetic':'exact FLINT rational',
                 'q':9,'central_charge':'-46/3','new_quasiprimary_weights':[24,26],
                 'quartic_dimensions':[r['qp_dimension_by_length']['4'] for r in records],
                 'conclusion':'The universal quasiprimary length<=4 restrictions are nondegenerate; the new quartic Schur forms are positive definite.',
                 'quotient_argument':'Restricted nondegeneracy forces zero intersection with the full Shapovalov radical at these quasiprimary weights.',
                 'existing_prefix_weights':[0,22],
                 'q9_data_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                 'existing_scan_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),
                 'scope':'This completes only the two missing even quasiprimary checks; the separate odd-weight and h>=28 analytic arguments supply the rest.',
                 'review_status':'computer-assisted proof prefix; not independently reviewed'}
    (HERE/'certificate.json').write_text(json.dumps(certificate,indent=2)+'\n')
    print(json.dumps(certificate,indent=2),flush=True)


if __name__=='__main__':main()
