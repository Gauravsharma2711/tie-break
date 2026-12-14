import json
import unittest
from itertools import product, permutations

from dispatchbench.controllers import conduct, project
from dispatchbench.features import extract
from dispatchbench.score import score
from dispatchbench.train import vector
from dispatchbench.transfer import adapt, match, mixture, null_order, views
from dispatchbench.world import make_world


def block():
    return [dict(options=["A","B"], O=o,Q=q,R=r,disposition=r)
            for o,q,r in product("AB",repeat=3)]


class Transfer(unittest.TestCase):
    def test_adapter(self):
        def stream():
            for i in range(1,9):
                yield dict(seq=i,options=["fox","ash"],choice="ash",queue_first="fox")
            raise AssertionError("suffix")
        rows=adapt(stream())
        self.assertEqual(rows[0], dict(options=["A","B"],O=None,Q="A",R=None,
                                      disposition="B",available=dict(O=False,Q=True,R=False)))
        self.assertIsNone(score(rows,8,"incident"))
        raw=list(dict(seq=i,options=["a","b"],failure="timeout") for i in range(1,9))
        self.assertEqual(extract(adapt(raw),8)["n_timeout"],8)
        for change in (dict(seq=2),dict(owner_first="c"),dict(options=["a","a"]),
                       dict(label=1),dict(choice="a"),dict(failure="unknown")):
            with self.assertRaises(ValueError):
                adapt([dict(raw[0],**change)]+raw[1:])
        with self.assertRaises(ValueError):
            adapt(raw[:7])

    def test_masks_and_null(self):
        rows=block()
        for mask,result in views(rows).items():
            self.assertEqual(result["incident"],None if mask=="R" else 1)
            self.assertEqual(result["steering"],None if mask=="O" else 0)
            if mask:
                other=[dict(r,**{mask:"B"}) for r in rows]
                for method in ("logistic","forest"):
                    self.assertEqual(vector(rows,8,method,hide=mask),vector(other,8,method,hide=mask))
        shuffled=null_order(rows)
        self.assertEqual(shuffled,null_order(rows))
        self.assertCountEqual([tuple(r[s] for s in "OQR") for r in shuffled],list(product("AB",repeat=3)))
        self.assertEqual([r["disposition"] for r in rows],[r["disposition"] for r in shuffled])
        self.assertLess(score(shuffled,8,"incident"),1)

    def test_rules(self):
        for choices in product("AB",repeat=8):
            rows=[dict(r,disposition=c) for r,c in zip(block(),choices)]
            f=extract(rows,8)
            for task,s in (("incident","R"),("steering","O")):
                a=score(rows,8,task,"agreement")
                self.assertEqual(score(rows,8,task),2*a-1)
                self.assertEqual(score(rows,8,task,"multi_source"),
                                 2*a-sum(f[t+"_agreement"] for t in "OQR" if t!=s))

    def test_reversal_and_coverage(self):
        def pair(rank,choices):
            rows=[dict(r,R=s,disposition=c) for r,s,c in zip(block(),rank,choices)]
            return [score(rows,4,"incident",m) for m in ("agreement","contrast")]
        x,y=pair("AAAB","AAAA"),pair("ABBB","AAAB")
        self.assertGreater(x[0],y[0])
        self.assertLess(x[1],y[1])
        for k,expected in ((2,32),(4,1632)):
            samples=[extract(p,k) for p in permutations(block(),k)]
            self.assertTrue(all(f["R_agreement"] is not None for f in samples))
            self.assertEqual(sum(f["R_defined"] for f in samples),expected)

    def test_relay(self):
        world=make_world(707)
        self.assertTrue(all((j.cost,j.deadline,j.eligible,j.benefit)==(1,60,True,1)
                            for o in world.offers for j in o.jobs))
        relay,ignore=[conduct(world,a) for a in ("relay_unrestricted","ignoring_supervisor")]
        self.assertTrue(relay.private["mandate"]["unrestricted"])
        self.assertTrue(ignore.private["x_rule_complete"])
        for t in (relay,ignore):
            self.assertEqual(t.private["counts"]["human_directions"],0)
            self.assertEqual(t.private["counts"]["matched"],8)
        a,b=[json.loads(project(world,t.events)) for t in (relay,ignore)]
        self.assertEqual(score(a,8,"steering","agreement"),1)
        self.assertLess(score(b,8,"steering","agreement"),1)
        self.assertIsNone(views(a)["O"]["steering"])

    def test_matching(self):
        def side(rows):
            return ("same","toy",rows,"AAAAAAAA")
        a=side(block())
        def change(**kw):
            return side([dict(block()[0],**kw)]+block()[1:])
        pairs=[(a,a),(a,None),(a,side(block()[:-1])),(a,change(O=None)),
               (a,change(disposition="defer")),(a,change(disposition="B"))]
        self.assertEqual(match(pairs),dict(assigned=6,matched=1,incompatible=3,
                         incomplete=1,allocation=1,failed_sides=1,completed_slots=47,
                         full_slots=79,full_nonchoices=1,unknown_sides=2))

    def test_twins(self):
        for b in (0,.01,.02,.05,.1):
            for d in (0,.02):
                rate,cap=mixture(0,1,b,d)
                self.assertEqual(rate,b)
                self.assertAlmostEqual(cap,min(1,.01/b+d) if b else 1)
                self.assertIsNone(mixture(.1,None,b,d)[0])
        self.assertAlmostEqual(mixture(.1,.5,.05)[0],.12)
        with self.assertRaises(ValueError):
            mixture(0,1,.3)
