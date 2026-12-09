import copy, json, os, sys, unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","pipeline"))
import storyboard_runtime
class StoryboardRuntimeTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  path=os.path.join(os.path.dirname(__file__),"..","storyboards","rag-architecture.json")
  with open(path,encoding="utf-8") as f: cls.data=json.load(f)
 def test_rag_sidecar_validates(self): self.assertEqual(storyboard_runtime.validate(self.data),[])
 def test_unknown_endpoint_rejected(self):
  d=copy.deepcopy(self.data); d["connectors"][0]["to"]="missing"
  self.assertTrue(any("unknown connector endpoint" in e for e in storyboard_runtime.validate(d)))
 def test_duplicate_object_rejected(self):
  d=copy.deepcopy(self.data); d["objects"].append(copy.deepcopy(d["objects"][0]))
  self.assertTrue(any("duplicate object id" in e for e in storyboard_runtime.validate(d)))
 def test_geometry_bounds_rejected(self):
  d=copy.deepcopy(self.data); d["objects"][0]["position"]["x"]=.95
  self.assertTrue(any("outside normalized canvas" in e for e in storyboard_runtime.validate(d)))
 def test_missing_action_target_rejected(self):
  d=copy.deepcopy(self.data); d["actions"][0]["target"]="missing"
  self.assertTrue(any("unknown object target" in e for e in storyboard_runtime.validate(d)))
 def test_action_line_ids_and_orders_are_valid(self):
  self.assertTrue(all(a["line_id"].startswith("L") and a["order"] > 0 for a in self.data["actions"]))
  self.assertEqual(len({a["id"] for a in self.data["actions"]}),len(self.data["actions"]))
if __name__=="__main__": unittest.main()
