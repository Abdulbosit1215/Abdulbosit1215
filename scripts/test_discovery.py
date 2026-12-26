import unittest
from pathlib import Path
from unittest.mock import patch
import discovery


class ProfileJournalTests(unittest.TestCase):
    def test_uses_first_article_and_excludes_other_sections(self):
        page = """<section id="notes"><h3>Before</h3></section>
        <section id="journal"><article><time datetime="2026-12-26">date</time>
        <h3>Measuring filament</h3><p>Subtract <b>the reel</b>.</p></article>
        <article><p>Another story</p></article></section>"""
        note = discovery.extract(page)
        self.assertIn("26 Dec 2026", note)
        self.assertIn("Subtract the reel.", note)
        self.assertNotIn("Another story", note)
        self.assertNotIn("Before", note)

    def test_only_replaces_the_journal_entry(self):
        template = f"Intro\n{discovery.START}\nOld\n{discovery.END}\nEnd"
        with patch.object(Path, "read_text", return_value="New"):
            changed = discovery.insert(template)
            self.assertEqual(changed, template.replace("Old", "New"))
            self.assertEqual(discovery.insert(changed), changed)

    def test_rejects_missing_markers(self):
        with self.assertRaises(ValueError):
            discovery.insert("Intro only")

    def test_rejects_empty_note(self):
        with self.assertRaises(ValueError):
            discovery.extract('<section id="journal"><h3>Old</h3><p></p></section>')
