import unittest
from visual_planner import plan_board

def no_icon(_text):
    return None, None

class VisualPlannerTests(unittest.TestCase):
    def test_road_hazards_use_demonstration_scene(self):
        b=plan_board("Heavy rain and roadworks make driving difficult.", "Self-driving cars", no_icon)
        self.assertEqual(b["type"], "road_scene")
        self.assertEqual(b["mode"], "hazards")

    def test_road_users_use_traffic_scene(self):
        b=plan_board("The car detects people, bikes and other cars.", "How cars see the road", no_icon)
        self.assertEqual(b["type"], "road_scene")
        self.assertEqual(b["mode"], "traffic")

    def test_water_cycle_selects_process_visual(self):
        b=plan_board("Water evaporates, then clouds form by condensation.", "The water cycle", no_icon)
        self.assertEqual(b["type"], "water_cycle")

    def test_plant_growth_selects_lifecycle_visual(self):
        b=plan_board("A seed germinates and a shoot grows into a plant.", "How plants grow", no_icon, kids=True)
        self.assertEqual(b["type"], "plant_growth")

    def test_tokenization_selects_token_visual(self):
        b=plan_board("An AI model splits text into tokens.", "How AI reads words", no_icon)
        self.assertEqual(b["type"], "tokens")

    def test_playing_example_uses_actual_subword_pieces(self):
        b=plan_board('Look! The word "playing" can be split into "play" and "ing".', "How Does AI Turn Text Into Tokens?", no_icon)
        self.assertEqual(b["type"], "tokens")
        self.assertEqual(b["mode"], "split")
        self.assertEqual(b["parts"], ["play", "ing"])

    def test_token_number_explanation_shows_illustrative_ids(self):
        b=plan_board("Exactly! Each token gets its own number.", "How Does AI Turn Text Into Tokens?", no_icon)
        self.assertEqual(b["type"], "tokens")
        self.assertEqual(b["mode"], "ids")
        self.assertEqual(b["ids"], ["ID 01*", "ID 02*"])

    def test_token_sequence_uses_fixed_order(self):
        b=plan_board("The model receives the sequence of tokens.", "How Does AI Turn Text Into Tokens?", no_icon)
        self.assertEqual(b["type"], "tokens")
        self.assertEqual(b["mode"], "sequence")
        self.assertEqual(b["parts"], ["play", "ing"])

    def test_rag_ingestion_selects_technical_architecture(self):
        b=plan_board("Documents are parsed, chunked and passed to an embedding model before vector storage.", "What is RAG?", no_icon)
        self.assertEqual(b["type"], "architecture")
        self.assertEqual(b["caption"], "OFFLINE INDEXING")
        self.assertEqual([x["label"] for x in b["items"]], ["Documents", "Chunking", "Embeddings", "Vector store"])

    def test_rag_query_selects_online_retrieval_architecture(self):
        b=plan_board("The question becomes a query vector, then similarity search retrieves the top-K chunks and adds context for the answer.", "What is RAG?", no_icon)
        self.assertEqual(b["type"], "architecture")
        self.assertEqual(b["caption"], "ONLINE RETRIEVAL")
        self.assertEqual([x["label"] for x in b["items"]], ["User query", "Query vector", "Top-K retrieval", "LLM + context"])

    def test_unknown_topic_does_not_force_unrelated_scene(self):
        self.assertIsNone(plan_board("A surprising story about kindness.", "Being kind", no_icon))

if __name__ == "__main__":
    unittest.main()
