"""Extract compact exact witnesses that D and Z_23 already span each tested layer."""

import hashlib
import json
from pathlib import Path
from sympy import Matrix,Rational

from rank import basis

HERE=Path(__file__).resolve().parent


def main():
    source=HERE/'rank.jsonl';output=[]
    for line in source.read_text().splitlines():
        r=json.loads(line)
        z=next(block for block in r['Z_blocks'] if (block['n'],block['m'])==(2,3))
        d=Matrix(r['translation']).applyfunc(Rational)
        a=Matrix(z['Z']).applyfunc(Rational)
        spanning=d.row_join(a)
        indices=spanning.rref()[1]
        assert len(indices)==r['target_dimension']
        selected=spanning[:,indices]
        determinant=selected.det()
        assert determinant!=0
        lower=basis(r['p']-1,r['weight']-5)
        chosen=[list(lower[i-d.cols]) for i in indices if i>=d.cols]
        record={'p':r['p'],'weight':r['weight'],'target_dimension':r['target_dimension'],
                'translation_columns':d.cols,'selected_column_indices':list(indices),
                'selected_Z23_source_words':chosen,'square_determinant':str(determinant),
                'square_witness_matrix':[[str(x) for x in selected.row(i)] for i in range(selected.rows)],
                'actual_metric_dependency':{'length':r['p']-1,
                                            'weights':[r['weight']-5,r['weight']-3,r['weight']-2]}}
        output.append(record)
        print({k:v for k,v in record.items() if k not in ['square_witness_matrix','square_determinant']})
    result={'status':'passed','statement':'Translation and Z_(2,3) alone span each displayed actual quotient layer.',
            'witnesses':output,'rank_data_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'scope':'Only the selected blocks; no all-later-weight spanning theorem is inferred.'}
    (HERE/'witness.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()
