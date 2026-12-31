"""Verify the cited reference identity and endpoint phrases against archived versions."""
import hashlib
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET
from citation_context import locate

def checked(path, digest):
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest, path
    return data

def main(root):
    xml = checked(root/'aic/PMC13493768.xml','22e84edd16b534bb5499132d2a588efb33c7ad46dacf8dea1ff02f05fba5070c')
    tree=ET.fromstring(xml)
    ref=tree.find(".//ref[@id='CR44']")
    assert ref.findtext(".//pub-id[@pub-id-type='pmid']")=='40875536'
    assert ref.findtext(".//pub-id[@pub-id-type='doi']").lower()=='10.4088/jcp.24m15634'
    hits=[n for n,k,s in locate(xml,40875536) if k=='linked' and
          'faster time to remission than an active control group [44]' in s]
    assert hits==[38],hits
    for file,digest,phrases in [
        ('aidme.pdf','5bb6fda8d60f71a7198a4455968bf35cb6eca94e472f58b3f59e62bf98c6a3c4',
         ['time to remission','this analysis was replaced with an analysis of slope',
          '1.26 points','0.37 points per week']),
        ('aidsap.pdf','2d409d9309cd9c5291f25e173a3a430bcb06a7ba2def42f2149e3fd3e9f67f5d',
         ['Date of first MADRS/QIDS-SR16 assessment showing remission'])]:
        pdf=checked(root/file,digest)
        text=' '.join(subprocess.check_output(['pdftotext','-layout','-','-'],input=pdf).decode().split())
        for phrase in phrases:
            assert phrase in text,phrase
    print('Verified PMID 40875536, CR44, paragraph',hits,'and preprint and plan anchors')

if __name__=='__main__':
    main(Path(sys.argv[1]))
