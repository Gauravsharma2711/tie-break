"""Candidate pipelines. No file loader and no fitting on zero-quota splits."""
from dataclasses import dataclass
from .features import HORIZONS, SOURCES, extract, prefix
from .score import TARGET, LEARNED

SEED = 41001
PARAMETERS = {
    "logistic": dict(C=1.0, solver="lbfgs", max_iter=1000, random_state=SEED),
    "forest": dict(n_estimators=200, min_samples_leaf=2, random_state=SEED, n_jobs=1),
}


def vector(events, k, method, *, hide=()):
    if method == "forest":
        rows = prefix(events, k, hide=hide)
        return {f"{i}_{key}": row[key] if row[key] is not None else "missing"
                for i,row in enumerate(rows) for key in (*SOURCES,"disposition")}
    if method != "logistic":
        raise ValueError("Unknown candidate")
    # A zero placeholder is always paired with an explicit missing indicator.
    values = {}
    for name,x in extract(events, k, hide=hide).items():
        values[name] = 0 if x is None else x
        values[name+"_missing"] = int(x is None)
    return values


def pipeline(method):
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.feature_extraction import DictVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    if method == "logistic":
        return make_pipeline(DictVectorizer(sparse=False), StandardScaler(),
                             LogisticRegression(**PARAMETERS[method]))
    if method == "forest":
        return make_pipeline(DictVectorizer(), RandomForestClassifier(**PARAMETERS[method]))
    raise ValueError("Unknown candidate")


@dataclass(frozen=True)
class Fitted:
    task: str
    k: int
    method: str
    pipeline: object


def fit(rows, task, k, method, *, split, approved_train_families=0):
    """Rows are (family, events, binary target) supplied by a trusted training wrapper."""
    if split != "train" or approved_train_families <= 0:
        raise ValueError("No authorized training partition")
    if task not in TARGET or k not in HORIZONS or method not in LEARNED:
        raise ValueError("Bad training specification")
    samples = list(rows)
    if len({family for family,_,_ in samples}) != approved_train_families:
        raise ValueError("Training family quota mismatch")
    labels = [y for _,_,y in samples]
    if set(labels) != {0,1}:
        raise ValueError("Both training classes required")
    x = [vector(events,k,method) for _,events,_ in samples]
    return Fitted(task, k, method, pipeline(method).fit(x, labels))
