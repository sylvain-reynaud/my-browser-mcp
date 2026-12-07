import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from my_browser_mcp.platform_utils import resolve_headless


class ResolveHeadlessTests(unittest.TestCase):
    def test_unset_policy_keeps_the_request(self):
        for policy in (None, "", "   "):
            self.assertTrue(resolve_headless(True, policy))
            self.assertFalse(resolve_headless(False, policy))

    def test_never_forces_a_visible_window(self):
        for policy in ("never", "NEVER", " never ", "0", "false", "no", "off"):
            self.assertFalse(resolve_headless(True, policy))
            self.assertFalse(resolve_headless(False, policy))

    def test_always_forces_headless(self):
        for policy in ("always", "Always", "1", "true", "yes", "on"):
            self.assertTrue(resolve_headless(True, policy))
            self.assertTrue(resolve_headless(False, policy))

    def test_unknown_policy_keeps_the_request(self):
        self.assertTrue(resolve_headless(True, "sometimes"))
        self.assertFalse(resolve_headless(False, "sometimes"))


if __name__ == "__main__":
    unittest.main()
