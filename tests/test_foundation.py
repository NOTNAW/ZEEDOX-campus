from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class FoundationTests(unittest.TestCase):
    def test_shell_has_accessible_navigation_and_locale_controls(self):
        html = (ROOT / "index.html").read_text()
        self.assertIn('href="#main"', html)
        self.assertIn('aria-label="Main navigation"', html)
        for locale in ("en", "hi", "gu"):
            self.assertIn(f'<option value="{locale}"', html)

    def test_future_features_are_explicitly_not_available(self):
        html = (ROOT / "index.html").read_text()
        app = (ROOT / "app.js").read_text()
        self.assertIn("not available yet", html)
        self.assertIn("no courses, progress, jobs, or AI answers", html)
        self.assertIn("learnTitle", app)

    def test_frontend_has_no_external_runtime_or_credential_dependency(self):
        html = (ROOT / "index.html").read_text()
        css = (ROOT / "styles.css").read_text()
        app = (ROOT / "app.js").read_text()
        self.assertNotIn("https://", html + css + app)
        self.assertIn("localStorage", app)
        self.assertNotIn("fetch(", app)


if __name__ == "__main__":
    unittest.main()
