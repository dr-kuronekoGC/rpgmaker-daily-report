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
        # Exact first-post body retrieved for PRE-00593 from RPG Maker Union.
        result = classify_taxonomy_with_evidence(
            {
                "title": "Phileas' Options Manager",
                "body_text": (
                    "Название плагина: Phileas' Options Manager Автор: Phileas Версия: 1.5.13 для MZ "
                    "Описание плагина: Плагин не предоставляет команд. Меню опций настраивается с помощью параметров плагина. "
                    "Плагин позволяет добавить неограниченное количество пользовательских опций, добавить команды "
                    "\"Полный экран\" и \"Скорость текста\", скрыть стандартные опции и запускать игру в полноэкранном режиме, "
                    "если этот режим был включён при закрытии игры! Пользовательские параметры задаются в параметрах плагина "
                    "через структуру. Каждая опция настраивает переключатель или переменную. Если в настройках опции выбран "
                    "переключатель, опция настроит его. В противном случае вам нужно выбрать переменную! При выборе переменной "
                    "вы можете настроить минимальное и максимальное значения, а также смещение (то, насколько значение переменной "
                    "будет меняться за один клик). Вы можете выбрать, размещать новую опцию в начале, середине или конце меню. "
                    "Вы также можете добавить команду Fullscreen в меню настроек и ввести для неё любое название. Если вы включите "
                    "опцию Remember в структуре Fullscreen, плагин запомнит состояние полноэкранного режима (даже если опция скрыта "
                    "в меню настроек). То есть, если был включен полноэкранный режим, то при перезапуске игра запустится в "
                    "полноэкранном режиме! Опция Состояния окна позволяет запоминать размеры и состояние окна: нормальный или "
                    "максимизированный! Опция Скорости сообщения позволяет настроить скорость отображения текста в игровых "
                    "сообщениях: от медленной до моментальной. Вы сами выбираете шкалу! Вы можете скрыть стандартные параметры "
                    "с помощью нескольких опций, которые начинаются со слова \"Show\". Вы также можете использовать Volume offset "
                    "для регулировки длины шага при изменении громкости музыки и звуков."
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
