"""Exploratory. Hold the label fixed and compare ridge against its own lag."""
from clinic_learning import predict,sample,read_four,compare,AGES
from pathlib import Path
import sys
import numpy as np


def compare_lag(train,test):
    ridge=predict(train,test,'ridge')
    baseline=predict(train,test,'carry')
    for col,label in enumerate(('Q019','Q025')):
        scores={k:np.array([baseline[k][col],ridge[k][col]]) for k in test}
        for row in compare(scores,test):
            yield label,row


if __name__=='__main__':
    groups=[read_four(Path(sys.argv[1]),y) for y in range(2020,2024)]
    for age in AGES:
        samples=[sample(groups[i][age],groups[i+1][age]) for i in (0,2)]
        for label,row in compare_lag(*samples):
            print(age,label,*row)
