"""Exact q=5 weight-44 frontier: true quotient layers five and six only."""

import hashlib
import json
import resource
import sys
import time
from functools import cache
from pathlib import Path

from flint import fmpq,fmpq_mat

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
WORK=HERE.parent
sys.path.insert(0,str(WORK/'computation'))
from gram import Vacuum,inertia


@cache
def weak_partitions(total,length,maximum):
    if length==0:return ((),) if total==0 else ()
    return tuple((n,)+tail for n in range(min(total,maximum),-1,-1)
                 for tail in weak_partitions(total-n,length-1,n))


def basis_layer(weight,length):
    excess=weight-length*(length+1)
    if excess<0:return []
    return sorted(tuple(mu[i]+2*(length-i) for i in range(length))
                  for mu in weak_partitions(excess,length,excess))


def rows(a):
    return [[a[i,j] for j in range(a.ncols())] for i in range(a.nrows())]


def encode(a):
    return [[str(x) for x in row] for row in rows(a)]


def positive_certificate(a):
    data=rows(a);pivots=[]
    for k in range(len(data)):
        pivot=data[k][k]
        if pivot<=0:
            return {'status':'not_positive','first_nonpositive_pivot':k,
                    'pivot':str(pivot),'inertia':list(inertia(rows(a)))}
        pivots.append(str(pivot))
        for i in range(k+1,len(data)):
            factor=data[i][k]/pivot
            for j in range(i,len(data)):
                data[i][j]-=factor*data[k][j]
                data[j][i]=data[i][j]
    return {'status':'positive_definite','inertia':[len(data),0,0],'positive_pivots':pivots}


def main():
    began=time.monotonic();weight=44
    layers={p:basis_layer(weight,p) for p in range(1,7)}
    lower=sum((layers[p] for p in range(1,5)),[])
    basis=lower+layers[5]+layers[6]
    k=len(lower);n5=len(layers[5]);n6=len(layers[6]);n=len(basis)
    print(json.dumps({'stage':'start','weight':weight,'layer_dimensions':{p:len(v) for p,v in layers.items()},
                      'lower_dimension':k,'full_dimension':n}),flush=True)
    vacuum=Vacuum(-fmpq(22,5));g=[[fmpq(0) for _ in basis] for _ in basis]
    for i,left in enumerate(basis):
        for j in range(i+1):g[i][j]=g[j][i]=vacuum.inner(left,basis[j])
        if i%40==0 or i==n-1:
            print(json.dumps({'stage':'gram','row':i+1,'elapsed_seconds':time.monotonic()-began,
                              'max_rss_raw':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}),flush=True)
    lower_block=fmpq_mat([row[:k] for row in g[:k]])
    cross=fmpq_mat([row[k:] for row in g[:k]])
    upper=fmpq_mat([row[k:] for row in g[k:]])
    print(json.dumps({'stage':'lower_inverse','elapsed_seconds':time.monotonic()-began}),flush=True)
    after4=upper-cross.transpose()*lower_block.inv()*cross
    s5=fmpq_mat([[after4[i,j] for j in range(n5)] for i in range(n5)])
    h5=-s5;cert5=positive_certificate(h5)
    result={'q':5,'c':'-22/5','weight':weight,
            'basis_by_length':{str(p):[list(s) for s in v] for p,v in layers.items()},
            'lower_dimension':k,'full_dimension':n,'H5':encode(h5),'length_five_certificate':cert5,
            'lower_nonzero':'The inverse exists exactly; lower-length positivity/nondegeneracy is covered by the all-weight p<=4 theorem.'}
    print(json.dumps({'stage':'length_five','status':cert5['status'],'elapsed_seconds':time.monotonic()-began}),flush=True)
    if cert5['status']=='positive_definite':
        mixed=fmpq_mat([[after4[i,n5+j] for j in range(n6)] for i in range(n5)])
        raw6=fmpq_mat([[after4[n5+i,n5+j] for j in range(n6)] for i in range(n6)])
        h6=raw6-mixed.transpose()*s5.inv()*mixed
        cert6=positive_certificate(h6)
        result.update({'H6':encode(h6),'length_six_certificate':cert6})
        print(json.dumps({'stage':'length_six','status':cert6['status'],'elapsed_seconds':time.monotonic()-began}),flush=True)
    result['elapsed_seconds']=time.monotonic()-began
    result['max_rss_raw']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    path=HERE/'matrix.json'
    path.write_text(json.dumps(result,indent=2)+'\n')
    certificate={'status':'passed' if cert5['status']=='positive_definite' and result.get('length_six_certificate',{}).get('status')=='positive_definite' else 'requires_analysis',
                 'q':5,'weight':44,'new_filtration_degrees':[5,6],
                 'dimensions':[n5,n6],'arithmetic':'exact FLINT rational',
                 'quotient_basis':'FNO adjacent gap at least two; all lower lengths included in each Schur complement',
                 'data_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                 'scope':'Only the actual weight-44 frontier. No conclusion at weight45 or higher is inferred.',
                 'review_status':'computer-assisted finite result; not independently reviewed'}
    (HERE/'certificate.json').write_text(json.dumps(certificate,indent=2)+'\n')
    print(json.dumps(certificate,indent=2),flush=True)


if __name__=='__main__':main()
