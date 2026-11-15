"""Exact ground-symbol reference comparison for p=3,4,5 and every m>=p."""

import hashlib
import json
from math import factorial
from pathlib import Path
import sys

import sympy as s
from flint import fmpq_poly

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
WORK=HERE.parent.parent
sys.path.insert(0,str(WORK/'computation'))
from gram import Vacuum,partitions
from determinant import determinant

c,m,x=s.symbols('c m x')


def expression(polynomial):
    return sum((s.Rational(str(value))*c**i for i,value in enumerate(polynomial)),s.Integer(0))


def coefficient_certificate(polynomial,variable,strict=True):
    coefficients=list(reversed(s.Poly(s.expand(polynomial),variable).all_coeffs()))
    if strict:
        assert coefficients[0]>0,('nonpositive endpoint',polynomial)
        assert all(value>=0 for value in coefficients),('mixed coefficients',polynomial)
        sign=1
    else:
        assert coefficients[0]!=0,('zero endpoint',polynomial)
        sign=s.sign(coefficients[0])
        assert all(sign*value>=0 for value in coefficients),('mixed coefficients',polynomial)
    return {'coefficients_ascending':[str(value) for value in coefficients],
            'constant_sign':int(sign),'degree':len(coefficients)-1}


def inspect(p):
    h=2*p
    basis=sorted(partitions(h),key=lambda state:(len(state),state))
    assert basis[-1]==(2,)*p and all(len(state)<p for state in basis[:-1])
    vacuum=Vacuum(0);vacuum.c=fmpq_poly([0,1])
    gram=[[fmpq_poly(vacuum.inner(left,right)) for right in basis] for left in basis]
    full=determinant(gram)
    lower=determinant([row[:-1] for row in gram[:-1]])
    schur=s.factor((-1)**p*expression(full)/expression(lower))
    alpha=(6*m+5)/(2*m+3)
    charge=-2*m*alpha
    actual=s.factor(s.cancel(schur.subs(c,charge)))
    reference=factorial(p)*s.prod(m-j for j in range(p))
    difference=s.factor(s.cancel(actual-alpha**p*reference))
    numerator,denominator=s.fraction(difference)
    shifted_numerator=s.expand(numerator.subs(m,p+x))
    shifted_denominator=s.expand(denominator.subs(m,p+x))
    if shifted_denominator.subs(x,0)<0:
        numerator=-numerator;denominator=-denominator
        shifted_numerator=-shifted_numerator;shifted_denominator=-shifted_denominator
    numerator_certificate=coefficient_certificate(shifted_numerator,x)
    denominator_certificate=coefficient_certificate(shifted_denominator,x)
    lower_certificates=[]
    _,factors=lower.factor()
    for polynomial,power in factors:
        transformed=s.cancel(expression(polynomial).subs(c,charge))
        a,b=s.fraction(transformed)
        lower_certificates.append({'c_factor':str(expression(polynomial)),'multiplicity':power,
                                   'shifted_numerator':coefficient_certificate(a.subs(m,p+x),x,False),
                                   'shifted_denominator':coefficient_certificate(b.subs(m,p+x),x,False)})
    record={'p':p,'weight':h,'universal_basis':basis,'lower_dimension':len(basis)-1,
            'corrected_schur_c':str(schur),'corrected_schur_c_latex':s.latex(schur),
            'actual_m':str(actual),'actual_m_latex':s.latex(actual),
            'reference_Q':str(s.factor(reference)),'alpha':str(alpha),
            'difference':str(difference),'difference_latex':s.latex(difference),
            'difference_numerator':str(s.factor(numerator)),
            'difference_denominator':str(s.factor(denominator)),
            'difference_shift_numerator':numerator_certificate,
            'difference_shift_denominator':denominator_certificate,
            'lower_determinant_factor_certificate':lower_certificates,
            'status':'strictly positive for all real m>=p'}
    Vacuum.insert.cache_clear();Vacuum.act.cache_clear();Vacuum.inner.cache_clear()
    return record


def main():
    rows=[]
    path=HERE/'comparison.json'
    for p in [3,4,5]:
        record=inspect(p)
        rows.append(record)
        path.write_text(json.dumps(rows,indent=2)+'\n')
        print(json.dumps({key:record[key] for key in ['p','weight','lower_dimension','corrected_schur_c','difference','status']}),flush=True)
    certificate={'status':'passed','scope':'p=3,4,5, h=2p, every real m>=p',
                 'conclusion':'H_p(-2m(6m+5)/(2m+3)) > ((6m+5)/(2m+3))^p p! m_under_p',
                 'method':'Exact generic-c Gram determinant ratio; nonzero lower determinant and positive shifted numerator/denominator coefficients at m=p+x.',
                 'data_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                 'review_status':'computer-assisted parameter-family proof; not independently reviewed'}
    (HERE/'certificate.json').write_text(json.dumps(certificate,indent=2)+'\n')
    print(json.dumps(certificate,indent=2),flush=True)


if __name__=='__main__':main()
