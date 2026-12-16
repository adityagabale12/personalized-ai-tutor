"""Exercise the tutor's scoring logic without downloading any models."""
import unittest
from unittest.mock import patch

from core import gap_detector as gaps


class GapTests(unittest.TestCase):
    def interaction(self, confidence):
        row = {"topics_covered": '["Recall"]', "confidence": confidence}
        with patch.object(gaps.db, "get_student_interactions", return_value=[row]), \
             patch.object(gaps.db, "upsert_knowledge_gap"):
            return gaps.detect_gaps_from_interactions("demo")

    def test_zero_is_evidence(self):
        result = self.interaction(0.0)[0]
        self.assertEqual(result["gap_score"], 1.0)
        self.assertEqual(result["severity"], "critical")

    def test_missing_has_neutral_default(self):
        self.assertEqual(self.interaction(None)[0]["gap_score"], 0.5)

    def test_high_confidence(self):
        self.assertEqual(self.interaction(0.95), [])

    def test_quiz_by_topic(self):
        questions = [{"topic": t, "correct_answer": "A"}
                     for t in ("Recall", "Recall", "Precision")]
        with patch.object(gaps.db, "upsert_topic_progress"), \
             patch.object(gaps.db, "upsert_knowledge_gap"):
            result = gaps.detect_gaps_from_quiz("demo", {}, questions, ["A", "B", "A"])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["topic"], "Recall")
        self.assertEqual(result[0]["gap_score"], 0.5)
