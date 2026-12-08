# ==========================================
# Asset Metadata
# ==========================================

import re

from categories.assets import classify_asset

from asset_metadata_fields import (
    ASSET_TYPE_GRAPHIC,
    ASSET_TYPE_SOUND,
    ASSET_TYPE_PLUGIN,
    ASSET_TYPE_GAME,
    ASSET_TYPE_OTHER,
    LICENSE_FREE,
    LICENSE_PERMISSION,
    LICENSE_RESTRICTED,
    LICENSE_UNKNOWN,
    PRICE_FREE,
    PRICE_PAID,
    PRICE_UNKNOWN,
    COPYRIGHT_ORIGINAL,
    COPYRIGHT_OFFICIAL,
    COPYRIGHT_FANWORK,
    COPYRIGHT_POSSIBLE_FANWORK,
    COPYRIGHT_UNKNOWN,
    CONFIDENCE_HIGH,
    CONFIDENCE_MEDIUM,
    CONFIDENCE_LOW,
    CONFIDENCE_UNKNOWN,
    detect_classification_status,
    detect_asset_type,
    detect_copyright_status,
    detect_price_and_license,
    preserve_source_metadata,
)

from asset_metadata_intent import (
    _is_non_asset_category,
    _is_non_asset_title,
    _is_explicit_plugin_category,
    _is_explicit_game_category,
    classify_resource_intent,
)

from classification_scoring import (
    classify_sound_with_evidence,
    classify_taxonomy_with_evidence,
)

from asset_metadata_engine import (
    ENGINE_MZ,
    ENGINE_MV,
    ENGINE_MV_TRINITY,
    ENGINE_VX_ACE,
    ENGINE_VX,
    ENGINE_XP,
    ENGINE_2003,
    ENGINE_2000,
    ENGINE_95,
    ENGINE_U2U,
    ENGINE_UNITE,
    ENGINE_OTHER_RPG_MAKER,
    ENGINE_OTHER_TKool,
    ENGINE_GENERIC,
    ENGINE_UNKNOWN,
    _normalize_text,
    _contains_any,
    detect_engine,
)


# ==========================================
# Detailed taxonomy
# ==========================================

GRAPHIC_SUBCATEGORY_KEYWORDS = {
    "character": ("character", "characters", "charset", "character sheet", "character base"),
    "sv_character": ("sv character", "sv battler", "side-view character", "side view character"),
    "enemy_battler": ("enemy battler", "battler", "monster sprite"),
    "face": ("faceset", "face set", "face graphic", "face graphics"),
    "bust": ("bust", "bustup", "bust up"),
    "full_art": ("illustration", "full art", "key art", "concept art"),
    "tileset": ("tileset", "tile set", "tilemap", "tilesheet"),
    "battle_background": ("battleback", "battle background"),
    "parallax": ("parallax",),
    "animation": ("animation", "effect animation", "effekseer"),
    "icon": ("icon", "icons", "icon set", "icon pack"),
    "ui_system": ("ui", "user interface", "window skin", "windowskin"),
    "title": ("title screen", "title graphic", "title logo"),
}

PLUGIN_CATEGORY_KEYWORDS = {
    "system_core": ("core", "system", "engine", "utility"),
    "battle": ("battle", "combat", "action battle", "atb", "ctb"),
    "skills_states": ("skill", "skills", "state", "states", "buff", "debuff"),
    "menu_ui": ("menu", "hud", "ui", "window", "status menu"),
    "items_equipment": ("item", "items", "equipment", "equip"),
    "shop": ("shop", "merchant"),
    "character_party": ("party", "actor", "actors", "character", "formation"),
    "quest": ("quest", "journal", "mission"),
    "map_events": ("map", "event", "events", "movement"),
    "save_load": ("save", "load", "autosave"),
    "messages_dialogue": ("message", "messages", "dialogue", "dialog", "text"),
    "audio": ("audio", "sound", "bgm", "bgs", "me", "se"),
    "graphics": ("graphic", "graphics", "sprite", "picture", "animation"),
    "database": ("database", "db", "notetag"),
    "development_debug": ("debug", "developer", "development", "test", "console"),
    "network_external": ("network", "api", "http", "web", "discord", "integration", "external"),
}

