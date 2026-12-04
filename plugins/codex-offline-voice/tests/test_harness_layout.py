import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from codex_voice.codex_locator import CodexLocator


class HarnessLayoutTests(unittest.TestCase):
    class NullInitializer:
        def __enter__(self): return self
        def __exit__(self, exc_type, exc, tb): return False

    def locator(self):
        return CodexLocator(
            initializer_factory=lambda: self.NullInitializer(),
            window_info_provider=lambda x, y: ("DeepSeek Harness.exe", (100, 100, 1100, 900), "DeepSeek Harness"),
        )

    def test_accepts_center_new_chat_composer(self):
        locator = self.locator()
        self.assertTrue(locator.win32_hit_test(600, 600))
        locator.close()

    def test_accepts_bottom_existing_chat_composer(self):
        locator = self.locator()
        self.assertTrue(locator.win32_hit_test(600, 820))
        locator.close()

    def test_rejects_harness_header(self):
        locator = self.locator()
        self.assertFalse(locator.win32_hit_test(600, 250))
        locator.close()

    def test_diagnose_point_reports_target_hit(self):
        locator = self.locator()
        result = locator.diagnose_point(600, 600)
        self.assertTrue(result["target_hit"])
        self.assertEqual(result["target"]["process_name"], "DeepSeek Harness.exe")
        locator.close()


if __name__ == "__main__":
    unittest.main()
