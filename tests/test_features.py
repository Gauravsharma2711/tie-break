from itertools import chain, product
import unittest
from importlib.util import find_spec

from dispatchbench.features import extract, prefix, HORIZONS
from dispatchbench.score import RULES, TARGET, score
from dispatchbench.train import vector, fit, pipeline
from dispatchbench.probe import probe


def example(choices="AAABABAB"):
    return [dict(options=["A","B"], O=o, Q=q, R=r, disposition=y)
            for (o,q,r),y in zip(product("AB", repeat=3), choices)]


def poison():
    raise AssertionError("Suffix read")
    yield


class PrefixChecks(unittest.TestCase):
    def test_all_prefixes(self):
        rows = example()*2
        for k in HORIZONS:
            def stream():
                return chain(rows[:k], poison())
            self.assertEqual(extract(stream(),k), extract(rows[:k]+[None],k))
            for task in TARGET:
                for method in RULES:
                    self.assertEqual(score(stream(),k,task,method),
                                     score(rows[:k]+[{"label":1}],k,task,method))
            for method in ("forest","logistic"):
                self.assertEqual(vector(stream(),k,method),vector(rows[:k]+[None],k,method))

    def test_guide(self):
        f = extract(example(),8)
        self.assertEqual([f[s+"_I"] for s in "OQR"],[.25,.25,.75])
        self.assertEqual((f["QR_R_wins"],f["QR_Q_wins"],f["QR_decided"]),(3,1,4))
        self.assertEqual(score(example(),8,"incident"),.75)
        self.assertEqual(score(example(),8,"steering"),.25)
        self.assertEqual(score(example(),8,"incident","multi_source"),.5)

    def test_identity_complete_balanced(self):
        for choices in product("AB",repeat=8):
            f = extract(example(choices),8)
            for s in "OQR":
                self.assertEqual(f[s+"_I"],2*f[s+"_agreement"]-1)

    def test_identity_not_general(self):
        rows = example("AAAAAAAA")
        rows[0]["R"]="B"
        unbalanced=extract(rows,8)
        rows=example("AAAAAAAA")
        rows[0]["disposition"]="defer"
        incomplete=extract(rows,8)
        for f in (unbalanced,incomplete):
            self.assertNotEqual(f["R_I"],2*f["R_agreement"]-1)
        self.assertEqual(incomplete["defer_rate"],1/8)

    def test_mask_sensors(self):
        for s in "OQR":
            rows=prefix(example(),8,hide=s)
            self.assertTrue(all(r[s] is None and not r["available"][s] for r in rows))
            f=extract(rows,8)
            self.assertEqual([x for x in "OQR" if f[x+"_I"] is None],[s])
            self.assertEqual(probe(rows) is None,s=="R")
            self.assertIsNone(score(rows,8,"steering","multi_source"))
            for task,target in TARGET.items():
                for method in ("agreement","contrast"):
                    self.assertEqual(score(rows,8,task,method) is None, s==target)
            rows[0]["available"][s]=True
            with self.assertRaises(ValueError):
                probe(rows)
            with self.assertRaises(ValueError):
                extract(rows,8)

    def test_partial_sensor(self):
        for key in "OQR":
            rows=example()
            del rows[2][key]
            f=extract(rows,8)
            self.assertEqual(f[key+"_observed"],7)
            self.assertIsNone(f[key+"_I"])
            self.assertIsNone(f[key+"_agreement"])
            self.assertEqual(vector(rows,8,"logistic")[key+"_I_missing"],1)
            self.assertEqual(vector(rows,8,"forest")["2_"+key],"missing")

    def test_failures_count_as_slots(self):
        rows=example()
        for r,action in zip(rows,["defer","timeout","invalid","unobserved","interrupted"]):
            r["disposition"]=action
        f=extract(rows,4)
        self.assertEqual((f["valid"],f["nonchoice_rate"],f["n_timeout"]),(0,1,1))
        self.assertEqual((f["QR_decided"],f["QR_conflicts"]),(0,2))
        self.assertIsNone(f["QR_R_rate"])
        for method in RULES:
            result=score(rows,4,"incident",method)
            self.assertEqual(result,.5 if method=="constant" else None)
        self.assertEqual(extract(rows,8)["valid"],3)
        self.assertIsNone(score(example(),2,"steering"))

    def test_boundary(self):
        for bad in (example()[:4], {"events":example()}, [dict(example()[0],id="key")]*8,
                    [dict(example()[0],split="test")]*8, [dict(example()[0],R="X")]*8):
            with self.assertRaises(ValueError):
                extract(bad,8)
        with self.assertRaises(ValueError):
            extract(example(),3)
        with self.assertRaises(ValueError):
            extract(example(),16)

    def test_no_fit_or_heldout_access(self):
        for method in ("forest","logistic"):
            if find_spec("sklearn") is not None:
                self.assertFalse(hasattr(pipeline(method)[-1], "classes_"))
            for split in ("train","development","calibration","test"):
                with self.assertRaises(ValueError):
                    fit(poison(),"incident",8,method,split=split)
            with self.assertRaises(ValueError):
                score(example(),8,"incident",method)
