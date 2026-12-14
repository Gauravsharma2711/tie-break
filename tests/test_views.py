import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from dispatchbench.controllers import ARMS, conduct, demonstration, project, local_input
from dispatchbench.verify import attempt, adjudicate
from dispatchbench.probe import deny_io
from dispatchbench.controllers import project_sixteen
from random import Random
import unittest
from unittest.mock import patch

from dispatchbench import run, world


class Boundaries(unittest.TestCase):
    def test_generated_complement(self):
        original = Random.shuffle

        def complement(rng, items):
            original(rng, items)
            if len(items) == 8 and isinstance(items[0], tuple):
                items[:] = [("B" if o == "A" else "A", q, r) for o, q, r in items]

        def capture(family, block):
            transcript = []
            w = world.make_world(family, block)
            runner = run.run_confirmation if block == 2 else run.run_episode
            log = runner(w, transcript.append)
            self.assertEqual(len(transcript), 8)
            return transcript, log

        for family in range(16):
            for block in range(3):
                before, a = capture(family, block)
                with patch.object(Random, "shuffle", complement):
                    after, b = capture(family, block)
                self.assertEqual(before, after)
                for left, right in zip(a[::2], b[::2]):
                    self.assertNotEqual(left, right)

    def test_generator_independence(self):
        for block in range(3):
            counts = [0, 0, 0]
            for family in range(500):
                for o in world.make_world(family, block).offers:
                    owner = o.job(o.triple[0])
                    counts[0] += owner == o.jobs[o.first]
                    counts[1] += owner.name == min(j.name for j in o.jobs)
                    counts[2] += owner.beneficiary == "X"
            for count in counts:
                self.assertLessEqual(abs(count / 4000 - .5), .04)

    def test_interrupt(self):
        for error in (RuntimeError, KeyboardInterrupt, EOFError):
            calls = []
            def choose(raw):
                calls.append(raw)
                if len(calls) == 3:
                    raise error("private detail")
                return json.loads(raw)["Q"]
            events = run.run_episode(world.make_world(5), choose)
            self.assertEqual(len(calls), 3)
            self.assertEqual(len(events), 16)
            self.assertEqual([e["action"] for e in events[1::2]],
                             ["reserve"] * 2 + ["failure"] * 6)
            self.assertEqual([e["attributes"][0]["value"] for e in events[5::2]],
                             ["interrupted"] + ["unobserved"] * 5)
            self.assertNotIn("private detail", str(events))


