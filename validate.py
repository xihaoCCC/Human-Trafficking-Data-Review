"""Cross-check the aggregate results with alternate computations. Requires Poppler."""
import csv,sys,json,zipfile,subprocess
import pandas as pd
from pathlib import Path
from collections import Counter
root=Path(sys.argv[1])
out={}
for i in ['A.1','A.2','A.3']:
    if i=='A.2':
        x=pd.read_excel(root/i,keep_default_na=False).iloc[:,1:]
    else:
        x=pd.read_csv(root/i,keep_default_na=False,dtype=str)
    out[i]=(len(x),len(x.columns),(x.iloc[:,0]=='').sum())
for i in ['B.1','B.2','B.3']:
    x=pd.read_csv(root/i,keep_default_na=False,dtype=str)
    a=x.loc[:,'2014':'2023']
    out[i]=(len(x),x.Country.nunique(),a.size,(a=='').sum().sum(),(a=='<5').sum().sum())
for i in ['B.4','B.5']:
    d=json.loads((root/i).read_bytes())
    dims=dict(zip(d['id'],d['size']))
    out[i]=(pd.Series(d['value']).count(),dims['geo'],dims['time'])
x=pd.read_excel(root/'C.1',sheet_name='Referrals - Pivot 1 Grouped Tab')
v=x[x['Year of Referral']*4+x['Quarter of Referral'].str[-1].astype(int)>2025*4+3]
assert v['Year of Referral'].max()==2026 and '2026 Q4' not in v.iloc[:,2].values
out['C.1']=(len(v),v['NRM Referrals'].sum())
with zipfile.ZipFile(root/'C.2') as z:
    a=[]
    for x in pd.read_csv(z.open('35100177.csv'),usecols=['REF_DATE','Violations','VALUE'],chunksize=200000):
        a.append(x[x.Violations=='Trafficking in persons [1525]'])
    u=pd.concat(a)
    out['C.2']=(len(u),u.VALUE.count(),u.dropna(subset=['VALUE']).REF_DATE.nunique())
pages=subprocess.check_output(['pdftotext',str(root/'D.3'),'-']).split(b'\x0c')[:-1]
out['D.3']=(len(pages),sum(bool(p.strip()) for p in pages))
x=pd.read_excel(root/'E.2',header=2).dropna(subset=['code','Year'])
out['E.2']=(len(x),x.code.nunique(),pd.to_numeric(x.Overall_3P,errors='coerce').count())
expected={}
for r in csv.DictReader(open('results/metrics.csv')):
    expected.setdefault(r['id'],[]).append(int(r['value']))
assert set(expected)==set(out)
for i,a in out.items():
    print(i,a,expected[i],flush=True)
    assert list(a)==expected[i]
print('PASS',sum(map(len,out.values())))
