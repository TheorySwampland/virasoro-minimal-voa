"""Exact q=7 weight-24 frontier: quotient layers five and six only."""

import hashlib
import json
import resource
import sys
import time
from pathlib import Path

from flint import fmpq,fmpq_mat

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
WORK=HERE.parent
sys.path.insert(0,str(WORK/'computation'))
from gram import Vacuum,partitions,inertia


def admissible(word):
    return all(a-b>=2 for a,b in zip(word,word[2:]))


def rows(matrix):
    return [[matrix[i,j] for j in range(matrix.ncols())] for i in range(matrix.nrows())]


def encode(matrix):
    return [[str(x) for x in row] for row in rows(matrix)]


def positive_certificate(matrix):
    data=rows(matrix);n=len(data);pivots=[]
    change=[[fmpq(int(i==j)) for j in range(n)] for i in range(n)]
    for k in range(n):
        pivot=data[k][k]
        if pivot<=0:
            if pivot<0:
                witness=[change[i][k] for i in range(n)]
                kind='negative_direction'
            else:
                index=next((j for j in range(k+1,n) if data[k][j]),None)
                if index is None:
                    witness=[change[i][k] for i in range(n)];kind='kernel_direction'
                else:
                    factor=data[k][index]/(abs(data[index][index])+1)
                    witness=[change[i][k]-factor*change[i][index] for i in range(n)]
                    kind='negative_direction'
            norm=sum((witness[i]*matrix[i,j]*witness[j] for i in range(n) for j in range(n)),fmpq(0))
            assert norm<0 if kind=='negative_direction' else norm==0
            return {'status':kind,'first_nonpositive_pivot':k,'pivot':str(pivot),
                    'inertia':list(inertia(rows(matrix))),'positive_pivots':pivots,
                    'witness':[str(x) for x in witness],'witness_norm':str(norm)}
        pivots.append(str(pivot))
        for j in range(k+1,n):
            factor=data[k][j]/pivot
            for i in range(n):change[i][j]-=factor*change[i][k]
        for i in range(k+1,n):
            factor=data[i][k]/pivot
            for j in range(i,n):
                data[i][j]-=factor*data[k][j]
                data[j][i]=data[i][j]
    return {'status':'positive_definite','inertia':[n,0,0],'positive_pivots':pivots}


def main():
    start=time.monotonic();weight=24
    all_words=partitions(weight)
    layers={p:sorted(word for word in all_words if len(word)==p and admissible(word)) for p in range(1,7)}
    assert not any(admissible(word) and len(word)>6 for word in all_words)
    assert layers[6]==[(6,6,4,4,2,2)]
    lower=sum((layers[p] for p in range(1,5)),[])
    basis=lower+layers[5]+layers[6]
    k=len(lower);n5=len(layers[5]);n6=len(layers[6]);n=len(basis)
    print(json.dumps({'stage':'start','q':7,'weight':weight,'layer_dimensions':{p:len(v) for p,v in layers.items()},
                      'lower_dimension':k,'full_dimension':n}),flush=True)
    vacuum=Vacuum(-fmpq(68,7));gram=[[fmpq(0) for _ in basis] for _ in basis]
    for i,left in enumerate(basis):
        for j in range(i+1):gram[i][j]=gram[j][i]=vacuum.inner(left,basis[j])
        if i%20==0 or i==n-1:
            print(json.dumps({'stage':'gram','completed_row':i+1,'elapsed_seconds':time.monotonic()-start}),flush=True)
    lower_block=fmpq_mat([row[:k] for row in gram[:k]])
    cross=fmpq_mat([row[k:] for row in gram[:k]])
    upper=fmpq_mat([row[k:] for row in gram[k:]])
    print(json.dumps({'stage':'lower_inverse','elapsed_seconds':time.monotonic()-start}),flush=True)
    lower_projection=lower_block.inv()*cross
    after4=upper-cross.transpose()*lower_projection
    s5=fmpq_mat([[after4[i,j] for j in range(n5)] for i in range(n5)])
    h5=-s5;cert5=positive_certificate(h5)
    result={'q':7,'c':'-68/7','weight':weight,
            'basis_by_length':{str(p):[list(word) for word in layer] for p,layer in layers.items()},
            'lower_dimension':k,'full_dimension':n,'raw_quotient_gram':[[str(x) for x in row] for row in gram],
            'after_length_four':encode(after4),'H5':encode(h5),'length_five_certificate':cert5,
            'lower_input':'The all-weight p<=4 theorem supplies lower nondegeneracy and signs. The exact inverse here is required only for the new Schur blocks.'}
    print(json.dumps({'stage':'length_five','status':cert5['status'],'inertia':cert5['inertia'],
                      'elapsed_seconds':time.monotonic()-start}),flush=True)
    if cert5['status']=='positive_definite':
        mixed=fmpq_mat([[after4[i,n5+j] for j in range(n6)] for i in range(n5)])
        raw6=fmpq_mat([[after4[n5+i,n5+j] for j in range(n6)] for i in range(n6)])
        s5_inverse_mixed=s5.inv()*mixed
        h6=raw6-mixed.transpose()*s5_inverse_mixed
        cert6=positive_certificate(h6)
        result.update({'mixed_five_six':encode(mixed),'raw_six_after_four':encode(raw6),
                       'H6':encode(h6),'length_six_certificate':cert6})
        print(json.dumps({'stage':'length_six','status':cert6['status'],'inertia':cert6['inertia'],
                          'elapsed_seconds':time.monotonic()-start}),flush=True)
        if cert6['status']!='positive_definite':
            v=fmpq_mat([[fmpq(x)] for x in cert6['witness']])
            u5=-s5_inverse_mixed*v
            u=fmpq_mat([[u5[i,0]] for i in range(n5)]+[[v[i,0]] for i in range(n6)])
            lower_coeff=-lower_projection*u
            result['full_fno_witness']=[str(lower_coeff[i,0]) for i in range(k)]+[str(u[i,0]) for i in range(n5+n6)]
    else:
        u=fmpq_mat([[fmpq(x)] for x in cert5['witness']]+[[fmpq(0)] for _ in range(n6)])
        lower_coeff=-lower_projection*u
        result['full_fno_witness']=[str(lower_coeff[i,0]) for i in range(k)]+[str(u[i,0]) for i in range(n5+n6)]
    result['elapsed_seconds']=time.monotonic()-start
    result['max_rss_raw']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    path=HERE/'matrix.json';path.write_text(json.dumps(result,indent=2)+'\n')
    passed=cert5['status']=='positive_definite' and result.get('length_six_certificate',{}).get('status')=='positive_definite'
    certificate={'status':'passed' if passed else 'requires_analysis','q':7,'c':'-68/7','weight':24,
                 'new_filtration_degrees':[5,6],'dimensions':[n5,n6],'arithmetic':'exact FLINT rational',
                 'quotient_basis':'FNO distance-two gap >=2, all parts >=2; all shorter lengths removed in each Schur complement',
                 'data_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                 'scope':'Only weight24 is computed. Prior coverage through23 uses the established lower-degree theorem and signature bootstrap; no weight25 claim is inferred.',
                 'review_status':'computer-assisted finite frontier result; not independently reviewed'}
    (HERE/'certificate.json').write_text(json.dumps(certificate,indent=2)+'\n')
    print(json.dumps(certificate,indent=2),flush=True)


if __name__=='__main__':main()
