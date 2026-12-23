import copy, json, os, sys, unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","pipeline"))
import storyboard_runtime
class StoryboardRuntimeTests(unittest.TestCase):
 def test_channel_episode_state_files_are_valid_json(self):
  root=os.path.join(os.path.dirname(__file__),"..")
  for rel in ("custom/state.json","episodes/state.json"):
   with self.subTest(path=rel):
    with open(os.path.join(root,rel),encoding="utf-8") as f: json.load(f)
 @classmethod
 def setUpClass(cls):
  path=os.path.join(os.path.dirname(__file__),"..","storyboards","rag-architecture.json")
  with open(path,encoding="utf-8") as f: cls.data=json.load(f)
 def test_rag_sidecar_validates(self): self.assertEqual(storyboard_runtime.validate(self.data),[])
 def test_unknown_endpoint_rejected(self):
  d=copy.deepcopy(self.data); d["connectors"][0]["to"]="missing"
  self.assertTrue(any("unknown connector endpoint" in e for e in storyboard_runtime.validate(d)))
 def test_hide_actions_validate_object_and_connector_targets(self):
  d=copy.deepcopy(self.data)
  d["actions"].append({"id":"hide_test","line_id":"L08","cue":"query","type":"hide_object","target":"source_docs","order":99})
  d["actions"].append({"id":"hide_link_test","line_id":"L08","cue":"query","type":"hide_connector","target":"c1","order":100})
  self.assertEqual(storyboard_runtime.validate(d),[])
  d["actions"][-1]["target"]="missing"
  self.assertTrue(any("unknown connector target" in e for e in storyboard_runtime.validate(d)))
 def test_duplicate_object_rejected(self):
  d=copy.deepcopy(self.data); d["objects"].append(copy.deepcopy(d["objects"][0]))
  self.assertTrue(any("duplicate object id" in e for e in storyboard_runtime.validate(d)))
 def test_geometry_bounds_rejected(self):
  d=copy.deepcopy(self.data); d["objects"][0]["position"]["x"]=self.data["canvas"]["virtual_width"]
  self.assertTrue(any("outside normalized canvas" in e for e in storyboard_runtime.validate(d)))
 def test_missing_action_target_rejected(self):
  d=copy.deepcopy(self.data); d["actions"][0]["target"]="missing"
  self.assertTrue(any("unknown object target" in e for e in storyboard_runtime.validate(d)))
 def test_action_line_ids_and_orders_are_valid(self):
  self.assertTrue(all(a["line_id"].startswith("L") and a["order"] > 0 for a in self.data["actions"]))
  self.assertEqual(len({a["id"] for a in self.data["actions"]}),len(self.data["actions"]))
 def test_duplicate_or_non_increasing_action_order_is_rejected(self):
  d=copy.deepcopy(self.data)
  target=next(a for a in d["actions"] if a["line_id"]=="L08" and a["id"]=="a08")
  target["order"]=1
  self.assertTrue(any("action order must be unique and increasing" in e for e in storyboard_runtime.validate(d)))
 def test_connector_anchors_touch_node_edges_not_centres(self):
  start,end=storyboard_runtime.connector_anchors((0,0,100,60),(200,0,80,40))
  self.assertEqual(start,(50,0))
  self.assertEqual(end,(160,0))
 def test_rag_nodes_fit_inside_lanes_without_overlapping(self):
  lanes={x["id"]:x["position"] for x in self.data["lanes"]}
  for obj in self.data["objects"]:
   p=obj["position"]; lane=lanes[obj["lane"]]
   self.assertGreaterEqual(p["x"],lane["x"])
   self.assertGreaterEqual(p["y"],lane["y"])
   self.assertLessEqual(p["x"]+p["width"],lane["x"]+lane["width"])
   self.assertLessEqual(p["y"]+p["height"],lane["y"]+lane["height"])
  for i,a in enumerate(self.data["objects"]):
   for b in self.data["objects"][i+1:]:
    if a["lane"] != b["lane"]: continue
    p,q=a["position"],b["position"]
    overlap_x=max(p["x"],q["x"]) < min(p["x"]+p["width"],q["x"]+q["width"])
    overlap_y=max(p["y"],q["y"]) < min(p["y"]+p["height"],q["y"]+q["height"])
    self.assertFalse(overlap_x and overlap_y, f"{a['id']} overlaps {b['id']}")
 def test_rag_layout_uses_two_rows_per_stage_and_keeps_cards_separated(self):
  by_id={o["id"]:o["position"] for o in self.data["objects"]}
  self.assertEqual(self.data["canvas"]["layout"],"two-column-staged")
  self.assertNotIn("rerank",{o["id"] for o in self.data["objects"]})
  optional=next(c for c in self.data["connectors"] if c["id"]=="c7")
  self.assertEqual(optional["to"],"context")
  self.assertEqual(optional["label"],"optional rerank")
  for left,right in (("source_docs","extract_chunk"),("doc_embed","vector_index"),
                     ("user_query","query_embed"),("retriever","context")):
   self.assertEqual(by_id[left]["y"],by_id[right]["y"])
  self.assertNotEqual(by_id["app_boundary"]["y"],by_id["llm"]["y"])
 def test_rag_uses_narration_timed_visual_actions_not_static_stage_cards(self):
  script_path=os.path.join(os.path.dirname(__file__),"..","scripts","what-is-rag.txt")
  with open(script_path,encoding="utf-8") as f: script=f.read().split("---",1)[1]
  dialogue=[line.split(": ",1)[1] for line in script.splitlines() if line.startswith(("DAD: ","TEEN: "))]
  self.assertNotIn("visual_stages",self.data)
  self.assertFalse(any(a["type"].startswith("hide_") for a in self.data["actions"]))
  self.assertEqual(self.data["canvas"]["continuity"],"persistent-horizontal-pan")
  self.assertEqual([a["payload"]["x"] for a in self.data["actions"] if a["type"]=="pan_view"],[0.0,1.8])
  self.assertTrue(all(o["position"]["x"]+o["position"]["width"]<=self.data["canvas"]["virtual_width"] for o in self.data["objects"]))
  self.assertTrue(any(a["type"]=="highlight_object" for a in self.data["actions"]))
  for action in self.data["actions"]:
   i=int(action["line_id"][1:])-1
   self.assertIn(action["cue"].lower(),dialogue[i].lower())
  self.assertTrue(all(a["type"] in ("reveal_object","reveal_connector","hide_object","hide_connector","highlight_object","highlight_connector","send_packet","update_label","show_note","pan_view") for a in self.data["actions"]))
 def test_staged_arrows_terminate_at_card_edges(self):
  start,end=storyboard_runtime.stage_connector_anchors((0,0),(200,0),100,80)
  self.assertEqual(start,(50,0))
  self.assertEqual(end,(150,0))
 def test_narration_note_appears_only_after_its_cue_and_persists(self):
  events=[(4.0,"Retrieve evidence"),(12.0,"Build context")]
  self.assertIsNone(storyboard_runtime.active_note(events,3.9))
  self.assertEqual(storyboard_runtime.active_note(events,4.0),"Retrieve evidence")
  self.assertEqual(storyboard_runtime.active_note(events,11.9),"Retrieve evidence")
  self.assertEqual(storyboard_runtime.active_note(events,12.0),"Build context")
 def test_rag_has_narration_synced_explanation_notes(self):
  notes=[a for a in self.data["actions"] if a["type"]=="show_note"]
  self.assertGreaterEqual(len(notes),6)
  self.assertTrue(all(a["payload"]["text"] and a["cue"] for a in notes))
 def test_active_visual_stage_advances_only_after_its_cue(self):
  times=[4.0,16.0,26.0,43.0]
  self.assertIsNone(storyboard_runtime.active_visual_stage(times,3.9))
  self.assertEqual(storyboard_runtime.active_visual_stage(times,4.0),0)
  self.assertEqual(storyboard_runtime.active_visual_stage(times,25.9),1)
  self.assertEqual(storyboard_runtime.active_visual_stage(times,26.0),2)
 def test_rag_storyboard_has_opening_overview_before_first_cue(self):
  self.assertEqual(self.data["opening_label"],"ONE CONNECTED RAG PIPELINE")
  self.assertNotIn("intro",self.data)
  self.assertTrue(all(a["line_id"] != "L01" for a in self.data["actions"]))
  self.assertEqual(self.data["actions"][0]["line_id"],"L04")
 def test_pan_view_actions_validate_virtual_canvas_bounds(self):
  d=copy.deepcopy(self.data); d["actions"].append({"id":"bad_pan","line_id":"L08","cue":"query","type":"pan_view","payload":{"x":99},"order":999})
  self.assertTrue(any("pan_view x is outside" in e for e in storyboard_runtime.validate(d)))
 def test_progressive_drawing_starts_empty_and_finishes(self):
  self.assertEqual(storyboard_runtime.reveal_progress(-0.1,.6),0.0)
  self.assertEqual(storyboard_runtime.reveal_progress(0,.6),0.0)
  self.assertAlmostEqual(storyboard_runtime.reveal_progress(.3,.6),.5)
  self.assertEqual(storyboard_runtime.reveal_progress(.7,.6),1.0)
 def test_typewriter_reveals_a_label_in_order(self):
  self.assertEqual(storyboard_runtime.typewriter_text("RETRIEVER",0,.6),"")
  self.assertEqual(storyboard_runtime.typewriter_text("RETRIEVER",.3,.6),"RETR")
  self.assertEqual(storyboard_runtime.typewriter_text("RETRIEVER",.6,.6),"RETRIEVER")
 def test_packet_position_expires_after_flight(self):
  self.assertEqual(storyboard_runtime.packet_position((0,0),(100,50),0.6),(50.0,25.0))
  self.assertEqual(storyboard_runtime.packet_position((0,0),(100,50),1.2),(100.0,50.0))
  self.assertIsNone(storyboard_runtime.packet_position((0,0),(100,50),1.21))
 def test_packet_trail_has_a_visible_directional_tail(self):
  tail,head=storyboard_runtime.packet_trail((0,0),(160,80),.8,1.6,.24)
  self.assertEqual(head,(80.0,40.0))
  self.assertAlmostEqual(tail[0],56.0)
  self.assertAlmostEqual(tail[1],28.0)
  self.assertIsNone(storyboard_runtime.packet_trail((0,0),(160,80),1.7,1.6,.24))
 def test_episode_number_prefix_is_removed_before_matching_sidecar(self):
  from unittest.mock import patch
  episode={"id":"ep014-s-what-is-rag","slug":"ep014-s-what-is-rag"}
  with patch.dict(os.environ, {"STORYBOARD":""}, clear=False):
   self.assertEqual(storyboard_runtime.load_for_episode(episode)["storyboard_id"],"aination-rag-architecture-v1")
 def test_rag_sidecar_is_not_auto_selected_for_other_rag_case_studies(self):
  episode={"id":"s-what-is-rag-evidence","slug":"what-is-rag-evidence","title":"RAG in Practice: Answer From a Travel Policy"}
  from unittest.mock import patch
  with patch.dict(os.environ, {"STORYBOARD":""}, clear=False):
   self.assertIsNone(storyboard_runtime.load_for_episode(episode))
 def test_load_for_episode_is_independent_of_working_directory(self):
  import tempfile
  from unittest.mock import patch
  from contextlib import chdir
  episode={"id":"s-what-is-rag","slug":"what-is-rag"}
  with tempfile.TemporaryDirectory() as other_dir:
   with patch.dict(os.environ, {"STORYBOARD":""}, clear=False):
    with chdir(other_dir):
     self.assertEqual(storyboard_runtime.load_for_episode(episode)["storyboard_id"],"aination-rag-architecture-v1")

 def test_online_view_keeps_shared_vector_index_and_retriever_in_same_viewport(self):
  viewport=self.data["canvas"]["viewport_width"]
  pan=next(a["payload"]["x"] for a in self.data["actions"] if a["id"]=="pan_to_retrieval")
  objects={o["id"]:o for o in self.data["objects"]}
  self.assertEqual(viewport,3.6)
  self.assertEqual(pan,0.0)
  for oid in ("vector_index","user_query","query_embed","retriever"):
   p=objects[oid]["position"]
   self.assertGreaterEqual(p["x"],pan)
   self.assertLessEqual(p["x"]+p["width"],pan+viewport)

 def test_generation_view_keeps_question_context_and_answer_path_visible(self):
  viewport=self.data["canvas"]["viewport_width"]
  pan=next(a["payload"]["x"] for a in self.data["actions"] if a["id"]=="pan_to_generation")
  objects={o["id"]:o for o in self.data["objects"]}
  self.assertEqual(pan,1.8)
  for oid in ("user_query","context","app_boundary","llm","answer"):
   p=objects[oid]["position"]
   self.assertGreaterEqual(p["x"],pan)
   self.assertLessEqual(p["x"]+p["width"],pan+viewport)

 def test_rag_overview_reveals_shared_index_before_detail_steps(self):
  opening=[a for a in self.data["actions"] if a["line_id"]=="L02"]
  revealed={a.get("target") for a in opening if a["type"]=="reveal_object"}
  self.assertTrue({"source_docs","vector_index","retriever"}.issubset(revealed))
  self.assertTrue(any(a["type"]=="reveal_connector" and a.get("target")=="c4" for a in opening))
  self.assertTrue(all(a["cue"]=="retrieves" for a in opening))

 def test_board_explanation_suppresses_animated_cta(self):
  case_study=[{"board":{"type":"case_study"}}]
  regular=[{"board":{"type":"steps"}}]
  self.assertTrue(storyboard_runtime.board_owns_teaching_area(self.data, []))
  self.assertTrue(storyboard_runtime.board_owns_teaching_area(None, case_study))
  self.assertFalse(storyboard_runtime.board_owns_teaching_area(None, regular))
  self.assertFalse(storyboard_runtime.board_owns_teaching_area(None, []))

if __name__=="__main__": unittest.main()
