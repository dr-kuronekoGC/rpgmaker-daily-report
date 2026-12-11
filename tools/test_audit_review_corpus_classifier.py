import unittest

from audit_review_corpus_classifier import reference_context


def item(pre_id, url, title="Example", note="", decision="not_applicable"):
    return {
        "pre_id": pre_id,
        "url": url,
        "title": title,
        "review_note": note,
        "decision": decision,
        "status": "resolved",
    }


class ReferenceContextTests(unittest.TestCase):
    def test_last_comment_redirect_is_not_a_positive_reference(self):
        group, flags, reason = reference_context(item(
            "PRE-00237",
            "https://www.rpg2s.it/forum/index.php?/topic/23613-audio-manager/&do=getLastComment",
            note="Audio Managerはプラグイン素材。プラグインとして扱う。",
        ))
        self.assertEqual(group, "unscored_or_manual")
        self.assertIn("last_comment_redirect", flags)
        self.assertIn("last-comment", reason)

    def test_user_profile_url_is_not_a_positive_reference(self):
        group, flags, reason = reference_context(item(
            "PRE-00429",
            "https://rpgmaker.ru/forum/user/21717-lotadan",
            note="グラフィック素材として扱う。",
        ))
        self.assertEqual(group, "unscored_or_manual")
        self.assertIn("user_profile_url", flags)
        self.assertIn("profile", reason)

    def test_conflicting_historical_reference_is_unscored(self):
        group, flags, reason = reference_context(item(
            "PRE-00014",
            "https://www.deviantart.com/rinober/art/Futuristic-Outlands-950064148",
            note="自作ゲームの紹介であり、素材ではない。",
        ))
        self.assertEqual(group, "unscored_or_manual")
        self.assertIn("reference_conflict", flags)
        self.assertIn("asset pack", reason)

    def test_ordinary_positive_reference_remains_positive(self):
        group, flags, reason = reference_context(item(
            "PRE-TEST",
            "https://example.com/resource",
            note="プラグインとして採用。",
            decision="plugin",
        ))
        self.assertEqual(group, "positive_reference")
        self.assertEqual(flags, [])
        self.assertIsNone(reason)


if __name__ == "__main__":
    unittest.main()
