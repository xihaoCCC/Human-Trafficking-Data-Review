"""Compare two coding decisions on fixed public releases. Run after profile_resources.py."""
import csv
from collections import Counter
from pathlib import Path
import sys
import pandas as pd

root = Path(sys.argv[1])
rows = []
flags = ['isForcedLabour', 'isSexualExploit']
with (root/'A.1').open(encoding='utf-8-sig') as f:
    pairs = Counter((r[flags[0]], r[flags[1]]) for r in csv.DictReader(f))
df = pd.read_csv(root/'A.1', usecols=flags, dtype=str, na_filter=False)
assert pairs == Counter(df[flags].itertuples(index=False, name=None))
assert set(pairs) == {('', ''), ('1', ''), ('', '1'), ('1', '1')}
for key, label in [(('', ''),'both_blank'), (('1','1'),'both_marked'),
                   (('1',''),'labour_only_marked'), (('','1'),'sexual_only_marked')]:
    rows.append(('A.1', label, pairs[key], len(df)))
years = [str(y) for y in range(2014, 2024)]
for i in ('B.1', 'B.2', 'B.3'):
    with (root/i).open(encoding='utf-8-sig') as f:
        cells = Counter(r[y] for r in csv.DictReader(f) for y in years)
    assert all(v in ('', '<5') or v.isdecimal() for v in cells)
    frame = pd.read_csv(root/i, usecols=years, na_filter=False, dtype=str)
    n = frame.size
    observed = n - cells['']
    assert (observed, cells['0'], cells['<5']) == tuple(int(t.sum().sum()) for t in
        (frame.ne(''), frame.eq('0'), frame.eq('<5')))
    rows.extend([(i,'nonblank',observed,n), (i,'literal_zero_among_nonblank',cells['0'],observed),
                 (i,'bounded_among_nonblank',cells['<5'],observed)])
with open('results/sensitivity.csv','w',newline='') as f:
    w = csv.writer(f,lineterminator='\n')
    w.writerow(['id','measure','numerator','denominator','percent'])
    for i,k,a,b in rows:
        w.writerow([i,k,a,b,f'{100*a/b:.1f}'])
