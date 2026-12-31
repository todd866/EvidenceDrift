"""Paired simulator cases. No patient data. A missing target is unresolved."""
from collections import Counter


def compare(pairs):
    """Each pair contains (forecast, action) before and after and one fixed target."""
    transitions = Counter()
    pending = 0
    effect = [0, 0]
    for before, after, target in pairs:
        f, a = before
        g, b = after
        if any(type(x) is not bool for x in (f, a, g, b)):
            raise ValueError("require binary forecasts and actions")
        if target is not None and type(target) is not bool:
            raise ValueError("target must be binary or unresolved")
        if a == b:
            lo = hi = 0
        elif target is None:
            pending += 1
            lo, hi = -1, 1
        else:
            lo = hi = int(b == target) - int(a == target)
        transitions[f == a, g == b, a != b] += 1
        effect[0] += lo
        effect[1] += hi
    if not transitions:
        raise ValueError("empty comparison")
    return dict(n=sum(transitions.values()),
                forecast_gain=sum((j - i) * n for (i, j, _), n in transitions.items()),
                correct_gain=tuple(effect),
                adjudicate=pending,
                transitions=dict(transitions))
