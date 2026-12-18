import json, tempfile, unittest
from pathlib import Path
from cyberrange_commons.engine import load_scenario, run_scenario

SAMPLE={"id":"demo-01","title":"Suspicious login burst","level":"beginner",
"learning_objectives":["Identify repeated authentication failures"],
"events":[{"event_id":4625,"source_ip":"192.0.2.7"}],
"questions":[{"id":"q1","prompt":"Which source generated failures?","accepted":["192.0.2.7"],"points":2}]}

class EngineTests(unittest.TestCase):
    def test_score(self): self.assertEqual(run_scenario(SAMPLE,{"q1":["192.0.2.7"]})["score"],2)
    def test_empty_answer(self): self.assertEqual(run_scenario(SAMPLE)["score"],0)
    def test_load(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"scenario.json"; p.write_text(json.dumps(SAMPLE),encoding="utf-8")
            self.assertEqual(load_scenario(p)["id"],"demo-01")
    def test_reject_command(self):
        bad=dict(SAMPLE); bad["events"]=[{"command":"not allowed"}]
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"bad.json"; p.write_text(json.dumps(bad),encoding="utf-8")
            with self.assertRaises(ValueError): load_scenario(p)

if __name__=="__main__": unittest.main()
