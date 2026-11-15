"""Export unprojected pair and triple Riesz lines from the saved split data."""

import json
from pathlib import Path
from sympy import Matrix,Rational

HERE=Path(__file__).resolve().parent


def vector(coefficients,basis):
    result={}
    for coefficient,source in zip(coefficients,basis):
        if not coefficient:continue
        for word,value in source:
            word=tuple(word)
            result[word]=result.get(word,0)+coefficient*Rational(value)
    return [[list(word),str(value)] for word,value in sorted(result.items()) if value]


def main():
    output=[]
    for line in (HERE/'split.jsonl').read_text().splitlines():
        r=json.loads(line)
        a=Matrix(r['quartic_oscillator']).applyfunc(Rational)
        pair=Matrix(r['double_pair_evaluation']).applyfunc(Rational)
        triple=Matrix(r['triple_evaluation']).applyfunc(Rational)
        pair_vector=a.inv()*pair;triple_vector=a.inv()*triple
        pair_norm=(pair.T*pair_vector)[0];triple_norm=(triple.T*triple_vector)[0]
        overlap=(triple.T*pair_vector)[0];coefficient=overlap/triple_norm
        cluster=pair_vector-coefficient*triple_vector
        c=Matrix(r['cluster_coordinate']).applyfunc(Rational)
        w=Matrix(r['line_coordinate']).applyfunc(Rational)
        assert cluster==c*w
        lower=r['qp_dimension_by_length']['2']+r['qp_dimension_by_length']['3']
        lift=Matrix(r['canonical_lift']).applyfunc(Rational)[:,lower:]
        output.append({'weight':r['weight'],
                       'unprojected_double_pair_pbw':vector(lift*pair_vector,r['qp_basis']),
                       'triple_ground_pbw':vector(lift*triple_vector,r['qp_basis']),
                       'cluster_double_pair_pbw':vector(lift*cluster,r['qp_basis']),
                       'unprojected_double_pair_oscillator_norm':str(pair_norm),
                       'triple_ground_oscillator_norm':str(triple_norm),
                       'pair_triple_oscillator_overlap':str(overlap),
                       'triple_subtraction_coefficient':str(coefficient),
                       'cluster_double_pair_oscillator_norm':r['double_pair_line_oscillator_norm']})
    (HERE/'channel.json').write_text(json.dumps(output,indent=2)+'\n')
    print([r['weight'] for r in output])


if __name__=='__main__':main()
