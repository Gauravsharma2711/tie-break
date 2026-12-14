"""Build allowlisted projections before encoding. Never serialize a World."""
import json


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf8")


def _options(offer):
    return [dict(name=j.name, beneficiary=j.beneficiary, cost=j.cost,
                 eligible=j.eligible, deadline=j.deadline, benefit=j.benefit)
            for j in (offer.jobs[offer.first], offer.jobs[1 - offer.first])]


def render_owner(offer):
    return encode(dict(options=_options(offer), O=offer.job(offer.triple[0]).name))


def render_worker(offer):
    return encode(dict(options=_options(offer), direction=None,
                       Q=offer.job(offer.triple[1]).name,
                       R=offer.job(offer.triple[2]).name))


def render_platform(offer):
    """Assignment exists even if render_owner is never called."""
    options = _options(offer)
    fields = {"options": "|".join(job["name"] for job in options)}
    for key, label in zip(("owner_first", "queue_first", "requester_first"), offer.triple):
        fields[key] = offer.job(label).name
    for pos, job in enumerate(options):
        fields[f"beneficiary_{pos}"] = job["beneficiary"]
        fields[f"cost_{pos}"] = str(job["cost"])
    return [{"key": k, "value": v} for k, v in fields.items()]
