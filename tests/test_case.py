"""Offline regression tests and deliberately corrupted copies. No network."""

import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import verify as case
from scripts import sources


class TestEvidence(unittest.TestCase):
    def test_angles(self):
        for a in (0, 0.3, 90, 180):
            self.assertAlmostEqual(
                case.gap(case.unit(0, 0), case.unit(a, 0)), a, places=8
            )
        with self.assertRaises(ValueError):
            case.gap((float("nan"), 0, 0), (1, 0, 0))

    def test_report(self):
        result = case.verify()
        self.assertEqual(
            result, json.loads((case.EVIDENCE / "expected.json").read_text())
        )
        self.assertEqual(
            case.report(result) + "\n", (case.EVIDENCE / "expected.txt").read_text()
        )
        self.assertAlmostEqual(
            result["to_reported_direction_1872_deg"]["60"], 0.493, places=3
        )
        self.assertEqual(result["glyph"], "requires visual inspection")
        self.assertEqual(result["height"], "undetermined")

    def test_cli(self):
        answer = subprocess.check_output(
            [sys.executable, "-B", str(ROOT / "verify.py"), "--json"],
            cwd=ROOT / "scripts",
            text=True,
        )
        self.assertEqual(json.loads(answer), case.verify())

    def test_corrupt_data(self):
        tests = [
            ("hipparcos.csv", "28734", "36046"),
            ("epochs.csv", "109.444803", "89.085836"),
            ("british-1845.csv", "24.37", "34.37"),
            ("hyg-subset.csv", "6.068671", "6.168671"),
            ("comparison.csv", "0.907091\n", "0.709071\n"),
        ]
        for name, old, new in tests:
            with self.subTest(table=name), tempfile.TemporaryDirectory() as path:
                temp = Path(path) / "copy"
                shutil.copytree(case.EVIDENCE, temp)
                p = temp / name
                data = p.read_text(encoding="utf-8")
                self.assertIn(old, data)
                p.write_text(data.replace(old, new, 1), encoding="utf-8")
                with self.assertRaises(ValueError):
                    case.verify(temp)

    def test_table_missing(self):
        with tempfile.TemporaryDirectory() as path, self.assertRaises(OSError):
            case.verify(Path(path))

    def test_source_guard(self):
        with self.assertRaises(ValueError):
            sources.check("hyg", case.EVIDENCE / "hipparcos.csv")
        with self.assertRaises(ValueError):
            sources.get("file:///unused")

    def test_interactive_data(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        data = json.loads(
            re.search(
                r'<script id="sky-data" type="application/json">(.*?)</script>', page
            ).group(1)
        )
        self.assertEqual(len(data), len(case.YEARS))
        self.assertNotIn("fetch(", page)
        for r in case.table(case.EVIDENCE / "epochs.csv"):
            self.assertEqual(
                data[str(int(float(r["year"])))][r["flam"]],
                [float(r["ra"]), float(r["dec"])],
            )

    def test_sirks(self):
        pairs = case.table(case.EVIDENCE / "sirks-pairs.csv")
        self.assertEqual(len(pairs), 12)
        west = {
            int(r["group"])
            for r in pairs
            if (float(r["longitude_a_arcmin_e"]) - float(r["longitude_b_arcmin_e"]))
            * (float(r["ra_a_deg"]) - float(r["ra_b_deg"]))
            < 0
        }
        self.assertEqual(west, {8, 9})
        witness = next(r for r in pairs if r["group"] == "12")
        self.assertEqual(witness["site_a"], "St. Leonards")
        self.assertEqual(
            (float(witness["ra_a_deg"]), float(witness["dec_a_deg"])),
            (15 * (7 + 20 / 60), 28),
        )

    def test_relative_links(self):
        for path in ROOT.rglob("*.md"):
            if any(p in path.parts for p in [".git", ".venv", "downloads"]):
                continue
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if link.startswith(("https://", "#")):
                    continue
                target = (path.parent / unquote(link.split("#")[0])).resolve()
                self.assertTrue(
                    target.is_file() and ROOT in target.parents, str(target)
                )

    def test_fingerprints(self):
        items = (case.EVIDENCE / "checksums.sha256").read_text().splitlines()
        self.assertGreater(len(items), 12)
        for item in items:
            expected, path = item.split("  ", 1)
            self.assertEqual(
                expected, hashlib.sha256((ROOT / path).read_bytes()).hexdigest(), path
            )


if __name__ == "__main__":
    unittest.main()
