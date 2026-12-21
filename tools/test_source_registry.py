import json
import unittest
from pathlib import Path

from sources.registry import SOURCES


ROOT = Path(__file__).resolve().parents[1]


class SourceRegistryConsistencyTests(unittest.TestCase):
    def test_every_site_marked_for_collection_has_a_registered_collector(self):
        sites = json.loads((ROOT / "data" / "sites" / "sites.json").read_text(encoding="utf-8"))
        registered = {source.__name__.split(".")[-1] for source in SOURCES}
        missing = [
            f"{site.get('source_site_id')} {site.get('source_site_name')}: {site.get('collector')}"
            for site in sites
            if site.get("collection") is True and site.get("collector") not in registered
        ]
        self.assertEqual(missing, [])

    def test_retired_rmrk_is_not_scheduled_for_new_collection(self):
        sites = json.loads((ROOT / "data" / "sites" / "sites.json").read_text(encoding="utf-8"))
        rmrk = next(site for site in sites if site.get("source_site_id") == "SITE-00034")
        registered = {source.__name__.split(".")[-1] for source in SOURCES}
        self.assertFalse(rmrk["collection"])
        self.assertNotIn(rmrk["collector"], registered)

    def test_closed_tkool_forum_is_not_scheduled_for_new_collection(self):
        sites = json.loads((ROOT / "data" / "sites" / "sites.json").read_text(encoding="utf-8"))
        forum = next(site for site in sites if site.get("source_site_id") == "SITE-00004")
        registered = {source.__name__.split(".")[-1] for source in SOURCES}
        self.assertEqual(forum["source_site_status"], "closed")
        self.assertFalse(forum["collection"])
        self.assertFalse(forum["source_check"])
        self.assertFalse(forum["discovery"])
        self.assertNotIn(forum["collector"], registered)

    def test_reddit_rss_retirement_disables_automated_collection(self):
        sites = json.loads((ROOT / "data" / "sites" / "sites.json").read_text(encoding="utf-8"))
        reddit = next(site for site in sites if site.get("source_site_id") == "SITE-00008")
        registered = {source.__name__.split(".")[-1] for source in SOURCES}
        self.assertEqual(reddit["source_site_status"], "active")
        self.assertFalse(reddit["collection"])
        self.assertFalse(reddit["source_check"])
        self.assertFalse(reddit["discovery"])
        self.assertNotIn(reddit["collector"], registered)


if __name__ == "__main__":
    unittest.main()
