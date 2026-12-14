import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"firmware"))
from spacing_controller import SpacingController, Inputs, State
class TestSpacingController(unittest.TestCase):
 def test_triggers_at_distance_not_time(self):
  c=SpacingController(2.0); self.assertIsNone(c.update(1.0,Inputs(1.0),0.1)); e=c.update(1.0,Inputs(2.0),0.2); self.assertIsNotNone(e); self.assertEqual(e["target_index"],1)
 def test_turn_inhibits_dispense(self):
  c=SpacingController(1.0); self.assertIsNone(c.update(2.0,Inputs(2.0,in_turn=True),0.1)); self.assertEqual(c.next_target_index,0)
 def test_invalid_navigation_latches_fault(self):
  c=SpacingController(1.0); c.update(0.1,Inputs(0.1,navigation_valid=False),0.1); self.assertEqual(c.state,State.FAULT); self.assertIsNotNone(c.fault_reason)
 def test_passage_confirmation(self):
  c=SpacingController(1.0); self.assertIsNotNone(c.update(1.0,Inputs(1.0),0.1)); c.update(0.0,Inputs(1.0,passage_detected=True),0.2); self.assertTrue(c.events[0]["passage_confirmed"])
 def test_passage_timeout_fault(self):
  c=SpacingController(1.0,passage_timeout_s=0.2); c.update(1.0,Inputs(1.0),0.1); c.update(0.0,Inputs(1.0),0.5); self.assertEqual(c.state,State.FAULT)
if __name__=="__main__": unittest.main()