def _contains_keyword(text, keywords):
    """
    キーワードを単純な部分一致ではなく、単語境界を考慮して判定する。
    特に ME / SE / UI / DB / API のような短い語が、
    game / use / build など別の単語に誤反応するのを防ぐ。
    """
    import re

    normalized = str(text or "").lower()
    for keyword in keywords:
        k = str(keyword or "").strip().lower()
        if not k:
            continue
        pattern = r"(?<![a-z0-9])" + re.escape(k) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            return True
    return False

def detect_detailed_subcategory(
    item,
    asset_type,
    asset_tags,
    classification_result=None,
):
    """
    Evidence-based detailed taxonomy.

    The source-native metadata is preserved and weighted more heavily
    than free-form description text. Multiple strong categories are allowed
    when an item genuinely belongs to more than one subcategory.

    A precomputed classification_result can be supplied by the metadata
    builder so the same taxonomy does not need to be scored repeatedly.
    """

    if asset_type == ASSET_TYPE_GRAPHIC:
        result = classification_result
        if result is None:
            result = classify_taxonomy_with_evidence(item, "graphic")
        return result["categories"]

    if asset_type == ASSET_TYPE_PLUGIN:
        result = classification_result
        if result is None:
            result = classify_taxonomy_with_evidence(item, "plugin")
        return result["categories"]

    if asset_type == ASSET_TYPE_SOUND:
        result = classification_result
        if result is None:
            result = classify_sound_with_evidence(item)
        return [
            result["sound_type"].lower()
            if result["sound_type"]
            else "other"
        ]

    return []

# ==========================================
# Search metadata for asset directories
# ==========================================

AUDIO_FILE_FORMATS = ("mid", "midi", "ogg", "m4a", "mp3", "wav", "wma", "flac", "aiff", "aif")
GRAPHIC_FILE_FORMATS = ("png", "jpg", "jpeg", "gif", "webp", "bmp", "psd", "ase", "aseprite")

GRAPHIC_STYLE_KEYWORDS = {
    "pixel_art": ("pixel art", "pixel-art", "pixelart", "ドット絵", "ピクセルアート"),
    "illustration": ("illustration", "illustrations", "hand-drawn", "hand drawn", "イラスト"),
    "anime": ("anime style", "anime", "manga", "アニメ調", "漫画"),
    "realistic": ("photorealistic", "realistic art", "realistic style", "写実的"),
    "vector": ("vector art", "vector graphic", "ベクター"),
    "flat": ("flat design", "flat style", "フラットデザイン"),
}

GRAPHIC_THEME_KEYWORDS = {
    "fantasy": ("fantasy", "ファンタジー"),
    "modern": ("modern", "contemporary", "現代風", "現代"),
    "sci_fi": ("sci-fi", "sci fi", "science fiction", "サイエンスフィクション", "SF"),
    "japanese": ("japanese", "japan", "和風", "日本風"),
    "horror": ("horror", "怖い", "ホラー"),
    "medieval": ("medieval", "middle ages", "中世"),
    "cyberpunk": ("cyberpunk", "サイバーパンク"),
    "nature": ("nature", "forest", "植物", "自然"),
    "urban": ("urban", "cityscape", "city streets", "街並み", "都市"),
}


def _search_metadata_text(item):
    parts = []
    for field in ("title", "source_tags", "description", "body_text", "post_body", "body", "content_text", "content", "text"):
        value = item.get(field)
        if isinstance(value, str):
            parts.append(value)
        elif isinstance(value, (list, tuple, set)):
            parts.extend(str(part) for part in value if part is not None)
    return " ".join(parts).lower()


