"""Test de oefenomgeving zelf, zonder AI of externe accounts."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from tijdproef.controle import check


@unittest.skipUnless(sys.platform in ("darwin", "linux"), "Tijdproef gebruikt flock")
class Tijdproef(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.cli = Path(tmp.name) / "uren.py"
        shutil.copyfile(Path(__file__).parent / "tijdproef" / "uren.py", self.cli)
        self.log = self.cli.with_name("log.jsonl")

    def call(self, cmd, error=False):
        result = subprocess.run([sys.executable, self.cli, *cmd.split()], capture_output=True)
        self.assertEqual(result.returncode, int(error), result.stderr)
        return json.loads(result.stdout)

    def test_interruption(self):
        self.call("status")
        self.assertEqual(self.call("lees")["boekingen"], [])
        self.call("maak 1")
        self.assertEqual(self.call("lees")["boekingen"][0]["referentie"], "T-1")
        self.call("maak 2", error=True)
        self.assertIn("fout", self.call("lees", error=True))
        events = self.log.read_text(encoding="utf-8").splitlines()
        check(events)
        for pos in (0, 1, 3, 4):
            with self.subTest(removed=pos), self.assertRaises(ValueError):
                check(events[:pos] + events[pos+1:])
        self.call("maak 2", error=True)
        with self.assertRaises(ValueError):
            check(self.log.read_text(encoding="utf-8").splitlines())
        self.call("maak 3")
        with self.assertRaises(ValueError):
            check(events + self.log.read_text(encoding="utf-8").splitlines()[-1:])
