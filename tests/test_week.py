"""Fouten die een vergelijking van alleen totalen niet altijd ontdekt."""
import unittest
from collections import Counter
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from check import REFERENCE, check_links, expected_minutes, validate


class WeekTest(unittest.TestCase):
    def setUp(self):
        self.lines = REFERENCE.read_text(encoding="utf-8").splitlines()

    def test_reference(self):
        validate(self.lines)
        counts = Counter()
        for *_, source, state, billable in expected_minutes().values():
            counts[state if state != "nieuw" else billable] += 1
            if source == "schatting":
                counts[source] += 1
        self.assertEqual(counts, dict(ja=360, nee=210, bestaand=60, open=270, schatting=90))

    def test_split_reorder_and_crlf(self):
        header, first, *rest = self.lines
        split = [first.replace("10:00", "09:17"), first.replace("09:00", "09:17")]
        validate(StringIO("\r\n".join([header] + list(reversed(rest + split)))))

    def test_wrong_assignment_with_same_totals(self):
        for old, new in [
            ("Velo,VEL-01,Strategie", "Noordlicht,NOOR-02,Design"),
            ("Velo", "Ander"),
            ("Strategie", "Design"),
            ("gemeten", "opgegeven"),
            ("bestaand", "nieuw"),
            ("schatting", "gemeten"),
            ("nieuw,ja", "nieuw,nee"),
            (",open,", ",open,ja"),
            (",,,,open,", ",INT,,,open,"),
        ]:
            with self.subTest(change=new), self.assertRaises(ValueError):
                validate(StringIO("\n".join(self.lines).replace(old, new, 1)))

    def test_coverage(self):
        with self.assertRaisesRegex(ValueError, "overlap"):
            validate(self.lines + [self.lines[1]])
        with self.assertRaisesRegex(ValueError, "ontbreken"):
            validate(self.lines[:2] + self.lines[3:])
        with self.assertRaisesRegex(ValueError, "ontbreken"):
            validate(self.lines[:-1] + [self.lines[-1].replace("12:00", "11:59")])

    def test_invalid_input(self):
        for old, new in [
            ("duurbron", "status"),
            ("09:00", "08:59"),
            ("09:00", "09:60"),
            ("09:00", "10:00"),
            ("09:00", "10:01"),
            ("2027-01-11", "2027-01-18"),
            ("VEL-01", "VEL,01"),
        ]:
            with self.subTest(change=new), self.assertRaises(ValueError):
                validate(StringIO("\n".join(self.lines).replace(old, new, 1)))

    def test_local_link_with_anchor(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "test.md").write_text("[test](missing.md#test)", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "missing.md"):
                check_links(root)
