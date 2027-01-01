"""Check aggregate counts only. Figure risk rows transcribed from 3F and S3."""
import csv
import gzip
import hashlib
import io
from urllib.request import urlopen

from openpyxl import load_workbook

BASE = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC10666338.1/12920_2023_1727_MOESM'
with urlopen(BASE + '2_ESM.xlsx', timeout=60) as response:
    raw = response.read()
assert hashlib.sha256(raw).hexdigest() == '6c322061a7196f045a134e24cfa0af196a3d0262c0498739d372661dbb8c4c10'
rows = list(load_workbook(io.BytesIO(raw), read_only=True, data_only=True).active.values)
for accession, col, step, high, low in [
    ('GSE25055', 0, 1000, [153, 42, 11, 0], [153, 85, 21, 0]),
    ('GSE25065', 3, 500, [91, 70, 50, 22, 1, 0], [91, 87, 64, 31, 7, 1]),
]:
    url = ('https://ftp.ncbi.nlm.nih.gov/geo/series/GSE25nnn/'
           f'{accession}/matrix/{accession}_series_matrix.txt.gz')
    fields = {}
    with urlopen(url, timeout=60) as stream, gzip.GzipFile(fileobj=stream) as f:
        for line in f:
            if line.startswith(b'!series_matrix_table_begin'):
                break
            if line.startswith(b'!Sample_characteristics_ch1'):
                cells = next(csv.reader([line.decode()], delimiter='\t'))[1:]
                name = cells[0].split(':')[0]
                assert name not in fields
                fields[name] = [v.partition(':')[2].strip() for v in cells]
    status = fields['pathologic_response_pcr_rd']
    event = list(map(int, fields['drfs_1_event_0_censored']))
    years = list(map(float, fields['drfs_even_time_years']))
    assert len(status) == len(event) == len(years)
    assert set(status) == {'pCR', 'RD', 'NA'} and set(event) == {0, 1}
    assert all(y >= 0 for y in years)
    data = [(e, y) for s, e, y in zip(status, event, years) if s != 'NA']
    assert rows[1][col].strip() == accession
    assert [rows[i][col].strip() for i in (4, 5)] == ['Alive', 'Dead']
    counts = [int(rows[i][col+1].split()[0]) for i in (4, 5)]
    assert counts == [sum(e == flag for e, _ in data) for flag in (0, 1)]
    assert int(rows[2][col+1].split('=')[1]) == len(data)
    expected = [x+y for x, y in zip(high, low, strict=True)]
    for scale in (365, 365.25):
        risk = [sum(y*scale >= i*step for _, y in data) for i in range(len(high))]
        assert risk == expected
    print(accession, 'all', len(event), sum(event), 'response known', len(data),
          'censored/events', counts, 'at risk', risk)
