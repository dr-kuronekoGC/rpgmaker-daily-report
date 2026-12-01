import unittest

from report import (
    build_report,
    format_reference_sites,
    format_source_check_metadata,
    format_source_health_warnings,
)


class TestManualCheckSitesReport(unittest.TestCase):
    def test_reference_site_listing_includes_type_language_and_format(self):
        sites = [
            {
                "name": "Example Forum",
                "url": "https://example.test/forum",
                "resource_types": ["グラフィック素材", "サウンド素材"],
                "language": "英語",
                "site_type": "掲示板・コミュニティ",
                "reference_only": True,
                "automatic_collection": False,
            },
            {
                "name": "Not Listed",
                "url": "https://example.test/auto",
                "reference_only": False,
            },
        ]

        lines = format_reference_sites(sites)
        text = "\n".join(lines)

        self.assertIn("【📢 Official Information】", text)
        self.assertIn("https://x.com/tkool_dev", text)
        self.assertIn("【📚 素材・プラグイン関連サイト一覧】", text)
        self.assertIn("<https://example.test/forum|Example Forum>", text)
        self.assertIn("対象：グラフィック素材・サウンド素材", text)
        self.assertIn("自動収集：×", text)
        self.assertIn("○＝自動収集対象、×＝手動確認", text)
        self.assertIn("主な言語：英語", text)
        self.assertIn("サイト種別：掲示板・コミュニティ", text)
        self.assertNotIn("Not Listed", text)
        self.assertIn("ページ変化を検知できたサイト", text)

    def test_automatic_collection_indicator_supports_yes_and_no(self):
        self.assertIn(
            "自動収集：○",
            format_source_check_metadata({"automatic_collection": True}),
        )
        self.assertIn(
            "自動収集：×",
            format_source_check_metadata({"automatic_collection": False}),
        )

    def test_page_change_metadata_can_be_formatted(self):
        text = format_source_check_metadata({
            "resource_types": ["プラグイン"],
            "language": "英語",
            "site_type": "プラグイン一覧",
        })

        self.assertEqual(
            text,
            "対象：プラグイン / 主な言語：英語 / サイト種別：プラグイン一覧",
        )

    def test_source_check_does_not_infer_language_from_generated_title(self):
        report = build_report(
            [
                {
                    "title": "Example Site：ページ変化あり（要確認）",
                    "url": "https://example.test/",
                    "category": "SourceCheck",
                    "source": "Source Check",
                    "resource_types": ["プラグイン"],
                    "site_type": "プラグイン配布サイト",
                }
            ],
            source_results=[],
        )

        self.assertIn("対象：プラグイン", report)
        self.assertIn("サイト種別：プラグイン配布サイト", report)
        source_check_section = report.split("【📚 素材・プラグイン関連サイト一覧】", 1)[0]
        self.assertNotIn("主な言語：日本語", source_check_section)

    def test_source_check_partial_warning_uses_friendly_name(self):
        lines = format_source_health_warnings(
            [
                {
                    "name": "official_source_check",
                    "status": "PARTIAL",
                    "summary": {
                        "checked": 8,
                        "failed": 3,
                    },
                }
            ]
        )

        self.assertEqual(
            lines,
            [
                "【⚠️ 収集元の取得状況】",
                "・Source Check：一部失敗 （確認 8/11、失敗 3件）",
            ],
        )

    def test_official_information_is_shown_without_reference_sites(self):
        lines = format_reference_sites([])
        text = "\\n".join(lines)

        self.assertIn("【📢 Official Information】", text)
        self.assertIn("<https://rpgmakerofficial.com/news/|公式ニュース>", text)
        self.assertIn("<https://x.com/tkool_dev|ツクール開発部 公式X（最新投稿）>", text)
        self.assertNotIn("【📚 素材・プラグイン関連サイト一覧】", text)

    def test_no_news_report_still_includes_official_information(self):
        report = build_report([], review_items=[], carryover_items=[], source_results=[])
        self.assertIn("【📢 Official Information】", report)
        self.assertIn("https://x.com/tkool_dev", report)


if __name__ == "__main__":
    unittest.main()
