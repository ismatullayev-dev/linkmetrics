import tempfile
import unittest
from pathlib import Path
from link_service import LinkService
from link_storage import LinkStore

class LinkTests(unittest.TestCase):
    def test_alias_and_clicks(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = LinkStore(Path(tmp)/"test.db")
            service = LinkService(store)
            self.assertEqual(service.create("https://example.com","demo"),"demo")
            with self.assertRaises(FileExistsError):
                service.create("https://example.com","demo")
            self.assertEqual(store.visit("demo"),"https://example.com")
            self.assertEqual(store.stats("demo")["clicks"],1)
            self.assertIsNone(store.visit("missing"))
    def test_bad_url(self):
        with self.assertRaises(ValueError):
            LinkService(None).create("javascript:alert(1)")
