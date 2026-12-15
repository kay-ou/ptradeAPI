"""Check navigation and source-derived version inventory without network access."""

import json
import tempfile
import unittest
from pathlib import Path

from check_links import find_broken_links, heading_anchors
from scripts.build_api_index import ROOT, SOURCES, inventory, render


class DocumentationTests(unittest.TestCase):
    def test_heading_anchors_ignore_code_and_count_duplicates(self):
        content = '# Order.status\n## Order.status\n```python\n# Hidden\n```\n'
        self.assertEqual(heading_anchors(content), {'orderstatus', 'orderstatus-1'})

    def test_links_resolve_relative_files_anchors_and_directory_readmes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'docs').mkdir()
            (root / 'docs/README.md').write_text('# API\n')
            (root / 'README.md').write_text('[Docs](docs/) [API](docs/README.md#api)\n')
            self.assertEqual(find_broken_links(root), (2, []))

    def test_missing_file_and_heading_are_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'README.md').write_text('# Home\n[Bad](missing.md) [Bad](#missing)\n')
            self.assertEqual([error[2] for error in find_broken_links(root)[1]], ['missing file', 'missing heading'])

    def test_inventory_ignores_code_and_preserves_same_name_variants(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'docs/original').mkdir(parents=True)
            content = '''PBOXQT1.0V202202.00.005
# buy_open - futures
buy_open(code, amount)
## 使用场景
回测
## 示例
```python
# invented_api
invented_api()
```
# buy_open - options
buy_open(code, amount, limit_price=None)
'''
            for filename in SOURCES.values():
                (root / 'docs/original' / filename).write_text(content)
            for version in inventory(root).values():
                self.assertEqual(set(version['apis']), {'buy_open'})
                entry = version['apis']['buy_open']
                self.assertEqual(entry['signature'], 'buy_open(code, amount, limit_price=None)')
                self.assertEqual(entry['variants'][0]['signature'], 'buy_open(code, amount)')

    def test_generated_files_match_all_four_originals(self):
        versions = inventory()
        self.assertEqual(set(versions), {'community', 'guosheng', 'dongguan', 'shanxi'})
        self.assertEqual(json.loads((ROOT / 'docs/versions/api-inventory.json').read_text()), versions)
        self.assertEqual((ROOT / 'docs/api-index.md').read_text(), render(versions))
        for version in versions.values():
            self.assertTrue({'initialize', 'get_history', 'get_price', 'get_MACD', 'get_CCI'} <= set(version['apis']))


if __name__ == '__main__':
    unittest.main()
