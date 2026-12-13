import datetime as dt
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from scripts import search


class Notebook(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        override = patch.object(search, "ROOT", root)
        override.start()
        self.addCleanup(override.stop)
        (root / "2026").mkdir()
        self.note = root / "2026/test.md"
        self.note.write_text(
            f"""# Light — dusk
<!-- inspo: {dt.date.today()} | lighting,motion | threejs | Tested | Compare firelight reflections. -->
[Creator](https://example.org)
```sh
# Keep this comment
```
### Light — dusk
<!-- inspo: 2020-01-01 | motion,shaders | glsl | Report | Track ripples. -->
A moving grid.
## Other
<!-- inspo: 2020-01-01 | materials | - | Study | Compare reflections. -->
Stone
""",
            encoding="utf-8",
        )

    def query(self, *args):
        output = io.StringIO()
        with patch("sys.argv", ["search", "--json", *args]), redirect_stdout(output):
            search.main()
        return json.loads(output.getvalue())

    def test_ranking_and_read(self):
        hits = self.query("firelight reflections")
        self.assertEqual(len(hits), 2)
        self.assertNotIn("body", hits[0])
        self.assertEqual(hits[0]["ref"], "2026/test.md#light--dusk")
        body = self.query("--read", hits[0]["ref"])["body"]
        self.assertIn("Creator", body)
        self.assertIn("Keep this comment", body)
        self.assertNotIn("moving grid", body)
        self.assertEqual(self.query("grid")[0]["ref"], "2026/test.md#light--dusk-1")

    def test_filters(self):
        self.assertEqual(len(self.query("--recent", "7")), 1)
        self.assertEqual(len(self.query("--topic", "motion", "--tool", "glsl")), 1)
        self.assertEqual(self.query("unrelated"), [])
        self.assertEqual(len(self.query("--surprise", "--limit", "2")), 2)
        self.assertEqual(
            [r["title"] for r in self.query("--explore", "ripples")],
            ["Light — dusk", "Light — dusk"],
        )

    def test_rebuild(self):
        rows = list(search.catalog())
        search.indexes(rows, False)
        search.indexes(rows, True)
        with self.assertRaises(SystemExit):
            search.indexes(rows[:1], True)
        search.indexes(rows[:1], False)
        self.assertFalse((search.ROOT / "tools/glsl.md").exists())

    def test_bad_metadata(self):
        with self.assertRaises(ValueError):
            list(
                search.sections("test.md", "# Heading\n<!-- inspo: missing fields -->")
            )
