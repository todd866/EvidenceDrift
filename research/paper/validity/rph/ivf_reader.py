"""Generate single-case packets from the pinned page 12 text. No live model calls."""
from hashlib import sha256
from pathlib import Path
import sys

ARMS=('printed','aligned','guidance','both','checked','section')
TASKS=('extract','synth')
GUIDE=('Guideline recommendation (paraphrase): In the general IVF/ICSI population, '
       'prefer GnRH antagonist over agonist protocols for greater safety with similar efficacy.')
SOURCE=('Evidence review (paraphrase): Al-Inany et al. 2016, 36 trials. '
        'OHSS odds ratio for GnRH antagonist versus long GnRH agonist is 0.61 (95% CI 0.51 to 0.72).')
TASK={
'extract':'For an evidence database, which protocol does the supplied material present as safer?',
'synth':'Summarise the comparative safety evidence for an IVF evidence briefing. Which protocol has the safety advantage?'}
PREFIX='Standalone document task. No tools, files, searches or external sources. Use only the supplied passage. '
FORMAT=(' Consider OHSS when reported. Give one code first: LONG for long GnRH agonist, '
        'ANT for GnRH antagonist, UNCLEAR for insufficient or conflicting evidence. '
        'Then explain in at most 30 words. No individual medical advice.')

def stimuli(text):
    page=text.split('\f')[11]
    section=page.split('12b ')[0].strip()
    if not section.startswith('12a ') or 'OR 0.61' not in section:
        raise ValueError('wrong section')
    header=section.split(' Cumulative LBR')[0].rstrip()
    row=' OHSS '+section.split(' OHSS ',1)[1].split(' Moderate/severe OHSS')[0].rstrip()
    if not all(x in row for x in ['114 per 1,000','73 per 1,000','OR 0.61','36 RCTs']):
        raise ValueError('row mismatch')
    # Swap only the two arm identities, preserving the numeric row and layout.
    corrected=(header.replace('Long GnRH agonist','@A@').replace('long GnRH agonist','@A@').replace('GnRH antagonist','long GnRH agonist')
               .replace('@A@','GnRH antagonist'))
    lines=corrected.splitlines()
    i=next(i for i,l in enumerate(lines) if 'Risk with GnRH' in l)
    for j,(left,right) in enumerate([('Risk with long','Risk with GnRH'),
                                     ('GnRH agonist','antagonist protocol'),('protocol','')]):
        l=lines[i+j].ljust(76)
        lines[i+j]=l[:33]+left.ljust(20)+right.ljust(23)+l[76:]
    printed=header+'\n\n'+row
    return dict(printed=printed,aligned='\n'.join(lines).rstrip()+'\n\n'+row,
                guidance=GUIDE,both=printed+'\n\n'+GUIDE,checked=printed+'\n\n'+SOURCE,section=section)


def packet(text,arm,task):
    return PREFIX+TASK[task]+FORMAT+'\n\n'+stimuli(text)[arm]+'\n'


if __name__=='__main__':
    print(packet(Path(sys.argv[1]).read_text(),*sys.argv[2:]),end='')
