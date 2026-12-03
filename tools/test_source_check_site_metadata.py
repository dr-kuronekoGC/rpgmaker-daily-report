import unittest

from config import SOURCE_CHECK_SITES
from main import assign_language_if_missing
from report import format_reference_sites


class TestSourceCheckSiteMetadata(unittest.TestCase):
    def test_explicit_site_language_is_not_overwritten_by_generated_japanese_title(self):
        item = {
            "source": "Source Check",
            "category": "SourceCheck",
            "title": "Sang Hendrix：ページ変化あり（要確認）",
            "language": "英語中心（日本語対応プラグインあり）",
        }

        assign_language_if_missing(item)

        self.assertEqual(
            item["language"],
            "英語中心（日本語対応プラグインあり）",
        )

    def test_missing_language_can_still_be_inferred(self):
        item = {"title": "新着プラグインのお知らせ"}

        assign_language_if_missing(item)

        self.assertEqual(item["language"], "日本語")

    def test_all_source_check_sites_have_classification_metadata(self):
        self.assertTrue(SOURCE_CHECK_SITES)

        for site in SOURCE_CHECK_SITES:
            with self.subTest(site=site.get("name")):
                self.assertTrue(site.get("name"))
                self.assertTrue(site.get("url"))
                self.assertTrue(site.get("resource_types"))
                self.assertTrue(site.get("language"))
                self.assertTrue(site.get("site_type"))

    def test_kagedesu_workshop_has_public_feed_fallback(self):
        site = next(
            site for site in SOURCE_CHECK_SITES
            if site.get("name") == "KageDesu Workshop"
        )
        self.assertEqual(
            site.get("alternate_feed_url"),
            "https://kdworkshop.net/feed/",
        )

    def test_kagedesu_is_reference_only_and_keeps_public_feed_url(self):
        site = next(
            site for site in SOURCE_CHECK_SITES
            if site.get("name") == "KageDesu Workshop"
        )
        self.assertTrue(site.get("reference_only"))
        self.assertIs(site.get("monitoring_enabled"), False)
        self.assertEqual(
            site.get("alternate_feed_url"),
            "https://kdworkshop.net/feed/",
        )

    def test_dk_plugins_is_reference_only_and_keeps_existing_url(self):
        site = next(
            site for site in SOURCE_CHECK_SITES
            if site.get("name") == "DK Plugins"
        )
        self.assertTrue(site.get("reference_only"))
        self.assertIs(site.get("automatic_collection"), False)
        self.assertIs(site.get("monitoring_enabled"), False)
        self.assertEqual(
            site.get("url"),
            "https://dk-plugins.ru/mz/dktools/",
        )
        self.assertTrue(site.get("monitoring_note"))

    def test_new_rpg_project_has_public_feed_fallback(self):
        site = next(
            site for site in SOURCE_CHECK_SITES
            if site.get("name") == "New RPG Project"
        )
        self.assertEqual(
            site.get("alternate_feed_url"),
            "https://newrpg.seesaa.net/index.rdf",
        )

    def test_reference_only_sites_explicitly_mark_automatic_collection_unavailable(self):
        reference_sites = [
            site for site in SOURCE_CHECK_SITES
            if site.get("reference_only")
        ]
        self.assertTrue(reference_sites)
        for site in reference_sites:
            with self.subTest(site=site["name"]):
                self.assertIs(site.get("automatic_collection"), False)

    def test_inaccessible_sites_are_explicitly_manual_only(self):
        manual_only_names = {
            "Maker Devs",
            "RPG Refuge（2D素材フォーラム）",
            "KageDesu Workshop",
            "DK Plugins",
            "New RPG Project",
        }
        for site in SOURCE_CHECK_SITES:
            if site.get("name") in manual_only_names:
                with self.subTest(site=site["name"]):
                    self.assertIs(site.get("monitoring_enabled"), False)
                    self.assertTrue(site.get("monitoring_note"))

    def test_gamedevmarket_uses_public_alternate_host(self):
        site = next(
            site for site in SOURCE_CHECK_SITES
            if site.get("name") == "GameDevMarket"
        )
        self.assertEqual(
            site["url"],
            "https://mail.gamedevmarket.net/category/2d",
        )
        self.assertTrue(site.get("reference_only"))
        self.assertTrue(site.get("monitoring_enabled", True))

    def test_hendrix_metadata_includes_japanese_plugin_support(self):
        site = next(
            site for site in SOURCE_CHECK_SITES
            if site.get("name") == "Sang Hendrix"
        )
        self.assertIn("日本語", site["language"])

    def test_reference_links_use_clear_heading_and_show_metadata(self):
        lines = format_reference_sites()
        output = "\n".join(lines)

        self.assertIn("【📚 素材・プラグイン関連サイト一覧】", output)
        self.assertIn("対象：", output)
        self.assertIn("主な言語：", output)
        self.assertIn("サイト種別：", output)
        self.assertIn("自動収集：×", output)
        self.assertIn("○＝自動収集対象、×＝手動確認", output)
        self.assertIn("GameDevMarket", output)
        self.assertIn("KageDesu Workshop", output)
        self.assertIn("Maker Devs", output)
        self.assertIn("RPG Refuge", output)
        self.assertIn("New RPG Project", output)
        self.assertIn("ページ変化を検知できたサイト", output)
        self.assertIn("自動監視：保留", output)


if __name__ == "__main__":
    unittest.main()
