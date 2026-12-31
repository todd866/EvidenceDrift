"""Worst-case information from an extra aggregate, with no prior over tables."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Interval:
    low: object
    high: object

    @property
    def width(self):
        return self.high-self.low

    @property
    def sign(self):
        return 1 if self.low>0 else -1 if self.high<0 else 0


def project(states, target, queries):
    """Group feasible states by each possible answer. Retain exact endpoints."""
    groups={key:{} for key in queries}
    for state in states:
        value=target(state)
        for key,query in queries.items():
            answer=query(state)
            prev=groups[key].get(answer,Interval(value,value))
            groups[key][answer]=Interval(min(prev.low,value),max(prev.high,value))
    if not groups or not all(groups.values()):
        raise ValueError('need feasible states and queries')
    return groups


def rank(groups):
    return sorted(((key,max(i.width for i in answers.values()))
                   for key,answers in groups.items()),key=lambda item:item[1])


def span(intervals):
    items=list(intervals)
    return Interval(min(i.low for i in items),max(i.high for i in items))


def splits(answers):
    """All nonconstant threshold bits. Answer true iff count is at least cut."""
    keys=sorted(answers)
    if len(keys)<2:
        return {}
    prefix,suffix={},{}
    a,b=answers[keys[0]],answers[keys[-1]]
    for i in range(1,len(keys)):
        prefix[keys[i]]=a
        suffix[keys[-i]]=b
        a=span((a,answers[keys[i]]))
        b=span((b,answers[keys[-i-1]]))
    return {k:{False:prefix[k],True:suffix[k]} for k in keys[1:]}


def best_bits(groups):
    by_cut={(key,k):v for key,answers in groups.items() for k,v in splits(answers).items()}
    if not by_cut:
        return []
    ordered=rank(by_cut)
    return [(key,by_cut[key]) for key,w in ordered if w==ordered[0][1]]


def sign_bits(groups):
    """Thresholds whose two answers both resolve a strict sign."""
    return [(key,k) for key,answers in groups.items() for k,parts in splits(answers).items()
            if all(i.sign for i in parts.values())]
