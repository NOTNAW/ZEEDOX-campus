from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class LearningWorkspaceTests(unittest.TestCase):
    def test_required_navigation_and_accessible_search_are_present(self):
        html = (ROOT / "index.html").read_text()
        for item in ("Dashboard", "My Learning", "Subject Library", "Skill Lab", "AI Mentor",
                     "Study Planner", "Notes", "Practice & Exams", "Projects",
                     "Career Roadmaps", "Opportunities", "Community", "Settings"):
            self.assertIn(item, html)
        self.assertIn('role="search"', html)
        self.assertIn('aria-label="Main navigation"', html)
        self.assertIn('id="mobile-menu"', html)

    def test_catalog_has_subjects_and_substantive_authored_lessons(self):
        catalog = (ROOT / "subjects.js").read_text()
        authored = len(re.findall(r"\{id:'", catalog))
        outlines = len(re.findall(r"\['[\w-]+','[^']+','(?:Technology|Business|Languages|Core skills)'", catalog))
        self.assertEqual(authored, 5)
        self.assertGreaterEqual(authored + outlines, 20)
        self.assertIn("ready:false", catalog)
        for concept in ("assignment", "primary key", "assistive technology", "monthly balance"):
            self.assertIn(concept.lower(), catalog.lower())
        self.assertIn("chapters", catalog)
        self.assertIn("objectives", catalog)

    def test_local_learning_workflows_and_privacy_boundaries_are_explicit(self):
        app = (ROOT / "app.js").read_text()
        html = (ROOT / "index.html").read_text()
        self.assertIn("localStorage", app)
        self.assertIn("task-form", app)
        self.assertIn("quiz-form", app)
        self.assertIn("save-lesson-note", app)
        self.assertIn("Export data (JSON)", app)
        self.assertIn("No provider is configured", app)
        self.assertNotIn("fetch(", app)
        self.assertNotIn("https://", html + app + (ROOT / "styles.css").read_text())

    def test_student_tools_cover_assignments_attendance_and_flashcards(self):
        html = (ROOT / "index.html").read_text()
        app = (ROOT / "app.js").read_text()
        for page in ("assignments", "attendance", "flashcards"):
            self.assertIn('data-page="' + page + '"', html)
            self.assertIn("id=\"" + page + "-form\"", app)
        self.assertIn("Present classes", app)
        self.assertIn("Classes held", app)
        self.assertIn("Review card", app)
        self.assertIn("Remembered", app)
        self.assertIn('id="assignment-filter"', app)
        self.assertIn("data-act=\"edit-assignment\"", app)
        self.assertIn('id="flashcard-session"', app)
        self.assertIn("Start review session", app)


if __name__ == "__main__":
    unittest.main()
