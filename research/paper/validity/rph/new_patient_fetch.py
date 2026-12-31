from urllib.parse import urlencode
from urllib.request import urlopen
import csv,hashlib,io,sys
from pathlib import Path

def fetch(root,year,dataset):
    params={'$select':'year,clinicid,locationabbr,questionid,filterid,breakout,data_value,data_value_num',
            '$where':"filterid='F009' AND questionid in ('Q011','Q019','Q025','Q027')",
            '$order':'clinicid,questionid,filterid,breakout','$limit':90000}
    url='https://data.cdc.gov/resource/'+dataset+'.csv?'+urlencode(params)
    data=urlopen(url,timeout=100).read()
    rows=list(csv.DictReader(io.StringIO(data.decode())))
    if not 0<len(rows)<90000 or {r['year'] for r in rows}!={str(year)}:
        raise ValueError('check coverage')
    print(year,len(rows),hashlib.sha256(data).hexdigest(),flush=True)
    (root/f'np{year}.csv').write_bytes(data)

if __name__=='__main__':
    for y,d in [(2023,'cchw-gdwa'),(2021,'ey8b-ejrf')]:
        fetch(Path(sys.argv[1]),y,d)
    for y,d in [(2020,'3x54-3thk'),(2022,'6b72-bttu')]:
        fetch(Path(sys.argv[1]),y,d)
