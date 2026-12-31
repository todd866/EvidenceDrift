"""Check a published odds ratio against a downstream, explicitly ordered comparison."""
from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Contrast:
    event: str
    intervention: str
    comparator: str
    # point, lower, upper
    odds: tuple[float,float,float]

    def __post_init__(self):
        p,l,h=self.odds
        if (not all((self.event,self.intervention,self.comparator))
            or self.intervention==self.comparator or not 0<l<=p<=h or not isfinite(h)):
            raise ValueError('invalid contrast')

    def oriented(self,other):
        if self.event!=other.event:
            raise ValueError('event mismatch')
        pair=(self.intervention,self.comparator)
        target=(other.intervention,other.comparator)
        if pair==target:
            return self.odds
        if pair!=target[::-1]:
            raise ValueError('arm mismatch')
        p,l,h=self.odds
        return 1/p,1/h,1/l

    def check(self,other):
        expected=self.oriented(other)
        if all(round(a,2)==round(b,2) for a,b in zip(expected,other.odds)):
            return 'compatible'
        if self.odds==other.odds and self.intervention!=other.intervention:
            return 'unchanged_odds_under_reversed_arms'
        return 'review_values'


# Manual abstraction. Arm names canonicalised for this source pair only.
review=Contrast('OHSS','antagonist','long agonist',(.61,.51,.72))
annex=Contrast('OHSS','long agonist','antagonist',(.61,.51,.72))
