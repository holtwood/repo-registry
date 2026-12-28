#!/usr/bin/env python3
"""sync_workspace.py 单元测试：分类语义与目录名检查（纯函数，不联网）。

用法：python3 scripts/test_sync_workspace.py
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sync_workspace import ACCOUNT_DIR_WHITELIST, classify  # noqa: E402


class TestClassify(unittest.TestCase):
    """与 arena.py 同款语义：dirty 优先于一切，no-upstream 最先短路。"""

    def test_no_upstream_short_circuits(self):
        self.assertEqual(classify(None, None, dirty=False), "no-upstream")
        self.assertEqual(classify(None, None, dirty=True), "no-upstream")

    def test_dirty_beats_ahead_and_behind(self):
        self.assertEqual(classify(3, 2, dirty=True), "dirty")
        self.assertEqual(classify(0, 1, dirty=True), "dirty")

    def test_diverged_ahead_behind_clean(self):
        self.assertEqual(classify(1, 1, dirty=False), "diverged")
        self.assertEqual(classify(0, 2, dirty=False), "ahead")
        self.assertEqual(classify(2, 0, dirty=False), "behind")
        self.assertEqual(classify(0, 0, dirty=False), "clean")


class TestAccountDirWhitelist(unittest.TestCase):
    def test_groups_is_no_longer_a_legal_account_entry(self):
        arena_entries = ACCOUNT_DIR_WHITELIST["holtwood-arena"]
        self.assertNotIn("groups", arena_entries)
        self.assertIn(".agents", arena_entries)


if __name__ == "__main__":
    unittest.main(verbosity=2)
