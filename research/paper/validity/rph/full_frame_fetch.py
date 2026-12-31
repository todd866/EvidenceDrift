from birth_registry_fetch import fetch
from pathlib import Path
import sys

def main(path):
    import birth_registry_fetch as api
    api.PARAMS=dict(api.PARAMS,**{
        'filter.advanced':'AREA[OverallStatus]COMPLETED AND AREA[DesignAllocation]RANDOMIZED AND AREA[CompletionDate]RANGE[2010-01-01,2022-12-31]',
        'pageSize':100,
        'fields':'NCTId,LeadSponsorClass,StartDate,StudyFirstSubmitDate,CompletionDate,PrimaryOutcomeMeasure,SecondaryOutcomeMeasure,HasResults,ResultsFirstPostDate,DesignAllocation,StudyType,LocationCountry,InterventionType,EnrollmentInfo,OutcomeMeasuresModule'})
    fetch(path)

if __name__=='__main__':
    main(Path(sys.argv[1]))
