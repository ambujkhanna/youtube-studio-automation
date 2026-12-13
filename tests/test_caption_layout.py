import os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","pipeline"))
from caption_layout import caption_chunks,caption_lines,caption_font_size,long_form_ass_styles


class CaptionLayoutTests(unittest.TestCase):
    def test_long_phrase_wraps_inside_two_lines(self):
        words=["THE","APPLICATION","CAN"]
        rows=caption_lines(words,max_chars=18)
        self.assertLessEqual(len(rows),2)
        self.assertEqual([w for row in rows for w in row],words)
        self.assertTrue(all(len(" ".join(row))<=18 for row in rows))

    def test_chunks_preserve_word_order_and_fit_safe_width(self):
        timed=[("THE",0.0,.2),("APPLICATION",.2,.6),("CAN",.6,.8),
               ("ASSEMBLE",.8,1.1),("CONTEXT",1.1,1.4),("SAFELY",1.4,1.7)]
        chunks=caption_chunks(timed,max_words=3,max_chars=18,max_lines=2)
        self.assertEqual([w[0] for chunk in chunks for w in chunk],[w[0] for w in timed])
        self.assertTrue(all(len(chunk)<=3 for chunk in chunks))
        self.assertTrue(all(len(caption_lines([w[0] for w in chunk],18))<=2 for chunk in chunks))

    def test_short_captions_are_large_and_long_tokens_shrink(self):
        self.assertGreaterEqual(caption_font_size(["RAG","WORKS"]),104)
        self.assertEqual(caption_font_size(["RAG","WORKS"]),108)
        self.assertGreater(caption_font_size(["RAG","WORKS"]),
                           caption_font_size(["ARCHITECTURE","CONFIGURATION"]))

    def test_long_form_ass_style_uses_widescreen_font_and_safe_margins(self):
        shorts = "Style: Cap,M PLUS U Bold,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,7,3,2,64,64,300,1"
        result = long_form_ass_styles([shorts, "Style: Who,M PLUS U SemiBold,40"])
        fields = result[0].split(",")
        self.assertEqual(fields[2], "58")
        self.assertEqual(fields[16:18], ["3", "2"])
        self.assertEqual(fields[19:22], ["40", "800", "24"])
        self.assertIn("Poppins", fields[1])
        self.assertEqual(result[1], "Style: Who,M PLUS U SemiBold,40")

    def test_default_caption_groups_are_three_words_max(self):
        timed=[("THE",0,.2),("MODEL",.2,.4),("USES",.4,.6),("CONTEXT",.6,.9)]
        chunks=caption_chunks(timed)
        self.assertEqual([len(chunk) for chunk in chunks],[3,1])


if __name__=="__main__": unittest.main()
