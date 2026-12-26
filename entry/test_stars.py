import json
import tempfile
import unittest
from pathlib import Path

from refresh_stars import REPO, publish


class StarCacheTest(unittest.TestCase):
    def test_count_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            for count in (0, 1024):
                publish(dict(full_name=REPO, stargazers_count=count, other='ignored'), directory)
                result = json.loads((directory / 'stars.json').read_text())
                self.assertEqual(set(result), {'stars', 'updated'})
                self.assertEqual(result['stars'], count)
                self.assertIsInstance(result['updated'], int)

    def test_rejected_update_preserves_last_good_result(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            publish(dict(full_name=REPO, stargazers_count=5), directory)
            previous = (directory / 'stars.json').read_bytes()
            for wrong in (None, -1, False, 1.5, '3', 2**53):
                with self.assertRaises(ValueError):
                    publish(dict(full_name=REPO, stargazers_count=wrong), directory)
            with self.assertRaises(ValueError):
                publish(dict(full_name='other/repo', stargazers_count=17), directory)
            self.assertEqual((directory / 'stars.json').read_bytes(), previous)