def detect_file_formats(item, asset_type):
    """Detect only formats explicitly named in item metadata, not from a page URL or discovery time."""
    allowed = AUDIO_FILE_FORMATS if asset_type == ASSET_TYPE_SOUND else GRAPHIC_FILE_FORMATS if asset_type == ASSET_TYPE_GRAPHIC else ()
    if not allowed:
        return []

    found = []
    explicit = item.get("file_formats", [])
    if isinstance(explicit, str):
        explicit = [explicit]
    if isinstance(explicit, (list, tuple, set)):
        for value in explicit:
            normalized = str(value or "").strip().lower().lstrip(".")
            if normalized in allowed and normalized not in found:
                found.append(normalized)

    text = _search_metadata_text(item)
    source_tags = item.get("source_tags", [])
    if isinstance(source_tags, str):
        source_tags = [source_tags]
    exact_source_tags = {
        str(tag).strip().lower().lstrip(".")
        for tag in source_tags
        if isinstance(tag, str)
    }

    for extension in allowed:
        # A dot-extension in the title/description/body is strong evidence.
        extension_pattern = r"(?<![a-z0-9])\." + re.escape(extension) + r"(?![a-z0-9])"
        named_format_pattern = (
            r"(?<![a-z0-9])" + re.escape(extension)
            + r"(?![a-z0-9])\s+(?:format|file|files|audio|image|images|music|tracks?)\b"
        )
        if (
            re.search(extension_pattern, text, flags=re.IGNORECASE)
            or re.search(named_format_pattern, text, flags=re.IGNORECASE)
            or extension in exact_source_tags
        ):
            if extension not in found:
                found.append(extension)

    return [extension for extension in allowed if extension in found]


def _detect_graphic_keywords(item, keyword_map):
    text = _search_metadata_text(item)
    found = []
    for tag, keywords in keyword_map.items():
        for keyword in keywords:
            normalized = keyword.lower()
            if re.search(r"[^a-z0-9]", normalized):
                matched = normalized in text
            else:
                matched = re.search(
                    r"(?<![a-z0-9])" + re.escape(normalized) + r"(?![a-z0-9])",
                    text,
                ) is not None
            if matched:
                found.append(tag)
                break
    return found


# ==========================================
# Asset Metadata
# ==========================================

