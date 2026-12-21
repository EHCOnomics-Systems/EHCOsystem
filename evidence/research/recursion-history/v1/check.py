"""Offline comparison of five displayed scores. This does not run the private calculation."""
from decimal import Decimal, InvalidOperation
from pathlib import Path
import argparse
import json
import re

REFERENCE = {
    'A': ['1.760','1.935','2.059','2.145','2.175'],
    'B': ['1.757','1.932','2.059','2.145','2.175']
}
STEPS = ['start','step 1','step 2','step 3','final']

def compare(reference, proposed):
    if len(proposed)!=5:
        raise ValueError('Supply five scores in order.')
    values=[]
    for token in proposed:
        if not isinstance(token,str) or not re.fullmatch(r'[+-]?[0-9]{1,10}(?:\.[0-9]{1,12})?',token):
            raise ValueError('Use ordinary decimal numbers for the five scores.')
        values.append(Decimal(token))
    diffs=[j for j,x in enumerate(values) if x!=Decimal(reference[j])]
    return diffs

def check_views():
    text=Path(__file__).with_name('index.html').read_text(encoding='utf8')
    marker='<script id="observations" type="application/json">'
    if text.count(marker)!=1:
        raise ValueError('Expected one set of observations.')
    obj=json.loads(text.split(marker)[1].split('</script>')[0])
    if obj.get('version')!=1 or set(obj['records'])!=set(REFERENCE):
        raise ValueError('Unrecognized data.')
    for name,ref in REFERENCE.items():
        rows=obj['records'][name]
        if set(rows)!={'original','changed','restored'}:
            raise ValueError('Check all three records.')
        for phase in ('original','changed','restored'):
            row=rows[phase]
            expected=ref[:]
            if phase=='changed':
                expected[1]=REFERENCE['B' if name=='A' else 'A'][1]
            diff=compare(ref,row['scores'])
            first=diff[0] if diff else None
            decision='Rejected' if diff else 'Accepted'
            if row['scores']!=expected or row['decision']!=decision or row['checked']!=(first+1 if diff else 5):
                raise ValueError('Data and comparison disagree.')
            print(name,phase,'|',('First difference at '+STEPS[first]) if diff else 'All five match','| Recorded decision',decision)
    print('All six displayed comparisons agree with the recorded decisions.')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('record',choices=tuple(REFERENCE),nargs='?')
    p.add_argument('scores',nargs='*')
    args=p.parse_args()
    try:
        if args.record is None:
            check_views()
            return 0
        ref=REFERENCE[args.record]
        diff=compare(ref,args.scores)
        if not diff:
            print('All five scores match.')
            return 0
        m=diff[0]
        print('First difference at',STEPS[m],'| Expected',ref[m],'| Supplied',args.scores[m])
        print('Final score differs.' if 4 in diff else 'Final score matches.')
        return 1
    except (ValueError, KeyError, TypeError, OSError, IndexError, InvalidOperation) as exc:
        p.error(str(exc))

if __name__=='__main__':
    raise SystemExit(main())
