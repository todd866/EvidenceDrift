from urllib.parse import urlencode
from urllib.request import urlopen
import csv,hashlib,io,sys
from pathlib import Path

def fetch(root,year,dataset):
    params={'$select':'year,clinicid,locationabbr,questionid,breakout,data_value,data_value_num',
            '$where':"questionid in ('Q301','Q303','Q305','Q306','Q308','Q309')",
            '$order':'clinicid,questionid,breakout','$limit':90000}
    url='https://data.cdc.gov/resource/'+dataset+'.csv?'+urlencode(params)
    data=urlopen(url,timeout=100).read()
    rows=list(csv.DictReader(io.StringIO(data.decode())))
    if not 0<len(rows)<90000 or {r['year'] for r in rows}!={str(year)}:
        raise ValueError('check coverage')
    print(year,len(rows),hashlib.sha256(data).hexdigest(),flush=True)
    (root/f'path{year}.csv').write_bytes(data)

if __name__=='__main__':
    for y,d in [(2020,'4yy2-qa9v'),(2021,'24w5-nppr'),(2023,'9tjt-seye')]:
        fetch(Path(sys.argv[1]),y,d)
