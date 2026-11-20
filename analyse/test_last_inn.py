import os
import unittest
from unittest import mock

from last_inn import hent_tilkoblingsinfo


class TestTilkobling(unittest.TestCase):
    def test_feiler_uten_passord(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(RuntimeError):
                hent_tilkoblingsinfo()

    def test_henter_passord_fra_miljoet(self):
        with mock.patch.dict(os.environ, {"SNOWFLAKE_PASSWORD": "test-verdi"}, clear=True):
            self.assertEqual(hent_tilkoblingsinfo()["password"], "test-verdi")


if __name__ == "__main__":
    unittest.main()
