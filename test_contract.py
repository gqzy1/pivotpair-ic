"""Exercise synthetic model responses offline. The host double does not emulate GenVM."""
import json
import sys
import unittest

from types import ModuleType, SimpleNamespace



class Return:
    def __init__(self, result):
        self.calldata = result


def consensus(leader, validator):
    proposed = leader()
    assert validator(Return(proposed))
    assert not validator(Return("null"))
    assert not validator(ValueError())
    return proposed


host = ModuleType("genlayer")
host.gl = SimpleNamespace(
    Contract=object,
    public=SimpleNamespace(view=lambda f: f, write=lambda f: f),
    vm=SimpleNamespace(UserError=ValueError, Return=Return, run_nondet_unsafe=consensus),
    nondet=SimpleNamespace(),
    message=SimpleNamespace(sender_address=SimpleNamespace()),
)
host.TreeMap = dict
host.u32 = int
sys.modules["genlayer"] = host
import contract as c




ALICE = "0x" + "1" * 40
BOB = "0x" + "2" * 40


def actor(address):
    host.gl.message.sender_address.as_hex = address


def answer(**data):
    host.gl.nondet.exec_prompt = lambda *args, **kwargs: data


class Protocol(unittest.TestCase):
    def setUp(self):
        actor(ALICE)
        self.app = c.PivotPair()
        for attr in ("archive", "players", "seen", "heads"):
            setattr(self.app, attr, {})

    def row(self, number=1):
        return json.loads(self.app.inspect(number))

    def test_validator_rejects_different_facts(self):
        old = host.gl.vm.run_nondet_unsafe
        try:
            def disagree(leader, verify):
                self.assertFalse(verify(Return('"other"')))
                return leader()
            host.gl.vm.run_nondet_unsafe = disagree
            answer(v="fact")
            self.assertEqual(c.decide("", lambda r: r["v"]), "fact")
        finally:
            host.gl.vm.run_nondet_unsafe = old

    frame = "The trophy cannot fit in the case because it is too _."

    def submit(self, x, y, first="large", second="small"):
        answer(one=x, two=y)
        self.app.curate(self.frame, first, second, "trophy", "case")

    def test_balanced_link(self):
        self.submit("A", "B")
        self.submit("A", "B", "big", "tiny")
        self.submit("B", "A", "narrow", "wide")
        self.assertEqual(self.row(3)["partner"], 2)
        self.assertEqual(self.row(2)["partner"], 3)
        self.assertEqual(self.row(1)["state"], "QUEUED")
        self.submit("B", "A", "short", "tall")
        self.assertEqual(self.row(1)["partner"], 4)

    def test_no_contrast(self):
        self.submit("both", "B")
        self.submit("A", "A", "big", "huge")
        self.assertEqual(self.row()["state"], "AMBIGUOUS")
        self.assertEqual(self.row(2)["state"], "INVARIANT")

    def test_reverse_duplicate(self):
        self.submit("A", "B")
        with self.assertRaises(ValueError):
            self.submit("B", "A", "small", "large")
