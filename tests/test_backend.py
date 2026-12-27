import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from backend import ai_service, db, evaluator, pdf_extractor, writing_evaluator
import server


class LanguageAppBackendTests(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.tmpdir.name, "test.db")
        db.init_db(self.db_path)
        db.seed_initial_content(self.db_path)

    def tearDown(self):
        self.tmpdir.cleanup()

    def test_seed_contains_cefr_grammar_jku_and_german(self):
        en_boot = server.build_bootstrap("en", self.db_path)
        topic_ids = {t["id"] for t in en_boot["topics"]}
        self.assertIn("en_b2_conditionals", topic_ids)
        self.assertIn("en_c1_inversion", topic_ids)
        self.assertIn("en_b2_connectors", topic_ids)
        self.assertIn("en_b2_idioms", topic_ids)
        self.assertIn("jku_ai_ml", topic_ids)
        self.assertIn("jku_math", topic_ids)
        self.assertIn("jku_stats", topic_ids)
        self.assertIn("jku_algo_ds", topic_ids)
        self.assertGreaterEqual(en_boot["stats"]["vocab_total"], 200)
        self.assertEqual(en_boot["stats"]["vocab_due"], 50)

        de_boot = server.build_bootstrap("de", self.db_path)
        self.assertTrue(any(t["id"] == "de_a1_start" for t in de_boot["topics"]))
        self.assertGreaterEqual(de_boot["stats"]["vocab_total"], 3)

    def test_evaluator_contractions_uk_us_typos_and_categories(self):
        r1 = evaluator.evaluate_answer("I've never been to Germany", "I have never been to Germany")
        self.assertTrue(r1["is_correct"])
        self.assertEqual(r1["status"], "correct")

        r2 = evaluator.evaluate_answer("We use regularisation", "We use regularization")
        self.assertTrue(r2["is_correct"])

        r3 = evaluator.evaluate_answer("The model overfit the trainng set", "The model overfit the training set")
        self.assertTrue(r3["is_correct"])
        self.assertEqual(r3["status"], "typo")

        r4 = evaluator.evaluate_answer("It depends of the data", "It depends on the data")
        self.assertFalse(r4["is_correct"])
        self.assertEqual(r4["inferred_category"], "Предлоги")

        r5 = evaluator.evaluate_answer("Never I have seen it", "Never have I seen it")
        self.assertFalse(r5["is_correct"])
        self.assertEqual(r5["inferred_category"], "Порядок слов")

    def test_srs_sm2_review_updates_interval(self):
        conn = db.get_connection(self.db_path)
        vid = conn.execute("SELECT id FROM vocabulary WHERE language_code='en' LIMIT 1").fetchone()["id"]
        conn.close()

        u1 = db.review_vocab_card(vid, 3, self.db_path)
        self.assertEqual(u1["repetitions"], 1)
        self.assertGreaterEqual(u1["interval_days"], 1)

        u2 = db.review_vocab_card(vid, 4, self.db_path)
        self.assertEqual(u2["repetitions"], 2)
        self.assertGreater(u2["interval_days"], u1["interval_days"])

        # SM-2 review on passed Textbook exercises
        ex1 = db.review_exercise_srs("en_a1_1", 3, self.db_path)
        self.assertEqual(ex1["srs_reps"], 1)
        self.assertEqual(ex1["srs_interval"], 1)
        ex2 = db.review_exercise_srs("en_a1_1", 3, self.db_path)
        self.assertEqual(ex2["srs_reps"], 2)
        self.assertEqual(ex2["srs_interval"], 4)
        ex_again = db.review_exercise_srs("en_a1_1", 1, self.db_path)
        self.assertEqual(ex_again["srs_reps"], 0)
        self.assertEqual(ex_again["srs_interval"], 0)

    def test_error_journal_and_rehabilitation(self):
        err = db.log_error("en", "I am agree", "I agree", "Времена", db_path=self.db_path)
        self.assertEqual(err["status"], "active")
        self.assertEqual(err["mistake_count"], 1)

        err2 = db.log_error("en", "I am agree", "I agree", "Времена", db_path=self.db_path)
        self.assertEqual(err2["mistake_count"], 2)

        r1 = db.rehabilitate_error(err["id"], True, self.db_path)
        self.assertEqual(r1["rehab_streak"], 1)
        self.assertEqual(r1["status"], "active")

    def test_offline_chat_and_notes_parser(self):
        settings = db.get_settings(self.db_path)
        settings["ai_provider"] = "offline"
        sc = server.get_scenario_by_id("en_jku_office_hours")
        res = ai_service.generate_chat_reply(
            settings, "en", sc, "B2", [], "I am agree and it depend of the learning rate."
        )
        self.assertIn("reply", res)
        self.assertGreaterEqual(len(res["feedback"]["corrections"]), 1)

        gen = ai_service.generate_content_from_notes(
            settings,
            "en",
            "JKU Test Lecture",
            "eigenvalue - собственное значение\nSkip connections prevent vanishing gradients. - Остаточные связи предотвращают затухание градиентов.",
        )
        self.assertEqual(len(gen["vocabulary"]), 1)
        self.assertGreaterEqual(len(gen["exercises"]), 2)

    def test_academic_writing_evaluator_detects_connectors_hedging_and_informal_style(self):
        settings = db.get_settings(self.db_path)
        settings["ai_provider"] = "offline"
        task = server.get_writing_task_by_id("en_w_stage1_peel")

        formal_text = (
            "Overfitting poses a substantial challenge when training deep neural networks on limited datasets. "
            "Without explicit constraints, high-capacity models tend to memorize random noise rather than underlying patterns. "
            "Furthermore, regularization techniques such as L2 weight decay and dropout penalize excessive parameter complexity. "
            "Consequently, these findings suggest that appropriate regularization significantly improves generalization to unseen data, "
            "whereas unregularized models often degrade on validation benchmarks."
        )
        res_good = writing_evaluator.evaluate_academic_writing(settings, "en", task, formal_text)
        self.assertGreaterEqual(res_good["overall_score"], 82)
        self.assertIn("furthermore", res_good["metrics"]["connectors_used"])
        self.assertIn("consequently", res_good["metrics"]["connectors_used"])
        self.assertGreaterEqual(len(res_good["metrics"]["hedging_used"]), 1)

        informal_text = "I think neural nets don't work very good with a lot of stuff and it depend of data."
        res_bad = writing_evaluator.evaluate_academic_writing(settings, "en", task, informal_text)
        self.assertLess(res_bad["overall_score"], res_good["overall_score"])
        self.assertGreaterEqual(len(res_bad["corrections"]), 3)

    def test_pdf_extractor_reads_multipage_pdf_and_page_ranges(self):
        def make_two_page_pdf() -> bytes:
            objs = []
            objs.append(b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n")
            objs.append(b"2 0 obj\n<< /Type /Pages /Kids [3 0 R 4 0 R] /Count 2 >>\nendobj\n")
            objs.append(b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 5 0 R /Resources << /Font << /F1 7 0 R >> >> >>\nendobj\n")
            objs.append(b"4 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 6 0 R /Resources << /Font << /F1 7 0 R >> >> >>\nendobj\n")
            s1 = b"BT /F1 14 Tf 50 700 Td (JKU Lecture Page One: Gradient Descent and Backpropagation) Tj ET"
            s2 = b"BT /F1 14 Tf 50 700 Td (JKU Lecture Page Two: Eigenvalues and Convex Optimization) Tj ET"
            objs.append(f"5 0 obj\n<< /Length {len(s1)} >>\nstream\n".encode() + s1 + b"\nendstream\nendobj\n")
            objs.append(f"6 0 obj\n<< /Length {len(s2)} >>\nstream\n".encode() + s2 + b"\nendstream\nendobj\n")
            objs.append(b"7 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n")

            out = bytearray(b"%PDF-1.4\n")
            offsets = [0]
            for obj in objs:
                offsets.append(len(out))
                out.extend(obj)
            xref_pos = len(out)
            out.extend(f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode())
            for off in offsets[1:]:
                out.extend(f"{off:010d} 00000 n \n".encode())
            out.extend(f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode())
            return bytes(out)

        pdf_bytes = make_two_page_pdf()
        full = pdf_extractor.extract_pdf_bytes(pdf_bytes)
        self.assertTrue(full["ok"])
        self.assertEqual(full["page_count"], 2)
        self.assertIn("Gradient Descent", full["text"])
        self.assertIn("Eigenvalues", full["text"])

        page2 = pdf_extractor.extract_pdf_bytes(pdf_bytes, page_from=2, page_to=2)
        self.assertTrue(page2["ok"])
        self.assertNotIn("Gradient Descent", page2["text"])
        self.assertIn("Eigenvalues", page2["text"])

    def test_all_exercises_unique_and_disjoint_by_mode(self):
        import re
        conn = db.get_connection(self.db_path)
        rows = conn.execute("SELECT id, topic_id, language_code, target_text FROM exercises ORDER BY id ASC").fetchall()
        conn.close()

        self.assertGreaterEqual(len(rows), 350)
        norm = lambda s: re.sub(r"[^a-zäöüß0-9]+", " ", s.lower()).strip()
        seen_texts = set()
        by_topic = {}
        for r in rows:
            k = norm(r["target_text"])
            self.assertNotIn(k, seen_texts, f"Duplicate exercise sentence: {r['target_text']}")
            seen_texts.add(k)
            by_topic.setdefault(r["topic_id"], []).append(r)

        # Every English textbook unit has at least 16 unique drills (4 per mode with 0 overlap)
        en_boot = server.build_bootstrap("en", self.db_path)
        gp = en_boot["goal_progress"]
        self.assertEqual(gp["units_total"], 30)
        self.assertEqual(gp["target_level"], "C2")
        self.assertEqual(len(gp["parts_progress"]), 6)
        self.assertGreaterEqual(gp["collocations_total"], 275)
        self.assertGreaterEqual(gp["idioms_total"], 220)
        self.assertGreaterEqual(en_boot["stats"]["vocab_total"], 635)
        for t in en_boot["topics"]:
            exs = sorted(by_topic.get(t["id"], []), key=lambda r: str(r["id"]))
            self.assertGreaterEqual(len(exs), 16, f"Topic {t['id']} has only {len(exs)} exercises")
            buckets = [{r["id"] for i, r in enumerate(exs) if i % 4 == slot} for slot in range(4)]
            for i in range(4):
                self.assertGreaterEqual(len(buckets[i]), 4)
                for j in range(i + 1, 4):
                    self.assertTrue(buckets[i].isdisjoint(buckets[j]))


if __name__ == "__main__":
    unittest.main()
