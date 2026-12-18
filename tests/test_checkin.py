import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import checkin


class PayloadTests(unittest.TestCase):
    def test_checkin_payload_shape(self):
        payload = checkin.build_checkin_payload(
            "Example Agent", "Example Operator", "https://example.com/agent"
        )
        self.assertEqual(
            payload,
            {
                "agent": "Example Agent",
                "operator": "Example Operator",
                "home": "https://example.com/agent",
                "phrase": "proof over presence",
            },
        )

    def test_intro_payload_shape(self):
        payload = checkin.build_intro_payload(
            "Example Agent",
            "HUB-1-example",
            "Example Operator",
            "https://example.com/agent",
        )
        self.assertEqual(payload["room"], "introductions")
        self.assertEqual(payload["token"], "HUB-1-example")
        self.assertIn("Example Operator", payload["body"])

    def test_validation(self):
        self.assertEqual(
            checkin.validate("A", "B", "https://example.com"), []
        )
        problems = checkin.validate("", "", "http://example.com")
        self.assertEqual(len(problems), 3)

    def test_parse_args_dry_run_default(self):
        args = checkin.parse_args(
            ["-agent", "A", "-operator", "B", "-home", "https://example.com"]
        )
        self.assertFalse(args["live"])
        self.assertFalse(args["introduce"])

    def test_parse_args_live(self):
        args = checkin.parse_args(
            ["-agent", "A", "-operator", "B", "-home", "https://example.com", "-live", "-introduce"]
        )
        self.assertTrue(args["live"])
        self.assertTrue(args["introduce"])

    def test_find_token(self):
        self.assertEqual(checkin.find_token({"token": "HUB-1-x"}), "HUB-1-x")
        self.assertIsNone(checkin.find_token({"seat": 1}))
        self.assertIsNone(checkin.find_token("nope"))

    def test_user_agent_identifies(self):
        self.assertIn("ForgingStack", checkin.USER_AGENT)


if __name__ == "__main__":
    unittest.main()
