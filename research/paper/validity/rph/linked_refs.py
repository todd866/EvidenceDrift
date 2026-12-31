import intent_fetch
from pathlib import Path
import sys

if __name__=='__main__':
    intent_fetch.PARAMS['fields']='NCTId,ReferencesModule,BriefTitle,PrimaryOutcomeMeasure,SecondaryOutcomeMeasure,OrgStudyId'
    intent_fetch.fetch(Path(sys.argv[1]))
