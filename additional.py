"""Profile manually obtained D.4 and E.4 files outside the checkout. No record exports."""
from pathlib import Path
from collections import Counter
import csv, hashlib, sys
import pandas as pd

root = Path(sys.argv[1]).resolve()
if root.is_relative_to(Path.cwd()):
    raise ValueError('Keep inputs outside the repository')
paths = [root/name for name in (
    'Human_Trafficking_Court_Decission_utf8.csv','Human_Trafficking_Data_Evaluation_utf8.csv',
    'Data_Dictionary.csv','HTI 00-11 stata12.dta','HTI 00-11 stata13.dta.zip')]
def table(p, delimiter):
    with p.open(encoding='utf-8-sig',newline='') as f:
        h,*rows = csv.reader(f,delimiter=delimiter)
    assert all(len(r)==len(h) for r in rows)
    df = pd.read_csv(p,sep=delimiter,dtype=str,na_filter=False,encoding='utf-8-sig')
    assert h == list(df) and df.values.tolist()==rows
    return df
d,e,b = [table(p,s) for p,s in zip(paths[:3],[';',';',','])]
assert set(b['column'])==set(d)|set(e)
key='File Name'
assert d[key].is_unique and e[key].is_unique and set(d[key])==set(e[key]) and '' not in set(d[key])
z = d.merge(e[[key,'Pertimbangan Hukum']],on=key,validate='one_to_one')
flags = z['Pertimbangan Hukum']
assert set(flags)=={'TRUE','FALSE'}
m={'rows':len(d),'columns':len(d.columns),'evaluation_columns':len(e.columns),
   'matched':len(z),'literal_decision_numbers':d['Nomor putusan'].nunique(),
   'reasoning_nonblank':int(z['Pertimbangan hukum'].str.strip().ne('').sum()),
   'reasoning_flag_false':int(flags.eq('FALSE').sum()),'placeholder_year':int(d.Tahun.eq('20XX').sum())}
assert set(d.Tahun)=={'2023','2024','20XX'}
a,c = [pd.read_stata(p,convert_categoricals=False) for p in paths[3:]]
pd.testing.assert_frame_equal(a,c,check_exact=True)
pairs=list(zip(a.ccode,a.year))
assert len(set(pairs))==len(a) and a[['ccode','year']].notna().all().all()
freq=Counter(a.ccode)
years=sorted(set(a.year))
assert years==list(range(2001,2012))
keep=a.groupby('ccode').year.transform('nunique').eq(len(years))
assert sum(keep)==sum(n for n in freq.values() if n==len(years))
t={'rows':len(a),'columns':len(a.columns),'codes':len(freq),'names':a.country.nunique(),
   'years':len(years),'first_year':min(years),'last_year':max(years),
   'complete_codes':a.loc[keep,'ccode'].nunique(),'complete_rows':int(keep.sum()),
   'excluded_rows':int((~keep).sum())}
print(m,t)
with open('results/additional.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['id','metric','value'])
    for i,r in [('D.4',m),('E.4',t)]:
        w.writerows((i,k,v) for k,v in r.items())
with open('results/additional_hashes.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['filename','sha256'])
    w.writerows((p.name,hashlib.sha256(p.read_bytes()).hexdigest()) for p in paths)
