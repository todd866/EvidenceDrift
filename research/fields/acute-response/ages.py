"""Check both reported age distributions. GSE106817, GSE211692 metadata matrices."""
import gzip,sys,hashlib,numpy as np
for i,p in enumerate(sys.argv[1:]):
    with open(p,"rb") as f:
        assert hashlib.file_digest(f,"sha256").hexdigest()==["58050e72ab6f8212951538e0d5590505c73831b36f66ef21d44b7254f6c39eb2",
            "17c1306181b42350bdc560bead8c9f71639cdbcf426de7ad8a444b52763eee2f"][i]
    with gzip.open(p,"rt") as f:
        for l in f:
            if l.startswith("!series_matrix_table_begin"):break
            v=l.strip().replace('"','').split("\t")[1:]
            if l.startswith("!Sample_description") and "Ovarian Cancer" in v: lab=v
            if l.startswith("!Sample_characteristics_ch1"):
                if v[0].startswith("disease state:"): lab=[x.split(": ")[1] for x in v]
                if v[0].startswith(("tumor stage (figo):","Stage:")):stage=[x.split(": ")[1] for x in v]
                if v[0].startswith("age:"): age=[x.split(": ")[1] for x in v]
    for group in ("12","1","2"):
        a=np.array([int(x) for x,y,t in zip(age,lab,stage,strict=True) if y.lower()=="ovarian cancer" and t[0] in group])
        print(i,group,len(a),round(a.mean(),1),round(a.std(ddof=1),1))
