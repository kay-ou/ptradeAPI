import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('ptrade_check', ROOT / 'skills/ptrade-strategy/scripts/check_strategy.py')
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)



class SkillBehaviorTests(unittest.TestCase):
    def errors(self, source, broker='dongguan'):
        return checker.check(source, broker, '3.5', 'backtest', ROOT)

    def test_accepts_documented_calls_and_normal_format_strings(self):
        source = '''import datetime
import json
def initialize(context):
    pass
def handle_data(context, data):
    fmt = "%f"
    h = get_price("600570.SS", count=3, fields="close")
'''
        self.assertEqual(self.errors(source), [])

    def test_blocks_direct_and_nested_module_imports(self):
        for source in ('import os', 'import sys', 'import os.path', 'from os.path import join'):
            with self.subTest(source=source):
                self.assertTrue(self.errors(source))

    def test_blocks_dynamic_import_and_newer_syntax(self):
        for source in ('__import__("os")', 'v = f"{1}"', 'from __future__ import annotations'):
            with self.subTest(source=source):
                self.assertTrue(self.errors(source))

    def test_distinguishes_broker_api_inventories(self):
        self.assertTrue(self.errors('get_frequency()', 'guosheng'))
        self.assertEqual(self.errors('get_frequency()', 'shanxi'), [])

    def test_blocks_injected_api_shadowing_and_wrong_callbacks(self):
        self.assertTrue(self.errors('def get_price():\n    pass'))
        self.assertTrue(self.errors('def initialize(context, data):\n    pass'))


if __name__ == '__main__':
    unittest.main()
