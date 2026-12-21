"""Controleer wat mensen werkelijk installeren of plakken."""
import json
import re
import unittest
from html import unescape
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from scripts import build


class PackageTests(unittest.TestCase):
    def test_metadata(self):
        header = build.read("SKILL.md").split("---", 2)[1]
        self.assertRegex(build.NAME, r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertLessEqual(len(build.NAME), 64)
        self.assertRegex(header, r"(?m)^description: [^\n]{1,1024}$")
        self.assertIn("license: MIT", header)
        self.assertIn(build.metadata()[0], build.read("CHANGELOG.md"))

    def test_one_source(self):
        text = build.prompt()
        self.assertEqual(text, build.read("START.txt"))
        self.assertEqual(text.count(build.metadata()[1]), 1)
        for file in build.FILES[1:]:
            self.assertEqual(text.count(build.read(file)), 1)
        page = build.start_page()
        self.assertEqual(unescape(re.search(r"<textarea[^>]*>(.*?)</textarea>", page, re.S)[1]), text)
        cases = json.loads(build.read("evals/evals.json"))["evals"]
        self.assertEqual(page.count("<button data-copy="), 1 + len(cases))
        for case in cases:
            i = case["id"]
            self.assertIn(f'data-copy="case{i}"', page)
            self.assertIn(case["prompt"], unescape(page))
        self.assertNotIn("@@", page)

    def test_package(self):
        with TemporaryDirectory() as folder:
            out = Path(folder)
            build.build(out)
            path = out / (build.NAME + ".zip")
            first = path.read_bytes()
            build.build(out)
            self.assertEqual(first, path.read_bytes())
            with ZipFile(path) as archive:
                files = ["SKILL.md", "adapters/bronnen.md", "adapters/bestemmingen.md",
                         "PROFIEL.md", "LICENSE"]
                self.assertEqual(archive.namelist(), [f"{build.NAME}/{file}" for file in files])
                for file in files:
                    data = archive.read(f"{build.NAME}/{file}").decode()
                    self.assertEqual(data, (build.ROOT / file).read_text(encoding="utf-8"))

    def test_critical_instructions_present(self):
        # Alleen een vangnet tegen het per ongeluk verwijderen van afspraken.
        for rule in [
            "Alleen een ondubbelzinnig akkoord van deze gebruiker op dit laatste overzicht telt.",
            "Bij **elke wijziging** van inhoud, selectie of bestemming vervalt het akkoord.",
            "Geplande taken mogen uitsluitend voorbereiden, nooit boeken.",
            "Blokkeer deze regel voor boeken én export.",
            "vóór het ophalen",
        ]:
            with self.subTest(rule=rule):
                self.assertIn(rule, build.prompt())

    def test_screen_instructions(self):
        skill = build.metadata()[1]
        route = build.read("adapters/bestemmingen.md")
        self.assertIn("Vóór boekingsakkoord nooit velden invullen.", skill)
        self.assertIn("Dat geldt ook bij een andere route.", skill)
        for text in ("vóór schermtoegang", "zelf inloggen", "automatisch tussentijds opslaan",
                     "Klik precies één keer", "Haal de eigen urenstaat opnieuw op.",
                     "Geen tweede klik", "nooit boekingsakkoord"):
            with self.subTest(text=text):
                self.assertIn(text, route)
