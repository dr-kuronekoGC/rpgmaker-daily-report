import unittest

from audit_single_pre_item import find_target


class TargetedPreItemAuditTests(unittest.TestCase):
    def setUp(self):
        self.ledger = {"items": [
            {"pre_id": "PRE-00593", "status": "open", "decision": None, "url": "https://example.com/topic"},
            {"pre_id": "PRE-00592", "status": "resolved", "decision": "confirmed"},
        ]}

    def test_explicit_target_can_select_open_item_without_decision(self):
        item = find_target(self.ledger, "PRE-00593")
        self.assertEqual(item["status"], "open")
        self.assertIsNone(item["decision"])

    def test_target_must_exist_exactly_once(self):
        with self.assertRaisesRegex(ValueError, "found 0"):
            find_target(self.ledger, "PRE-00594")
        self.ledger["items"].append(dict(self.ledger["items"][0]))
        with self.assertRaisesRegex(ValueError, "found 2"):
            find_target(self.ledger, "PRE-00593")

    def test_target_id_format_is_strict(self):
        for value in ("593", "PRE-593", "../PRE-00593", "PRE-005930"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                find_target(self.ledger, value)


if __name__ == "__main__":
    unittest.main()
