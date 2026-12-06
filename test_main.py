import unittest
from main import valid_url
class Test(unittest.TestCase):
 def test_urls(self):
  self.assertTrue(valid_url("https://example.com")); self.assertFalse(valid_url("javascript:alert(1)"))
