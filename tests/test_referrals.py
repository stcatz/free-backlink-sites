"""Check the public links without visiting any sites or loading analytics."""
import json
from pathlib import Path
import re
import unittest
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Referrals(unittest.TestCase):
    def check_link(self, url, path, placement):
        parts = urlsplit(url)
        self.assertEqual((parts.scheme, parts.netloc, parts.path, parts.fragment),
                         ('https', 'backlinktool.net', path, ''))
        self.assertEqual(parse_qs(parts.query, keep_blank_values=True, strict_parsing=True), {
            'utm_source': ['github'],
            'utm_medium': ['referral'],
            'utm_campaign': ['free_backlink_sites'],
            'utm_content': [placement],
        })

    def test_localized_readmes(self):
        expected = {'top': '/', 'agents': '/docs/agents', 'checker': '/backlink-checker'}
        for file, lang in [('README.md', ''), ('README.zh-CN.md', '_zh')]:
            with self.subTest(file=file):
                content = (ROOT / file).read_text(encoding='utf-8')
                links = re.findall(r'\]\((https://backlinktool\.net/[^)]+)\)', content)
                self.assertEqual(len(links), len(expected))
                self.assertIn(links[0], content.split('\n## ', 1)[0])
                for url, (key, path) in zip(links, expected.items()):
                    target = ('/zh' + path.rstrip('/')) if lang else path
                    self.check_link(url, target, 'readme_' + key + lang)

    def test_about(self):
        about = json.loads((ROOT / '.github/repository.json').read_text(encoding='utf-8'))
        self.assertEqual(about['name'], 'free-backlink-sites')
        self.check_link(about['homepage'], '/', 'github_about')