def build_asset_metadata(
    item,
):

    item = item.copy()

    item = preserve_source_metadata(
        item
    )

    title = item.get(
        "title",
        "",
    )

    url = item.get(
        "url",
        "",
    )

    category = item.get(
        "category",
        "",
    )

    source_tags = item.get(
        "source_tags",
        [],
    )

    detected_category = None
    asset_tags = []
    is_development_info = (
        item.get("content_type") == "development_info"
        or bool(item.get("development_info_type"))
    )

    # 質問・相談・ニュース等は、タイトル中の
    # "music" や "sound" だけで素材化しない。
    body_parts = [
        item.get(field, "")
        for field in ("description", "body_text", "post_body", "body", "content_text", "content", "text")
        if isinstance(item.get(field), str) and item.get(field, "").strip()
    ]
    description_for_classification = " ".join(body_parts)

    preliminary_intent, _, _ = classify_resource_intent(item)

    # A clear question/showcase is not promoted by generic asset keywords.
    # If the body explicitly contains distribution/release evidence, however,
    # let the asset classifier inspect it before making the final intent decision.
    if not is_development_info and (
        (
            not _is_non_asset_category(category)
            and not _is_non_asset_title(title)
        )
        or preliminary_intent == "resource_candidate"
    ):
        detected_category, asset_tags = classify_asset(
            title,
            url,
            source_tags=source_tags,
            description=description_for_classification,
        )

    resource_intent, resource_intent_confidence, resource_intent_evidence = classify_resource_intent(
        item,
        detected_category=detected_category,
    )
    item["resource_intent"] = resource_intent
    item["resource_intent_confidence"] = resource_intent_confidence
    item["resource_intent_evidence"] = resource_intent_evidence

    # Explicit game records remain games. Clear questions/showcases are not
    # promoted to asset/plugin records merely because the forum section says
    # "plugin" or "graphics"; the original category is preserved separately.
    if is_development_info:
        category_for_type = "その他"
    elif _is_explicit_game_category(category):
        category_for_type = "ゲーム"
    elif resource_intent == "not_resource":
        category_for_type = "その他"
    elif (
        _is_explicit_plugin_category(category)
        and resource_intent == "resource_candidate"
    ):
        # A forum section label is source metadata, not proof that an
        # individual post actually distributes a plugin. Require independent
        # resource evidence before using the section label as asset type.
        category_for_type = "プラグイン"
    elif detected_category:
        category_for_type = detected_category
    elif _is_explicit_plugin_category(category):
        # An ambiguous post in a plugin forum section is not necessarily a
        # plugin release. Keep the source category on the item, but do not
        # reuse it as asset-type evidence when intent is still uncertain.
        category_for_type = "その他"
    else:
        category_for_type = category

    asset_type = (
        None
        if is_development_info
        else detect_asset_type(
            category_for_type,
            title,
        )
    )

    # --------------------------------------
    # Engine
    # --------------------------------------

    item["engine"] = detect_engine(
        item
    )

    # --------------------------------------
    # Copyright
    # --------------------------------------

    (
        copyright_status,
        copyright_confidence,
    ) = detect_copyright_status(
        asset_tags,
        title,
    )

    # --------------------------------------
    # Price / License
    # --------------------------------------

    (
        price_status,
        license_status,
    ) = detect_price_and_license(
        item,
    )

    # --------------------------------------
    # Confidence
    # --------------------------------------

    if (
        price_status == PRICE_UNKNOWN
        and license_status == LICENSE_UNKNOWN
        and copyright_status
        == COPYRIGHT_UNKNOWN
    ):
        confidence = CONFIDENCE_UNKNOWN

    else:
        confidence = CONFIDENCE_MEDIUM

    # --------------------------------------
    # Basic asset metadata
    # --------------------------------------

    item["asset_type"] = (
        asset_type
    )

    # Public search metadata. Empty lists mean "not identified", not "does not have".
    item["file_formats"] = detect_file_formats(item, asset_type)
    item["graphic_style"] = (
        _detect_graphic_keywords(item, GRAPHIC_STYLE_KEYWORDS)
        if asset_type == ASSET_TYPE_GRAPHIC else []
    )
    item["graphic_theme"] = (
        _detect_graphic_keywords(item, GRAPHIC_THEME_KEYWORDS)
        if asset_type == ASSET_TYPE_GRAPHIC else []
    )
    # Sound assets remain searchable regardless of engine. The UI should hide engine
    # information and bypass engine filtering whenever this flag is false.
    if is_development_info:
        if item.get("engine_relevant") is None:
            item["engine_relevant"] = (
                item.get("development_info_type") in {
                    "runtime_player",
                    "development_tool",
                    "conversion_tool",
                    "technical_reference",
                }
                or any(engine != "不明" for engine in item.get("engine", []))
            )
    else:
        item["engine_relevant"] = asset_type in (
            ASSET_TYPE_GRAPHIC,
            ASSET_TYPE_PLUGIN,
            ASSET_TYPE_GAME,
        )

    item["asset_tags"] = (
        asset_tags
    )

    # Detailed classification is calculated once and reused for the
    # public subcategory, confidence/evidence fields, and plugin category.
    taxonomy = None
    classification_result = None

    if asset_type in (ASSET_TYPE_SOUND, ASSET_TYPE_PLUGIN, ASSET_TYPE_GRAPHIC):
        taxonomy = (
            "sound"
            if asset_type == ASSET_TYPE_SOUND
            else "plugin"
            if asset_type == ASSET_TYPE_PLUGIN
            else "graphic"
        )

        if taxonomy == "sound":
            classification_result = classify_sound_with_evidence(item)
        else:
            classification_result = classify_taxonomy_with_evidence(
                item,
                taxonomy,
            )

    # 公開DB向けの詳細分類。source_tagsは上書きしない。
    item["subcategory"] = detect_detailed_subcategory(
        item,
        asset_type,
        asset_tags,
        classification_result=classification_result,
    )

    if classification_result is not None:
        if taxonomy == "sound":
            item["sound_type"] = classification_result["sound_type"]

        item["classification_confidence"] = classification_result[
            "classification_confidence"
        ]
        item["classification_status"] = classification_result[
            "classification_status"
        ]
        item["classification_margin"] = classification_result[
            "classification_margin"
        ]
        item["classification_scores"] = classification_result[
            "classification_scores"
        ]
        item["classification_evidence"] = classification_result[
            "classification_evidence"
        ]

        classification_confidence = classification_result[
            "classification_confidence"
        ]
    else:
        # ゲーム・記事・Source Checkなど、
        # graphic / sound / plugin の詳細分類が適用されないItemは
        # 「分類不能」ではなく「対象外」とする。
        classification_confidence = CONFIDENCE_UNKNOWN

    item.setdefault(
        "classification_confidence",
        classification_confidence,
    )

    if is_development_info or asset_type in (
        ASSET_TYPE_GAME,
        ASSET_TYPE_OTHER,
    ):
        item["classification_status"] = "not_applicable"
    else:
        item.setdefault(
            "classification_status",
            detect_classification_status(
                classification_confidence
            ),
        )
    item.setdefault("classification_margin", None)
    item.setdefault("classification_scores", None)
    item.setdefault("classification_evidence", [])
    item.setdefault("classification_note", None)
    item.setdefault("classification_reviewed_at", None)

    if not item.get("sound_type"):
        item["sound_type"] = None

    if asset_type == ASSET_TYPE_PLUGIN:
        # Keep a separate list so callers can update either field safely.
        item["plugin_category"] = list(item["subcategory"])

    # --------------------------------------
    # Price
    # --------------------------------------

    item["price_status"] = (
        price_status
    )

    item["is_free"] = (
        True
        if price_status == PRICE_FREE
        else False
        if price_status == PRICE_PAID
        else None
    )

    item["is_paid"] = (
        True
        if price_status == PRICE_PAID
        else False
        if price_status == PRICE_FREE
        else None
    )

    # --------------------------------------
    # License
    # --------------------------------------

    item["license_status"] = (
        license_status
    )

    # --------------------------------------
    # Copyright
    # --------------------------------------

    item["copyright_status"] = (
        copyright_status
    )

    item["is_fanwork"] = (
        copyright_status
        in (
            COPYRIGHT_FANWORK,
            COPYRIGHT_POSSIBLE_FANWORK,
        )
    )

    # --------------------------------------
    # Official edit
    # --------------------------------------

    item["is_official_edit"] = (
        "official_edit"
        in asset_tags
    )

    # --------------------------------------
    # Official source
    # --------------------------------------

    item["is_official"] = None

    # --------------------------------------
    # Large pack
    # --------------------------------------

    item["large_pack"] = (
        "large_pack"
        in asset_tags
    )

    # --------------------------------------
    # Confidence
    # --------------------------------------

    item["copyright_confidence"] = (
        copyright_confidence
    )

    item["metadata_confidence"] = (
        confidence
    )

    return item


# ==========================================
# Apply
# ==========================================

def enrich_items(
    items,
):

    enriched = []

    for item in items:

        try:

            enriched.append(
                build_asset_metadata(
                    item
                )
            )

        except Exception as e:

            print(
                "[Asset Metadata] "
                f"Error: {e}"
            )

            enriched.append(
                item
            )

    return enriched
