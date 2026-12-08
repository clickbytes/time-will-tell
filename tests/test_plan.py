"""The colour of a node of the plan is computed from its record, and the plan is the same on every run."""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import generate  # noqa: E402


def rec(ident, kind, **fields):
    fields.setdefault("needs", ["data"])
    return {"id": ident, "kind": kind, "fields": fields, "body": "", "path": ident}


class Colours(unittest.TestCase):
    def colour(self, r, others=(), edges=()):
        by_id = {x["id"]: x for x in [r, *others]}
        return generate.plan_class(r, by_id, list(edges))

    def test_a_settled_node_is_done_and_a_dropped_one_is_closed(self):
        self.assertEqual(self.colour(rec("Q-1", "question", status="answered")), "done")
        self.assertEqual(self.colour(rec("T-1", "task", status="done", sort="work")), "done")
        self.assertEqual(self.colour(rec("T-1", "task", status="dropped", sort="work")), "closed")

    def test_an_open_question_with_nothing_before_it_is_next(self):
        self.assertEqual(self.colour(rec("Q-1", "question", status="open")), "next")

    def test_an_unsettled_blocker_makes_a_node_wait_and_a_settled_one_does_not(self):
        q = rec("Q-2", "question", status="open")
        before = rec("Q-1", "question", status="open")
        edge = [("Q-1", "Q-2", "blocks")]
        self.assertEqual(self.colour(q, [before], edge), "wait")
        before["fields"]["status"] = "answered"
        self.assertEqual(self.colour(q, [before], edge), "next")

    def test_a_decision_for_the_author_is_orange_even_when_something_comes_first(self):
        t = rec("T-2", "task", status="open", sort="decide", needs=["author"])
        before = rec("Q-1", "question", status="open")
        self.assertEqual(self.colour(t, [before], [("Q-1", "T-2", "blocks")]), "owner")

    def test_an_open_claim_waits_and_an_assumption_is_done(self):
        self.assertEqual(self.colour(rec("C-1", "claim", status="open")), "wait")
        self.assertEqual(self.colour(rec("C-1", "claim", status="assumed")), "done")
        self.assertEqual(self.colour(rec("C-1", "claim", status="refuted")), "closed")


class TheRepositoryPlan(unittest.TestCase):
    def test_the_plan_is_the_same_on_every_run(self):
        k = generate._by_kind()
        self.assertEqual(generate.plan(k), generate.plan(k))

    def test_every_edge_of_the_plan_names_two_nodes_of_it(self):
        k = generate._by_kind()
        nodes = generate.plan_nodes(k)
        for a, b, _ in generate.plan_edge_list(k):
            if a in nodes or b in nodes:
                self.assertIn(a, nodes, "%s -> %s leaves the plan" % (a, b))
                self.assertIn(b, nodes, "%s -> %s leaves the plan" % (a, b))


if __name__ == "__main__":
    unittest.main()
