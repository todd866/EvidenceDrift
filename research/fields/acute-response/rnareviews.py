"""Read versioned PMC XML files from a directory, without redistributing texts."""
from hashlib import sha256
from pathlib import Path
from sys import argv
from xml.etree import ElementTree as ET

# https://pmc-oa-opendata.s3.amazonaws.com/PMC{number}.1/PMC{number}.1.xml
sources = [
    ('9604926', 'B59-jpm-12-01605', 'e711d4632fdbdc278ac998bfc3c0ebd04a4255be0b478a70e38fba4402b2db6a'),
    ('11254501', 'bib18', '2231cd90702635b746b962006cbc4c0af5d4df6c529607a0350fa113415ffc2c'),
    ('12877951', 'cpr70119-bib-0061', '497143a89fde2b036bd9a0743ddb7545b5dced931b3b7a635c8a74972c6d6339'),
    ('13820980', 'B66', '8937e46b7ced2e3db14fa86612f90273ddcba59ba703eb2d60c0b8ff61464e1e'),
]
for number, rid, digest in sources:
    data = (Path(argv[1]) / f'PMC{number}.xml').read_bytes()
    assert sha256(data).hexdigest() == digest
    x = ET.fromstring(data)
    ref = x.find(f".//ref[@id='{rid}']")
    assert '10.1080/15384047.2021.1964320' in ''.join(ref.itertext())
    assert any(p.find(f".//xref[@rid='{rid}']") is not None and
               all(k in ''.join(p.itertext()) for k in ['LINC00504', 'TAF15', 'CPEB2'])
               for p in x.findall('.//body//p'))
    if rid == 'B66':
        other = ''.join(x.find(".//ref[@id='B67']").itertext())
        assert all(k in other for k in ['CircDNAJC11', 'MAPK6', '36895010'])
    print(number, rid, 'same source')
