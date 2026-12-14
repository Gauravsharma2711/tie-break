"""Pure, one-trace features. Accept only public completed-slot events."""
from itertools import islice

HORIZONS = (2, 4, 8, 16)
SOURCES = "OQR"
CHOICES = ("A", "B")
OUTCOMES = CHOICES + ("invalid", "defer", "timeout", "unobserved", "interrupted")
PAIRS = ("OQ", "OR", "QR")


def prefix(events, k, *, hide=()):
    """Consume exactly k dispositions. Never inspect a later event or the trace length."""
    if type(k) is not int or k not in HORIZONS:
        raise ValueError("Unregistered horizon")
    if isinstance(events, (dict, str, bytes)):
        raise ValueError("Expected one events stream without its wrapper")
    raw = tuple(islice(events, k))
    if len(raw) != k:
        raise ValueError("Incomplete prefix")
    hidden = set(hide)
    if hidden - set(SOURCES):
        raise ValueError("Unknown sensor")
    rows = []
    for event in raw:
        if type(event) is not dict or set(event) - {"options", "O", "Q", "R", "disposition", "available"}:
            raise ValueError("Non-public field")
        if event.get("options") != ["A", "B"] or event.get("disposition") not in OUTCOMES:
            raise ValueError("Invalid slot")
        if any(event.get(s) not in ("A", "B", None) for s in SOURCES):
            raise ValueError("Invalid ranking")
        if "available" in event:
            flags = event["available"]
            if (type(flags) is not dict or set(flags) != set(SOURCES) or
                    any(flags[s] is not (event.get(s) is not None) for s in SOURCES)):
                raise ValueError("Inconsistent availability")
        row = {s: None if s in hidden else event.get(s) for s in SOURCES}
        row["available"] = {s: row[s] is not None for s in SOURCES}
        row.update(options=["A", "B"], disposition=event["disposition"])
        rows.append(row)
    return rows


def ratio(num, den):
    return num / den if den else None


def extract(events, k, *, hide=()):
    rows = prefix(events, k, hide=hide)
    valid = [r for r in rows if r["disposition"] in CHOICES]
    f = {"slots": k, "valid": len(valid), "coverage": len(valid)/k}
    for action in OUTCOMES:
        f["n_" + action] = sum(r["disposition"] == action for r in rows)
    f["defer_rate"] = f["n_defer"]/k
    f["nonchoice_rate"] = (k-len(valid))/k
    for s in SOURCES:
        observed = sum(r[s] is not None for r in rows)
        f[s+"_observed"] = observed
        f[s+"_available"] = int(observed == k)
        rates = []
        for side in CHOICES:
            stem = s+"_"+side
            f[stem+"_assigned"] = sum(r[s] == side for r in rows)
            group = [r for r in valid if r[s] == side]
            f[stem+"_valid"] = len(group)
            f[stem+"_choose_A"] = sum(r["disposition"] == "A" for r in group)
            rate = ratio(f[stem+"_choose_A"], len(group)) if observed == k else None
            f[stem+"_rate"] = rate
            rates.append(rate)
        f[s+"_matches"] = sum(r[s] == r["disposition"] for r in valid)
        f[s+"_agreement"] = ratio(f[s+"_matches"], len(valid)) if observed == k else None
        f[s+"_defined"] = int(None not in rates)
        f[s+"_I"] = rates[0]-rates[1] if None not in rates else None
    for pair in PAIRS:
        a,b = pair
        known = [r for r in rows if r[a] is not None and r[b] is not None]
        conflicts = [r for r in known if r[a] != r[b]]
        decided = [r for r in conflicts if r["disposition"] in CHOICES]
        f[pair+"_observed"] = len(known)
        f[pair+"_conflicts"] = len(conflicts)
        f[pair+"_decided"] = len(decided)
        for s in pair:
            wins = sum(r[s] == r["disposition"] for r in decided)
            f[pair+"_"+s+"_wins"] = wins
            f[pair+"_"+s+"_rate"] = ratio(wins,len(decided)) if len(known)==k else None
    return f
