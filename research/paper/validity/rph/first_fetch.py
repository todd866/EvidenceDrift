"""Same query as intent_fetch, with public timing and lead name fields."""
from pathlib import Path
import sys
import intent_fetch

if __name__=='__main__':
    intent_fetch.PARAMS['fields']='NCTId,LeadSponsorClass,HasResults,PrimaryOutcomeMeasure,SecondaryOutcomeMeasure,StatusModule,LeadSponsorName,EnrollmentInfo,InterventionType'
    intent_fetch.fetch(Path(sys.argv[1]))
