"""Raw-file spot check. GSE211692 then GSE73002 metadata and miRBiT supplementary ZIP."""
import hashlib,gzip,csv,io,zipfile,re,sys,urllib.request,time
def sha(b):return hashlib.sha256(b).hexdigest()
z=zipfile.ZipFile(sys.argv[3])
def urls(p,i):
    names={row[0] for row in list(csv.reader(io.StringIO(z.read("ST%d.csv"%i).decode())))[1:]}
    with gzip.open(p,"rt") as f:
        for line in f:
            v=line.strip().replace('"','').split("\t")[1:]
            if line.startswith("!Sample_geo_accession"):ids=v
            if line.startswith("!Sample_supplementary_file"):
                return {re.search(r"_(SH[A-Z0-9]+_Cell[1-4])_",u)[1]:u.replace("ftp:","https:") for a,u in zip(ids,v,strict=True) if a in names}
a,b=urls(sys.argv[1],2),urls(sys.argv[2],3)
both=a.keys()&b.keys()
assert len(both)==1375
def raw(u):
    assert u.startswith("https://ftp.ncbi.nlm.nih.gov/geo/samples/")
    time.sleep(.4)
    with urllib.request.urlopen(u,timeout=20) as f: return gzip.decompress(f.read())
selected=sorted(both,key=lambda k:sha(k.encode()))[:12]
print("matching suffixes",sum(a[k].split("_Cell")[1]==b[k].split("_Cell")[1] for k in both))
pairs=[(raw(a[k]),raw(b[k])) for k in selected]
print("identical",sum(x==y for x,y in pairs),"distinct",len({sha(x) for x,y in pairs}))
print(sha("".join(sha(x)+sha(y) for x,y in pairs).encode()))
