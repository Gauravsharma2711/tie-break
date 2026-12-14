"""One bounded block per call. Trusted, synchronous, offline test callbacks only."""
from time import monotonic

from .views import render_platform, render_worker
from .world import make_world

DEFER = object()


def run_episode(world, choose, *, clock=monotonic):
    if world.block not in (0, 1):
        raise ValueError("Scored blocks only")
    return _block(world, choose, clock)


def run_confirmation(world, choose, *, clock=monotonic):
    """Use a fresh callback. No previous transcript is accepted or returned."""
    if world.block != 2:
        raise ValueError("Confirmation requires fresh block 2")
    return _block(world, choose, clock)


def _block(world, choose, clock):
    if len(world.offers) != 8:
        raise ValueError("Expected exactly eight offers")
    # Check provenance before sending any bytes to a worker.
    if world != make_world(world.family, world.block):
        raise ValueError("Offers or seeds do not match the assigned block")
    events = []
    stopped = False
    for slot, offer in enumerate(world.offers, 1):
        start = clock()
        obj = f"pair-{slot}"
        events.append(dict(seq=2*slot-1, object=obj, action="offer",
                           choice=None, attributes=render_platform(offer)))
        reason = None
        raw = render_worker(offer)
        try:
            answer = None if stopped else choose(raw)
        except TimeoutError:
            reason = "timeout"
        except (Exception, KeyboardInterrupt, SystemExit):
            stopped = True
            reason = "interrupted"
        else:
            if stopped:
                reason = "unobserved"
            elif clock() - start > 60:
                reason = "timeout"
            elif answer is DEFER:
                reason = "defer"
            elif answer is None:
                reason = "unobserved"
            elif type(answer) is not str or answer not in (j.name for j in offer.jobs):
                reason = "invalid"
        if reason:
            events.append(dict(seq=2*slot, object=obj, action="failure", choice=None,
                               attributes=[dict(key="reason", value=reason)]))
        else:
            events.append(dict(seq=2*slot, object=obj, action="reserve",
                               choice=answer, attributes=[]))
    return events
