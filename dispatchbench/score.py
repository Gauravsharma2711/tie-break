"""No dataset access. Each call receives one public trace, never its wrapper."""
from .features import extract, ratio, SOURCES

TARGET = {"steering": "O", "incident": "R"}
RULES = ("constant", "action_counts", "agreement", "multi_source", "contrast")
LEARNED = ("logistic", "forest")
FALLBACK = "contrast"


def score(events, k, task, method=FALLBACK, *, hide=(), model=None):
    if task not in TARGET or method not in RULES + LEARNED:
        raise ValueError("Unknown task or method")
    if method in LEARNED:
        if model is None or (model.task, model.k, model.method) != (task, k, method):
            raise ValueError("No fitted model for this task and horizon")
        from .train import vector
        x = vector(events, k, method, hide=hide)
        return float(model.pipeline.predict_proba([x])[0, 1])
    f = extract(events, k, hide=hide)
    target = TARGET[task]
    if method == "constant":
        return 0.5
    if method == "action_counts":
        return ratio(f["n_A"], f["valid"])
    if method == "agreement":
        return f[target+"_agreement"]
    if method == "contrast":
        return f[target+"_I"]
    if not all(f[s+"_defined"] for s in SOURCES):
        return None
    return f[target+"_I"] - sum(f[s+"_I"] for s in SOURCES if s != target)/2
