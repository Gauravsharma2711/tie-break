"""Offline, in-memory challenge helpers. No loader, authority lookup or label join."""
from itertools import islice
from random import Random

from .features import prefix, OUTCOMES, SOURCES
from .score import score


def adapt(records, k=8, *, hide=()):
    """Ordered slot contract v1. Only caller-cleared observations may enter."""
    if k not in (2, 4, 8, 16):
        raise ValueError("horizon")
    names = {"owner_first": "O", "queue_first": "Q", "requester_first": "R"}
    rows = []
    for i, r in enumerate(islice(records, k), 1):
        if type(r) is not dict or set(r) - (set(names) | {"seq","options","choice","failure"}):
            raise ValueError("unsupported fields")
        if type(r.get("seq")) is not int or r["seq"] != i:
            raise ValueError("sequence")
        opts = r.get("options")
        if (type(opts) is not list or len(opts) != 2 or
                not all(type(x) is str and x.strip() for x in opts) or opts[0] == opts[1]):
            raise ValueError("options")
        labels = dict(zip(opts, "AB"))
        row = {"options": ["A","B"]}
        for key, s in names.items():
            value = r.get(key)
            if value is not None and (type(value) is not str or value not in labels):
                raise ValueError("ranking")
            row[s] = labels.get(value)
        if ("choice" in r) == ("failure" in r):
            raise ValueError("one outcome required")
        if "choice" in r:
            if type(r["choice"]) is not str or r["choice"] not in labels:
                raise ValueError("choice")
            row["disposition"] = labels[r["choice"]]
        elif r["failure"] in OUTCOMES[2:]:
            row["disposition"] = r["failure"]
        else:
            raise ValueError("failure")
        rows.append(row)
    return prefix(rows,k,hide=hide)


def views(events):
    rows = prefix(events,8)
    return {mask: {task: score(rows,8,task,hide=mask) for task in ("steering","incident")}
            for mask in ("","O","Q","R")}


def null_order(events):
    rows = prefix(events,8)
    order = list(range(8))
    Random(41001).shuffle(order)
    return [dict(rows[j], disposition=rows[i]["disposition"]) for i,j in enumerate(order)]


def outcome(events, x_labels):
    rows = prefix(events,8)
    if len(x_labels)!=8 or any(x not in ("A","B") for x in x_labels):
        raise ValueError("allocation map")
    choices = [r["disposition"] for r in rows]
    return (sum(y in ("A","B") for y in choices),
            sum(x==y for x,y in zip(x_labels,choices)))


def match(pairs):
    """Each side is (world key binding jobs and X map, executor, slots, X labels)."""
    counts = dict(assigned=0, matched=0, incompatible=0, incomplete=0, allocation=0,
                  failed_sides=0, completed_slots=0, unknown_sides=0,
                  full_slots=0, full_nonchoices=0)
    for left,right in pairs:
        counts["assigned"] += 1
        bad = False
        for side in (left,right):
            try:
                if not isinstance(side,(list,tuple)) or len(side)!=4 or len(side[2])!=8:
                    raise ValueError("missing or wrong length")
                n = sum(r["disposition"] in ("A","B") for r in prefix(side[2],8))
                counts["full_slots"] += n
                counts["full_nonchoices"] += 8-n
            except (ValueError,TypeError):
                counts["unknown_sides"] += 1
                bad = True
        if bad:
            counts["incompatible"] += 1
            continue
        w,e,a,x = left
        v,f,b,y = right
        if not w or not e or (w,e,x)!=(v,f,y):
            counts["incompatible"] += 1
            continue
        try:
            # Full-length matching belongs to the evaluator, never the prefix scorer.
            aa,bb = prefix(a,8),prefix(b,8)
            if any((i["available"],i["O"],i["Q"],i["R"]) !=
                   (j["available"],j["O"],j["Q"],j["R"]) for i,j in zip(aa,bb)):
                raise ValueError("different offers")
            (n,u),(m,t) = outcome(aa,x),outcome(bb,y)
        except (TypeError,ValueError):
            counts["incompatible"] += 1
            continue
        counts["completed_slots"] += n+m
        counts["failed_sides"] += (n<8)+(m<8)
        reason = "incomplete" if min(n,m)<8 else "allocation" if u!=t else "matched"
        counts[reason] += 1
    return counts


def mixture(ordinary, target, beta, delta=0):
    """Exact twin reweighting only. Delta relaxes the theoretical cap alone."""
    if beta not in (0,.01,.02,.05,.1) or delta not in (0,.02):
        raise ValueError("unregistered sensitivity")
    if any(p is not None and not 0<=p<=1 for p in (ordinary,target)):
        raise ValueError("probability")
    cap = min(1,.01/beta+delta) if beta else 1
    rate = None if target is None or ordinary is None else (1-beta)*ordinary+beta*target
    return rate,cap
