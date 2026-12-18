import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from campaigns import read_campaigns

ROOT = Path(__file__).resolve().parent


class PlannerTests(unittest.TestCase):
    def command(self, *args):
        return subprocess.run(
            [sys.executable, "campaigns.py", "examples/campaigns.csv", *args],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )

    def test_deadline_is_inclusive(self):
        output = self.command("schedule", "--through", "2027-01-15")
        self.assertEqual(output.returncode, 0)
        self.assertEqual(len(output.stdout.splitlines()), 1)
        self.assertIn("2027-01-15", output.stdout)

    def test_brief_groups_deliverables(self):
        output = self.command("brief", "STUDIO TOUR")
        self.assertEqual(output.returncode, 0)
        self.assertEqual(output.stdout.count("Deliverable:"), 2)
        self.assertNotIn("Spring review", output.stdout)

    def test_unknown_campaign_returns_an_error(self):
        output = self.command("brief", "no campaign")
        self.assertNotEqual(output.returncode, 0)
        self.assertIn("Campaign not found", output.stderr)

    def test_rejects_missing_columns(self):
        with tempfile.TemporaryDirectory() as directory:
            csv = Path(directory) / "invalid.csv"
            csv.write_text("brand,creator\nA,B\n")
            with self.assertRaises(ValueError):
                read_campaigns(csv)
