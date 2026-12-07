import unittest

from scanner import NEW_POOLS_URL


class ScannerTests(unittest.TestCase):
    def test_scanner_uses_solana_new_pools_endpoint(self):
        self.assertIn("/networks/solana/new_pools", NEW_POOLS_URL)


if __name__ == "__main__":
    unittest.main()
