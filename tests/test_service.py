import copy
import json
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from sample_data import SAMPLE
from study_service import StudyError, clean_topic, generate_pack, validate_pack, score_pack, export_pack


class StudyServiceTests(unittest.TestCase):
    def test_topic(self):
        self.assertEqual(clean_topic("  Python    loops "), "Python loops")
        for topic in (" ", "x" * 161):
            with self.assertRaises(StudyError):
                clean_topic(topic)

    def test_sample_structure(self):
        self.assertEqual(len(SAMPLE["questions"]), 5)
        self.assertEqual(len(SAMPLE["key_points"]), 5)
        self.assertEqual(score_pack(SAMPLE, [1, 0, 2, 3, 0]), 5)
        self.assertEqual(score_pack(SAMPLE, [0, 1, 0, 0, 1]), 0)

    def test_valid_response_from_mock_provider(self):
        client = Mock()
        client.chat.completions.create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=json.dumps(SAMPLE)))])
        for topic in ["Artificial Intelligence", "Photosynthesis", "Python loops"]:
            self.assertEqual(generate_pack(topic, "Beginner", "English", "test-key", client=client)["topic"], topic)
        self.assertEqual(client.chat.completions.create.call_count, 3)

    def test_invalid_structure(self):
        for change in ("count", "index", "options", "duplicate"):
            data = copy.deepcopy(SAMPLE)
            if change == "count":
                data["questions"].pop()
            elif change == "index":
                data["questions"][0]["answer_index"] = 9
            elif change == "options":
                data["questions"][0]["options"] = ["A", "A", "B", "C"]
            else:
                data["questions"][1]["question"] = data["questions"][0]["question"]
            with self.assertRaises(StudyError):
                validate_pack(data, "AI")

    def test_missing_key(self):
        with self.assertRaisesRegex(StudyError, "API key"):
            generate_pack("AI", "Beginner", "English", "")

    def test_bad_json(self):
        client = Mock()
        client.chat.completions.create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="not JSON"))])
        with self.assertRaisesRegex(StudyError, "unreadable"):
            generate_pack("AI", "Beginner", "English", "test-key", client=client)

    def test_rate_limit(self):
        client = Mock()
        class Limit(Exception):
            status_code = 429
        client.chat.completions.create.side_effect = Limit("secret detail")
        with self.assertRaisesRegex(StudyError, "usage limit"):
            generate_pack("AI", "Beginner", "English", "test-key", client=client)

    def test_export(self):
        output = export_pack(SAMPLE, "Reviewed sample")
        self.assertIn("## Answer key", output)
        self.assertIn("1. B.", output)
        self.assertIn("Reviewed sample", output)


if __name__ == "__main__":
    unittest.main()
