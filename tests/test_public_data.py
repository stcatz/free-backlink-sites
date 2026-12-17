"""Keep private project history out of the public directory."""
import csv
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = 'name section fit submit_url access challenge free_evidence note_en note_zh checked'.split()


class PublicData(unittest.TestCase):
    def test_only_directory_fields_are_distributed(self):
        for rel in ('data/directories.csv', 'skills/directory-submission/assets/directories.csv'):
            with self.subTest(path=rel), (ROOT / rel).open(encoding='utf-8', newline='') as f:
                reader = csv.DictReader(f)
                self.assertEqual(reader.fieldnames, FIELDS)
                for row in reader:
                    self.assertEqual(list(row), FIELDS)
                    for field, value in row.items():
                        if field != 'submit_url':
                            self.assertNotIn('://', value)
        html = (ROOT / 'index.html').read_text(encoding='utf-8')
        payload = json.loads(re.search(r'type="application/json">(.+?)</script>', html)[1])
        self.assertEqual(set(payload), {'rows', 'sections', 'access'})
        self.assertTrue(all(list(r) == FIELDS for r in payload['rows']))

    def test_tracker_is_an_empty_template(self):
        with (ROOT / 'templates/tracker.csv').open(encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f)
            self.assertTrue({'project_host', 'submit_url', 'status'} <= set(reader.fieldnames))
            self.assertEqual(list(reader), [])

    def test_lists_only_link_to_submission_routes(self):
        with (ROOT / 'data/directories.csv').open(encoding='utf-8', newline='') as f:
            forms = {row['submit_url'] for row in csv.DictReader(f)}
        for path in (ROOT / 'lists').glob('*.md'):
            with self.subTest(path=path):
                links = re.findall(r'\]\((https?://[^)]+)\)', path.read_text(encoding='utf-8'))
                self.assertTrue(links)
                self.assertFalse(set(links) - forms, 'Only directory submission URLs belong in the lists.')
