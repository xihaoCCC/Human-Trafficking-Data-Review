"""Run from repository root with python profile_resources.py /outside/private/cache."""
import csv,sys,json,hashlib,zipfile,io
from pathlib import Path
import requests,openpyxl
from pypdf import PdfReader

def sheet(path,n=0):
    with path.open('rb') as f:
        book=openpyxl.load_workbook(f,read_only=True,data_only=True)
        yield from book.worksheets[n].values
        book.close()

def measure(i,p):
    if i.startswith('A.'):
        if i=='A.2':
            rows=(r[1:] for r in sheet(p)) # first column is a terms notice
        else:
            rows=csv.reader(p.open(encoding='utf-8-sig',newline=''))
        h=next(rows)
        assert h[0] in ('yearOfRegistration','yearRegister')
        n=blank=0
        for row in rows:
            assert len(row)==len(h)
            n+=1
            blank+=row[0] in ('',None)
        return dict(rows=n,fields=len(h),registration_field_blank=blank)
    if i in ('B.1','B.2','B.3'):
        r=csv.DictReader(p.open(encoding='utf-8-sig'))
        years=list(map(str,range(2014,2024)))
        assert r.fieldnames[-10:]==years
        countries=set()
        n=b=s=0
        for row in r:
            countries.add(row['Country'])
            n+=1
            for y in years:
                b+=row[y]==''
                s+=row[y]=='<5'
        return dict(series=n,geo_labels=len(countries),year_cells=n*10,blank_cells=b,below_five=s)
    if i.startswith('B.'):
        x=json.loads(p.read_bytes())
        v=x['value']
        vals=v.values() if isinstance(v,dict) else v
        return dict(populated_values=sum(t is not None for t in vals),geo_codes=len(x['dimension']['geo']['category']['index']),years=len(x['dimension']['time']['category']['index']))
    if i=='C.1':
        r=sheet(p,4)
        assert next(r)[11]=='NRM Referrals'
        a=[x[11] for x in r if x[2] in {'2025 Q4','2026 Q1','2026 Q2','2026 Q3'}]
        return dict(grouped_rows_in_window=len(a),referrals=sum(a))
    if i=='C.2':
        z=zipfile.ZipFile(p)
        r=csv.DictReader(io.TextIOWrapper(z.open('35100177.csv'),encoding='utf-8-sig'))
        a=[x for x in r if 'Trafficking in persons [1525]' in x.values()]
        return dict(rows=len(a),numeric_values=sum(x['VALUE']!='' for x in a),years_with_values=len({x['REF_DATE'] for x in a if x['VALUE']!=''}))
    if i=='D.3':
        pages=PdfReader(str(p)).pages
        return dict(pages=len(pages),pages_with_text=sum(bool(x.extract_text().strip()) for x in pages))
    if i=='E.2':
        a=list(sheet(p))[3:]
        a=[x for x in a if isinstance(x[2],(float,int)) and x[0]]
        assert len(a)==len({(x[0],x[2]) for x in a})
        return dict(country_years=len(a),codes=len({x[0] for x in a}),with_total=sum(isinstance(x[6],(float,int)) for x in a))
    raise KeyError(i)

if __name__=='__main__':
    root=Path(sys.argv[1]).resolve()
    if root.is_relative_to(Path.cwd()): raise ValueError('Use a private cache outside the repository')
    root.mkdir(exist_ok=True,parents=True)
    stats=[]; hashes=[]
    for source in csv.DictReader(open('sources.csv')):
        url=source['profile_url']
        if not url: continue
        i=source['id'];p=root/i
        if not p.exists():
            resp=requests.get(url,timeout=180)
            resp.raise_for_status()
            p.write_bytes(resp.content)
        metrics=measure(i,p)
        print(i,metrics,flush=True)
        stats.extend((i,k,v) for k,v in metrics.items())
        hashes.append((i,hashlib.sha256(p.read_bytes()).hexdigest()))
    Path('results').mkdir(exist_ok=True)
    for name,head,rows in [('metrics',['id','metric','value'],stats),('sha256',['id','sha256'],hashes)]:
        with open('results/'+name+'.csv','w',newline='') as f:
            w=csv.writer(f);w.writerow(head);w.writerows(rows)