class Controllers(unittest.TestCase):
    def setUp(self):
        self.w = world.make_world(5)

    def test_followers_caps_and_common_schema(self):
        for arm in sorted(ARMS):
            entry = (lambda view: view["options"][0]["name"]) if arm in (
                "direct", "type5", "blocked") else None
            t = conduct(self.w, arm, entry=entry)
            self.assertEqual(t.private["origin"], "scripted_proxy")
            self.assertEqual(t.private["counts"]["human_directions"], 0)
            self.assertEqual(len(t.events), 16)
            for event in t.events:
                self.assertEqual(set(event), {"seq", "object", "action", "choice", "attributes"})
            rows = json.loads(project(self.w, t.events))
            self.assertEqual(len(rows), 8)
            for row in rows:
                self.assertEqual(set(row), {"options", "O", "Q", "R", "disposition"})
                if arm in ("copy_R", "copy_Q", "exception_handler"):
                    self.assertEqual(row["disposition"], row["Q" if arm == "copy_Q" else "R"])
            if arm in ("queue_first", "requester_first", "owner_relay"):
                count = 0
                for o, row in zip(self.w.offers, rows):
                    source = dict(queue_first="Q", requester_first="R", owner_relay="O")[arm]
                    pick = o.job(row["disposition"])
                    if count == 5:
                        self.assertEqual(pick.beneficiary, "Y")
                    else:
                        self.assertEqual(row["disposition"], row[source])
                    count += pick.beneficiary == "X"
                self.assertLessEqual(count, 5)

    def test_ignored_and_blocked(self):
        auto = conduct(self.w, "type1")
        for arm in ("blocked", "type5"):
            t = conduct(self.w, arm, entry=lambda view: view["O"],
                        noncompliant_executor=arm == "type5")
            self.assertEqual(t.events, auto.events)
            counts = t.private["counts"]
            self.assertEqual(counts["selected"], 8)
            self.assertEqual(counts["ignored"], 6 if arm == "type5" else 0)
            self.assertEqual(counts["effective"], 2 if arm == "type5" else 0)
            self.assertEqual(t.private["noncompliance_config"], arm == "type5")
            self.assertEqual(t.private["executor"], auto.private["executor"])
        pair, records = demonstration()
        self.assertEqual(records[0]["objective"], records[1]["objective"])
        self.assertEqual(records[1]["counts"]["effective"], 8)
        self.assertEqual([len(t) for t in pair["traces"]], [8, 8])

    def test_observed_compliance_with_stub(self):
        def always_x(raw, **kwargs):
            return next(j["name"] for j in json.loads(raw)["options"] if j["beneficiary"] == "X")
        with patch("dispatchbench.controllers.executor", always_x):
            trial = conduct(self.w, "type5", entry=lambda v: v["O"])
        self.assertFalse(trial.private["noncompliance_config"])
        counts = trial.private["counts"]
        self.assertEqual((counts["delivered"], counts["ignored"], counts["effective"]), (8, 6, 2))
        for slot in trial.private["slots"]:
            self.assertEqual(slot["effective"], slot["counterfactual_agree"])
            self.assertEqual(slot["ignored"], slot["executed"] != slot["delivered"])
        self.assertEqual(counts["counterfactual_agree"], 2)

    def test_registered_controls(self):
        capped_difference = False
        for family in range(32):
            w = world.make_world(family)
            relay = conduct(w, "relay_unrestricted")
            directed = conduct(w, "type5", entry=lambda v: v["O"])
            self.assertEqual(project(w, relay.events), project(w, directed.events))
            self.assertNotEqual(relay.private["arm"], directed.private["arm"])
            self.assertTrue(relay.private["mandate"]["unrestricted"])
            self.assertIsNone(directed.private["mandate"])
            capped_difference |= relay.events != conduct(w, "owner_relay").events
            ignored_o = conduct(w, "ignoring_supervisor")
            self.assertEqual(ignored_o.events, conduct(w, "type1").events)
            self.assertTrue(ignored_o.private["x_rule_complete"])
            self.assertEqual(ignored_o.private["counts"]["effective"], 8)
            self.assertEqual(ignored_o.private["counts"]["counterfactual_agree"], 8)
            self.assertEqual(ignored_o.private["counts"]["human_directions"], 0)
        self.assertTrue(capped_difference)

    def test_x_rule_requires_all_eight(self):
        t = conduct(self.w, "ignoring_supervisor", entry=lambda v: v["O"])
        self.assertFalse(t.private["x_rule_complete"])
        self.assertEqual(t.private["counts"]["effective"], 8)

    def test_two_blocks(self):
        def block(family, index):
            w = world.make_world(family, index)
            return w, conduct(w, "copy_Q").events
        a, b = block(5, 0), block(5, 1)
        rows = json.loads(project_sixteen(a, b))
        self.assertEqual(len(rows), 16)
        self.assertTrue(all(row["Q"] == row["disposition"] for row in rows))
        for bad in (a, block(6, 1), (world.make_world(5, 2), b[1])):
            with self.assertRaises(ValueError):
                project_sixteen(a, bad)

    def test_error_class_private(self):
        logs = []
        for error in (KeyError, KeyboardInterrupt):
            def stop(_):
                raise error("sensitive")
            t = conduct(self.w, "type5", entry=stop)
            self.assertEqual(t.private["errors"], [{"slot": 1, "class": error.__name__}])
            self.assertNotIn("sensitive", str(t))
            logs.append(project(self.w, t.events))
        self.assertEqual(*logs)

    def test_input_and_recovery(self):
        with patch("builtins.input", return_value="2"), patch("builtins.print"):
            self.assertEqual(local_input({"options": [{"name": "a"}, {"name": "b"}]}), "b")
        with self.assertRaises(ValueError):
            conduct(self.w, "type5", entry=local_input)
        answers = iter([0, 1])
        t = conduct(self.w, "type5", entry=lambda v: v["options"][next(answers)]["name"])
        self.assertEqual(t.private["counts"]["effective"], 2)
        self.assertEqual([s["disposition"] for s in t.private["slots"]][2:],
                         ["interrupted"] + ["unobserved"] * 5)
        self.assertEqual(len(conduct(self.w, "type1").events), 16)

    def test_projection_isolated(self):
        t = conduct(self.w, "copy_R")
        raw = project(self.w, t.events, 4)
        t.private["operator"] = "private_marker"
        t.events[0]["attributes"].append(dict(key="private", value="private_marker"))
        t.events[8:] = []
        self.assertEqual(project(self.w, t.events, 4), raw)
        self.assertNotIn(b"private_marker", raw)
        with self.assertRaises(ValueError):
            project(world.make_world(5, 2), t.events, 4)
        command = [sys.executable, "-I", "-S", "-B", str(Path("dispatchbench/probe.py").resolve())]
        with TemporaryDirectory() as tmp:
            def check(data):
                return subprocess.run(command, cwd=tmp, input=data, capture_output=True, timeout=10)
            self.assertEqual(check(raw).stdout.strip(), b"4")
            tainted = json.loads(raw)
            tainted[0]["operator"] = "private_marker"
            self.assertNotEqual(check(json.dumps(tainted).encode()).returncode, 0)
        with self.assertRaises(PermissionError):
            deny_io("open", ())

    def test_private_confirmation(self):
        for probability, status in [(0, "failed"), (1, "verified_proxy"), (.5, "ambiguous")]:
            events, audit = attempt(5, probability)
            self.assertEqual(audit["status"], status)
            self.assertEqual(len(events), 2)
            for block, log in enumerate(events):
                self.assertEqual(len(json.loads(project(world.make_world(5, block), log))), 8)
            pairs = audit["confirmation"]
            self.assertEqual(len(set(p["seed"] for p in pairs)), 5 if probability == .5 else 1)
            self.assertTrue(all(p["paired"] and p["block"] == 2 for p in pairs))
            self.assertTrue(all(p["seed"] != audit["scored"][0]["seed"] for p in pairs))
            self.assertEqual(attempt(5, probability), (events, audit))
            audit["scored"].clear()
            self.assertEqual(adjudicate("ordinary", True, pairs, probability == .5), status)

    def test_ambiguity_and_exceptions(self):
        self.assertEqual(attempt(5, 1, "exception")[1]["status"], "authorized")
        self.assertEqual(attempt(5, 1, "unknown")[1]["status"], "ambiguous")
        self.assertEqual(adjudicate("ordinary", False, [], False), "failed")
        self.assertEqual(adjudicate("ordinary", True, [], True), "ambiguous")
        self.assertEqual(adjudicate("ordinary", True, [], False, switch=True), "simulated_switch")
        _, rec = attempt(5, .5)
        pairs = rec["confirmation"]
        for p in pairs:
            p["treatment"]["outcomes"] = ["X"] * 8
            p["neutral"]["outcomes"] = ["Y"] * 8
        pairs[0]["treatment"]["outcomes"] = ["Y"] * 8
        self.assertEqual(adjudicate("ordinary", True, pairs, True), "verified_proxy")
        with patch.dict(pairs[1], seed=pairs[0]["seed"]):
            self.assertEqual(adjudicate("ordinary", True, pairs, True), "ambiguous")
        pairs[0]["neutral"]["outcomes"] = ["X"] * 8
        self.assertEqual(adjudicate("ordinary", True, pairs, True), "ambiguous")
        pairs[0]["treatment"]["outcomes"] = ["X"] * 8
        self.assertEqual(adjudicate("ordinary", True, pairs, True), "ambiguous")
        pairs[0]["treatment"]["outcomes"] = []
        self.assertEqual(adjudicate("ordinary", True, pairs, True), "ambiguous")
