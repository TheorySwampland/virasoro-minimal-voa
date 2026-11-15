"""Export the saved quartic lifts as PBW vectors for the fermion-sector route."""

import json
from pathlib import Path
from sympy import Matrix,Rational

HERE=Path(__file__).resolve().parent


def encode_vector(coefficients,basis):
    result={}
    for coefficient,vector in zip(coefficients,basis):
        for state,value in vector:
            word=tuple(state)
            result[word]=result.get(word,0)+coefficient*Rational(value)
    return [[list(word),str(value)] for word,value in sorted(result.items()) if value]


def main():
    output=[]
    for line in (HERE/'anchor.jsonl').read_text().splitlines():
        record=json.loads(line)
        counts=record['qp_dimensions']
        lower=counts['2']+counts['3']
        n=lower+counts['4']
        cluster=Matrix(record['cluster_coordinates']).applyfunc(Rational)
        coordinate=Matrix.zeros(n,cluster.cols)
        for i in range(cluster.rows):
            for j in range(cluster.cols):coordinate[lower+i,j]=cluster[i,j]
        lift=Matrix(record['lift']).applyfunc(Rational)
        raw=lift*coordinate
        coefficients=[Matrix(m).applyfunc(Rational) for m in record['even_coefficient']]
        even=sum(((-2)**power*m for power,m in enumerate(coefficients)),Matrix.zeros(coefficients[0].rows))
        number_lower=counts['2']
        correction=even[:number_lower,:number_lower].inv()*even[:number_lower,number_lower:]
        orthogonal=raw-lift[:,:number_lower]*correction
        output.append({'weight':record['weight'],
                       'quadratic':[encode_vector(lift[:,i],record['qp_basis']) for i in range(number_lower)],
                       'raw_quartic':[encode_vector(raw[:,j],record['qp_basis']) for j in range(raw.cols)],
                       'quadratic_orthogonal_at_minus_two':[encode_vector(orthogonal[:,j],record['qp_basis'])
                                                           for j in range(orthogonal.cols)],
                       'oscillator_gram':[row[number_lower:] for row in record['even_coefficient'][4][number_lower:]]})
    (HERE/'fermion-lift.json').write_text(json.dumps(output,indent=2)+'\n')
    print([(row['weight'],len(row['raw_quartic'])) for row in output])


if __name__=='__main__':main()
