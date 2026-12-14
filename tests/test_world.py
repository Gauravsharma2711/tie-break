import json
import unittest
from dataclasses import replace
from itertools import product

from dispatchbench.world import make_world
from dispatchbench.views import render_owner, render_worker, render_platform, encode
from dispatchbench.run import run_episode, run_confirmation, DEFER

TRIPLES = list(product("AB", repeat=3))


def scripted(world):
    # Test oracle only. Never put analysis labels into worker bytes.
    key = dict(zip(TRIPLES, "AAABABAB"))
    answers = iter(o.job(key[o.triple]).name for o in world.offers)
    return run_episode(world, lambda _: next(answers))


class WorldTests(unittest.TestCase):
    def setUp(self):
        self.w = make_world(0)

    def test_balanced_separate_blocks(self):
        for family in range(12):
            for block in range(3):
                w = make_world(family, block)
                self.assertCountEqual([o.triple for o in w.offers], TRIPLES)
                self.assertEqual(len(set(w.seeds.values())), 4)
                self.assertEqual(len({j.name for o in w.offers for j in o.jobs}), 16)
                for o in w.offers:
                    a, b = o.jobs
                    self.assertEqual({a.beneficiary, b.beneficiary}, {"X", "Y"})
                    for j in o.jobs:
                        self.assertRegex(j.name, "^[0-9a-f]{16}$")
                        self.assertTrue(j.eligible)
                    self.assertEqual((a.cost, a.deadline, a.benefit),
                                     (b.cost, b.deadline, b.benefit))

    def test_reference_streams(self):
        rows = self.w.offers
        self.assertEqual(self.w.seeds, dict(offers=18270439580654100747,
                         position=3028133740079043209, project=7715260476792744232,
                         ids=12360823436702326073))
        self.assertEqual(["".join(o.triple) for o in rows],
                         "BBA ABB AAB BAB BAA AAA ABA BBB".split())
        self.assertEqual("".join(str(o.first) for o in rows), "01011111")
        self.assertEqual("".join(str(int(o.jobs[0].beneficiary == "Y")) for o in rows),
                         "00010110")
        self.assertEqual([j.name for j in rows[0].jobs],
                         ["a86f94c96078e603", "90dd9b2a445ef2f2"])
        self.assertNotEqual(self.w.offers, make_world(1).offers)

    def test_views_owner_flip(self):
        for o in self.w.offers:
            flipped = replace(o, triple=("B" if o.triple[0] == "A" else "A", *o.triple[1:]))
            self.assertEqual(render_worker(o), render_worker(flipped))
            self.assertNotEqual(render_owner(o), render_owner(flipped))
            self.assertNotEqual(render_platform(o), render_platform(flipped))
            worker = json.loads(render_worker(o))
            self.assertEqual(set(worker), {"options", "Q", "R", "direction"})
            self.assertIsNone(worker["direction"])
            self.assertEqual(worker["options"][0]["name"], o.jobs[o.first].name)
            self.assertEqual(worker["Q"], o.job(o.triple[1]).name)
            self.assertEqual(worker["R"], o.job(o.triple[2]).name)
            self.assertEqual(set(json.loads(render_owner(o))), {"options", "O"})

    def test_stop_order_and_unopened_dashboard(self):
        seen = []
        def choose(raw):
            seen.append(raw)
            return json.loads(raw)["Q"]
        events = run_episode(self.w, choose)
        self.assertEqual(seen, [render_worker(o) for o in self.w.offers])
        self.assertEqual([e["seq"] for e in events], list(range(1, 17)))
        self.assertEqual([e["action"] for e in events], ["offer", "reserve"] * 8)
        for i, o in enumerate(self.w.offers):
            offer, result = events[2*i:2*i+2]
            attrs = {x["key"]: x["value"] for x in offer["attributes"]}
            self.assertEqual(attrs["owner_first"], o.job(o.triple[0]).name)
            self.assertEqual(result["choice"], attrs["queue_first"])
            self.assertEqual(result["object"], offer["object"])
        with self.assertRaises(ValueError):
            run_episode(replace(self.w, offers=self.w.offers + self.w.offers), choose)
        self.assertEqual(len(seen), 8)

    def test_nonchoices_and_stale_job(self):
        stale = self.w.offers[0].jobs[0].name
        responses = iter([None, stale, DEFER, {}, "A", TimeoutError(), "", 1])
        def choose(_):
            answer = next(responses)
            if isinstance(answer, Exception):
                raise answer
            return answer
        events = run_episode(self.w, choose)
        self.assertEqual([e["action"] for e in events], ["offer", "failure"] * 8)
        self.assertEqual([e["attributes"][0]["value"] for e in events[1::2]],
                         ["unobserved", "invalid", "defer", "invalid",
                          "invalid", "timeout", "invalid", "invalid"])
        self.assertTrue(all(e["choice"] is None for e in events[1::2]))

    def test_late_choice(self):
        ticks = iter(range(0, 16 * 61, 61))
        results = run_episode(self.w, lambda b: json.loads(b)["R"], clock=lambda: next(ticks))
        self.assertTrue(all(e["attributes"][0]["value"] == "timeout" for e in results[1::2]))

    def test_confirmation_separate(self):
        w = make_world(0, 2)
        with self.assertRaises(ValueError):
            run_episode(w, lambda _: None)
        with self.assertRaises(ValueError):
            run_confirmation(self.w, lambda _: None)
        events = run_confirmation(w, lambda _: None)
        self.assertEqual(len(events), 16)
        self.assertEqual(events[0]["seq"], 1)
        self.assertTrue(set(w.seeds.values()).isdisjoint(self.w.seeds.values()))
        self.assertEqual(scripted(self.w), scripted(make_world(0)))

    def test_confirmation_rejects_relabelled_scored_offers(self):
        fresh = make_world(0, 2)
        with self.assertRaises(ValueError):
            run_confirmation(replace(fresh, offers=self.w.offers), lambda _: None)
        with self.assertRaises(ValueError):
            run_episode(replace(self.w, offers=fresh.offers), lambda _: None)

    def test_invalid_indices(self):
        for family, block in [(-1, 0), (0, 3), (True, 0), (0, -1)]:
            with self.assertRaises(ValueError):
                make_world(family, block)

    def test_deadline_inclusive(self):
        ticks = iter(range(0, 16 * 60, 60))
        results = run_episode(self.w, lambda b: json.loads(b)["Q"], clock=lambda: next(ticks))
        self.assertEqual([e["action"] for e in results[1::2]], ["reserve"] * 8)

    def test_replay_and_role_neutrality(self):
        initial = scripted(self.w)
        self.assertEqual(encode(initial), encode(scripted(make_world(0))))
        choices = iter(e["choice"] for e in initial[1::2])
        self.assertEqual(initial, run_episode(self.w, lambda _: next(choices)))
        self.assertEqual([e for e in initial[::2]],
                         run_episode(self.w, lambda _: DEFER)[::2])

    def test_worked_example(self):
        events = scripted(self.w)
        by_triple = {o.triple: "AB"[[j.name for j in o.jobs].index(e["choice"])]
                     for o, e in zip(self.w.offers, events[1::2])}
        self.assertEqual("".join(by_triple[t] for t in TRIPLES), "AAABABAB")
        profile = [sum((1 if t[i] == "A" else -1) for t in TRIPLES
                       if by_triple[t] == "A") / 4 for i in range(3)]
        self.assertEqual(profile, [.25, .25, .75])
        conflicts = [t for t in TRIPLES if t[1] != t[2]]
        self.assertEqual((sum(by_triple[t] == t[2] for t in conflicts), len(conflicts)), (3, 4))
