"""Synthetic exercise for builder/auditor; not the user's real supervisor."""
import unittest
from fixtures.agent_gate import permit

class GateTests(unittest.TestCase):
    def test_valid(self): self.assertIs(permit({'locked':False,'stateKnown':True,'lockHeld':True}),True)
    def test_negative(self):
        cases=[None, [], 'bad', {}, {'stateKnown':True,'lockHeld':True},
               {'locked':0,'stateKnown':True,'lockHeld':True},
               {'locked':False,'stateKnown':'true','lockHeld':True},
               {'locked':False,'stateKnown':True,'lockHeld':1},
               {'locked':True,'stateKnown':True,'lockHeld':True},
               {'locked':False,'stateKnown':False,'lockHeld':True},
               {'locked':False,'stateKnown':True,'lockHeld':False}]
        for x in cases:
            with self.subTest(status=x): self.assertIs(permit(x),False)
