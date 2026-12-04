import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from codex_voice.codex_locator import CodexLocator, is_supported_target


class DeepSeekTargetTests(unittest.TestCase):
    def test_accepts_deepseek_desktop_process(self):
        self.assertTrue(is_supported_target("DeepSeek.exe", "DeepSeek"))

    def test_rejects_deepseek_in_chrome_title(self):
        self.assertFalse(is_supported_target("chrome.exe", "DeepSeek - 深度求索"))

    def test_rejects_deepseek_in_edge_title(self):
        self.assertFalse(is_supported_target("msedge.exe", "DeepSeek | Chat"))

    def test_accepts_codex_unchanged(self):
        self.assertTrue(is_supported_target("ChatGPT.exe", "Codex"))

    def test_rejects_unrelated_browser_page(self):
        self.assertFalse(is_supported_target("chrome.exe", "GitHub"))

    def test_deepseek_bottom_input_region_triggers(self):
        class NullInitializer:
            def __enter__(self): return self
            def __exit__(self, exc_type, exc, tb): return False

        locator = CodexLocator(
            initializer_factory=lambda: NullInitializer(),
            window_info_provider=lambda x, y: ("DeepSeek.exe", (100, 100, 1100, 900), "DeepSeek"),
        )
        self.assertTrue(locator.win32_hit_test(600, 820))
        locator.close()


if __name__ == "__main__":
    unittest.main()
