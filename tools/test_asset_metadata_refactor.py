import unittest
from unittest.mock import patch

import asset_metadata
from classification_scoring import classify_taxonomy_with_evidence


class AssetMetadataClassificationReuseTests(unittest.TestCase):
    def test_plugin_taxonomy_is_scored_once_and_reused(self):
        classification = {
            "categories": ["battle"],
            "classification_confidence": "high",
            "classification_status": "auto",
            "classification_margin": 4,
            "classification_scores": {"battle": 4},
            "classification_evidence": [{"signal": "test"}],
        }

        with patch(
            "asset_metadata.classify_taxonomy_with_evidence",
            return_value=classification,
        ) as classify_taxonomy:
            result = asset_metadata.build_asset_metadata(
                {
                    "title": "Battle Plugin",
                    "url": "https://example.com/battle-plugin",
                    "category": "プラグイン",
                    "source_tags": ["RPG Maker MV"],
                }
            )

        self.assertEqual(classify_taxonomy.call_count, 1)
        self.assertEqual(result["subcategory"], ["battle"])
        self.assertEqual(result["plugin_category"], ["battle"])
        self.assertIsNot(result["subcategory"], result["plugin_category"])


class RussianPluginTaxonomyTests(unittest.TestCase):
    def test_russian_options_plugin_is_classified_as_menu_ui(self):
        result = classify_taxonomy_with_evidence(
            {
                "title": "Phileas' Options Manager",
                "body_text": (
                    "Плагин добавляет новые опции в меню настроек. "
                    "Можно изменить полноэкранный режим, громкость и скорость сообщений."
                ),
            },
            "plugin",
        )

        self.assertIn("menu_ui", result["categories"])
        self.assertGreaterEqual(result["classification_scores"]["menu_ui"], 10)
        self.assertTrue(
            any(
                evidence.get("keyword") in {"меню", "опции", "настройки"}
                for evidence in result["classification_evidence"]
            )
        )

    def test_pre_00593_russian_body_keeps_exact_menu_ui_score(self):
        # PRE-00593 first-post evidence: these Russian terms were present in
        # the retrieved body and produced the audited 23-point menu_ui result.
        result = classify_taxonomy_with_evidence(
            {
                "title": "Phileas' Options Manager",
                "body_text": (
                    "меню опций; полноэкранный режим; переключатель"
                ),
            },
            "plugin",
        )

        self.assertEqual(result["categories"], ["menu_ui"])
        self.assertEqual(result["classification_scores"]["menu_ui"], 23)
        self.assertEqual(result["classification_margin"], 23)
        self.assertEqual(result["classification_confidence"], "high")
        self.assertEqual(result["classification_status"], "auto")

    def test_unrelated_russian_description_does_not_force_menu_ui(self):
        result = classify_taxonomy_with_evidence(
            {
                "title": "Небольшое описание игры",
                "body_text": "Это история о путешествии героя через древний лес.",
            },
            "plugin",
        )

        self.assertNotIn("menu_ui", result["categories"])


if __name__ == "__main__":
    unittest.main()
