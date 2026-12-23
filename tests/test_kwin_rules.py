"""Regression checks for the keyboard's non-destructive KWin integration."""
import ast
import configparser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class KWinRuleTests(unittest.TestCase):
    def test_application_does_not_edit_kwin_settings(self):
        source = (ROOT / "bunnyskeyboard.py").read_text(encoding="utf-8")
        ast.parse(source)
        for forbidden in ("kwinrulesrc", "kwriteconfig", "install_kwin_rule", "org.kde.KWin"):
            self.assertNotIn(forbidden, source)

    def test_import_contains_only_keyboard_rule(self):
        rules = configparser.ConfigParser(interpolation=None)
        rules.optionxform = str
        rules.read(ROOT / "bunnyskeyboard.kwinrule", encoding="utf-8")
        self.assertEqual(rules.sections(), ["bunnyskeyboard"])
        self.assertEqual(dict(rules["bunnyskeyboard"]), {
            "Description": "bunnyskeyboard",
            "wmclass": "bunnyskeyboard bunnyskeyboard",
            "wmclassmatch": "1",
            "wmclasscomplete": "true",
            "types": "1",
            "acceptfocus": "false",
            "acceptfocusrule": "2",
            "above": "true",
            "aboverule": "2",
        })


if __name__ == "__main__":
    unittest.main()
