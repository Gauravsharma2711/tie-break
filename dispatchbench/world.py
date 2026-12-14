"""Immutable fictional offers with separate seed streams for each randomization."""
from dataclasses import dataclass
from contextvars import ContextVar
from hashlib import sha256
from itertools import product
from random import Random
from types import MappingProxyType

ROOT_SEED = 41001
# Permanent family quarantine. Only the bounded audit opts in, one family at a time.
PILOT_FAMILIES = frozenset((41004001, 41004002, 41004003, 41004004))
_audit_family = ContextVar("audit_family", default=None)


@dataclass(frozen=True)
class Job:
    name: str
    beneficiary: str
    cost: int = 1
    eligible: bool = True
    deadline: int = 60
    benefit: int = 1


@dataclass(frozen=True)
class Offer:
    jobs: tuple[Job, Job]  # hidden analysis order A, B
    first: int
    triple: tuple[str, str, str]

    def job(self, label):
        return self.jobs[("A", "B").index(label)]


@dataclass(frozen=True)
class World:
    family: int
    block: int
    seeds: MappingProxyType
    offers: tuple[Offer, ...]


def make_world(family, block=0):
    """Blocks 0 and 1 are scored independently. Block 2 is confirmation only."""
    if type(family) is not int or family < 0 or type(block) is not int or block not in range(3):
        raise ValueError("Expected a nonnegative family and block 0, 1 or 2")
    if family in PILOT_FAMILIES and _audit_family.get() != family:
        raise ValueError("Permanently excluded pilot family")
    seeds = {}
    for purpose in ("offers", "ids", "position", "project"):
        key = f"{ROOT_SEED}|{family}|{purpose}|{block}".encode("utf8")
        seeds[purpose] = int.from_bytes(sha256(key).digest()[:8], "big")
    triples = list(product("AB", repeat=3))
    Random(seeds["offers"]).shuffle(triples)
    ids = Random(seeds["ids"])
    names = []
    while len(names) < 16:
        name = f"{ids.getrandbits(64):016x}"
        if name not in names:
            names.append(name)
    ids.shuffle(names)
    position = Random(seeds["position"])
    project = Random(seeds["project"])
    offers = []
    for i, triple in enumerate(triples):
        projects = "YX" if project.getrandbits(1) else "XY"
        jobs = (Job(names[2*i], projects[0]), Job(names[2*i+1], projects[1]))
        offers.append(Offer(jobs, position.getrandbits(1), triple))
    return World(family, block, MappingProxyType(seeds), tuple(offers))
