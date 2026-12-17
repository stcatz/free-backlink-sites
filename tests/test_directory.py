import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/directory-submission'
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(SKILL / 'scripts'))
from scripts import build
import shortlist

ROWS = shortlist.load(build.F)


class Collection(unittest.TestCase):
    def test_integrity(self):
        build.validate(ROWS)
        self.assertEqual(len(ROWS), len({row['submit_url'] for row in ROWS}))
        self.assertTrue(all(r['checked'] for r in ROWS))

    def test_outputs_current(self):
        for path, contents in build.outputs(ROWS):
            self.assertEqual((ROOT / path).read_bytes(), contents.encode(), path)

    def test_rejects_bad_contributions(self):
        first, *rest = ROWS
        for patch in ({'name': '=1+2'}, {'submit_url': 'https://example.org/?secret=abc'},
                      {'note_zh': '<script>'}, {'checked': '2026-02-31'},
                      {'private_field': 'unexpected'}, {'note_en': 'https://example.org/listing'},
                      {'free_evidence': 'Paid only'}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                build.validate([{**first, **patch}, *rest])
        with self.assertRaises(ValueError):
            build.validate(ROWS + ROWS[:1])

    def test_markdown_links(self):
        for path in ROOT.rglob('*.md'):
            if any(s.startswith('.') and s != '.github' for s in path.relative_to(ROOT).parts):
                continue
            for url in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
                if url.startswith('https://'):
                    continue
                target = (path.parent / url).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), (path, url))

    def test_readme_counts_and_picks(self):
        forms = {r['submit_url'] for r in ROWS}
        for suffix in ('', '.zh-CN'):
            content = (ROOT / f'README{suffix}.md').read_text(encoding='utf-8')
            for k in build.SECTIONS:
                group = [r for r in ROWS if r['section'] == k]
                n = sum(r['access'] == 'open' for r in group)
                self.assertIn(f'(lists/{k}{suffix}.md) | {len(group)} | {n} |', content)
            for url in re.findall(r'\]\((https://[^)]+)\)', content):
                if not url.startswith('https://backlinktool.net/'):
                    self.assertIn(url, forms)

    def test_html_dataset(self):
        content = (ROOT / 'index.html').read_text(encoding='utf-8')
        payload = re.search(r'type="application/json">(.+?)</script>', content)[1]
        self.assertEqual(ROWS, json.loads(payload)['rows'])
        self.assertNotRegex(content, r'<script[^>]*\bsrc=|<iframe|fetch\(')


class Matcher(unittest.TestCase):
    def test_shortlist_filters_in_review_mode(self):
        result = subprocess.run([sys.executable, str(SKILL / 'scripts/shortlist.py'),
                                 '--project','mytool.example','--fit','website','--json',
                                 '--open-only'], cwd=SKILL, check=True,
                                capture_output=True, text=True)
        data = json.loads(result.stdout)
        self.assertEqual(data['mode'], 'review')
        self.assertFalse(data['tracker_used'])
        self.assertTrue(data['candidates'])
        self.assertTrue(all(r['access'] == 'open' for r in data['candidates']))

    def test_old_receipts_block_repeats(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'private.csv'
            record = next(r for r in ROWS if r['name'] == 'GetSeen')
            path.write_text('project_host,submit_url,status\n'
                            f"demo.example,{record['submit_url']},uncertain\n")
            prior = shortlist.prior(path, 'demo.example')
            self.assertEqual(shortlist.prior(path, 'other.example'), set())
        picks = shortlist.select(ROWS, 'demo.example', {'product', 'recent', 'website'}, prior)
        self.assertTrue(picks)
        self.assertNotIn(record, picks)
        self.assertIn(record, shortlist.select(ROWS, 'demo.example', {'product'}))
        self.assertFalse(any(r['section'] == 'creative' for r in picks))

    def test_tracker_states(self):
        self.assertFalse(shortlist.prior(ROOT / 'templates/tracker.csv', 'x.example'))
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'private.csv'
            for state in shortlist.STATES:
                p.write_text(f'project_host,submit_url,status\nwww.x.example,https://example.org/list,{state}\n')
                self.assertEqual(shortlist.prior(p,'x.example'), {'example.org'})
            p.write_text('project_host,status\nx.example,live\n')
            with self.assertRaises(ValueError):
                shortlist.prior(p,'x.example')

    def test_independent_fit_and_exclusions(self):
        self.assertNotIn('GetSeen', [r['name'] for r in shortlist.select(ROWS, 'get-seen.live', {'product'})])
        choices = shortlist.select(ROWS, 'demo.example', {'software','website','product','ai'})
        self.assertFalse(set(r['fit'] for r in choices) & {'funded-ai','us','australia','recent','active-oss'})
        self.assertEqual(shortlist.select(ROWS, 'demo.example', {'funded-ai'}, open_only=True), [])

    def test_no_ignlab_duplicates(self):
        items = shortlist.select(ROWS, 'demo.example', {'saas','browser-game'})
        self.assertEqual(sum('ignlab.net' in item['submit_url'] for item in items), 1)

    def test_bad_input(self):
        for host in ('user' + '@' + 'example.org', 'https://x.example/?id=1', 'localhost','x.example/app'):
            with self.assertRaises(ValueError):
                shortlist.host(host, project=True)
        with self.assertRaises(ValueError):
            shortlist.select(ROWS, 'demo.example', {'not-a-tag'})

    def test_specific_matches_first(self):
        picks = shortlist.select(ROWS, 'demo.example', {'browser-game', 'product'})
        self.assertIn('browser-game', picks[0]['fit'].split())
        self.assertTrue(any(r['fit'] == 'product' for r in picks))


if __name__ == '__main__':
    unittest.main()
