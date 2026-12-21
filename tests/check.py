"""Controleer de fictieve bureauweek en lokale Markdown-links, zonder netwerk."""
import argparse
import csv
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ROOT / "tests/week.csv"
HEADER = "datum,begin,eind,klant,project,werktype,duurbron,registratie,declarabel".split(",")

# De feiten komen uit de opdracht in tests/README.md. Ook week.csv is testinvoer.
VELO = ("Velo", "VEL-01", "Strategie", "gemeten", "nieuw", "ja")
DESIGN = ("Noordlicht", "NOOR-02", "Design", "opgegeven", "nieuw", "ja")
INTERN = ("Intern", "INT", "Overleg", "opgegeven", "nieuw", "nee")
OPEN = ("", "", "", "", "open", "")

# Elk blok loopt vanaf de vorige grens tot de aangegeven minuut na 09.00.
SCHEDULE = {
    "2027-01-11": [(60, VELO), (120, OPEN), (180, INTERN)],
    "2027-01-12": [
        (60, ("Velo", "VEL-01", "Strategie", "gemeten", "bestaand", "ja")),
        (150, ("Noordlicht", "NOOR-02", "Design", "schatting", "nieuw", "ja")),
        (180, OPEN),
    ],
    "2027-01-13": [(90, INTERN), (180, DESIGN)],
    "2027-01-14": [(180, OPEN)],
    "2027-01-15": [
        (120, ("Velo", "VEL-01", "Strategie", "opgegeven", "nieuw", "ja")),
        (180, INTERN),
    ],
}


def expected_minutes():
    expected = {}
    for day, blocks in SCHEDULE.items():
        start = 0
        for end, fields in blocks:
            for offset in range(start, end):
                expected[day, 9 * 60 + offset] = fields
            start = end
    return expected


def minute(value):
    if not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", value):
        raise ValueError("gebruik een geldige tijd in de vorm HH:MM")
    return int(value[:2]) * 60 + int(value[3:])


def validate(source):
    reader = csv.reader(source, strict=True)
    if next(reader, None) != HEADER:
        raise ValueError("verwachte kopregel: " + ",".join(HEADER))
    expected = expected_minutes()
    seen = set()
    for row in reader:
        line = reader.line_num
        if len(row) != len(HEADER):
            raise ValueError(f"regel {line} heeft niet precies {len(HEADER)} velden")
        day, start, end = row[:3]
        if day not in SCHEDULE:
            raise ValueError(f"regel {line} valt buiten de testweek")
        a, b = minute(start), minute(end)
        if not 9 * 60 <= a < b <= 12 * 60:
            raise ValueError(f"regel {line} heeft geen geldig blok binnen 09.00–12.00")
        for t in range(a, b):
            slot = (day, t)
            if slot in seen:
                raise ValueError(f"overlap op regel {line}")
            seen.add(slot)
            for column, value, target in zip(HEADER[3:], row[3:], expected[slot]):
                if value != target:
                    raise ValueError(f"regel {line}, {day} om {t//60:02}:{t%60:02}: {column} wijkt af")
    if len(seen) != 900:
        raise ValueError(f"{900 - len(seen)} minuten ontbreken, neem ook open blokken op")


def check_links(root):
    for file in root.rglob("*.md"):
        if any(p.startswith(".") and p != ".github" for p in file.relative_to(root).parts):
            continue
        for link in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding="utf-8")):
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path:
                continue
            if not (file.parent / unquote(url.path)).exists():
                raise ValueError(f"ontbrekende lokale link in {file.relative_to(root)}: {link}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, help="modelantwoord voor de vaste weekproef")
    args = parser.parse_args()
    try:
        for path in [REFERENCE] + ([args.csv] if args.csv else []):
            with path.open(encoding="utf-8-sig", newline="") as source:
                validate(source)
            print(f"{path.name} klopt voor alle 900 minuten.")
        check_links(ROOT)
        print("Lokale links gecontroleerd.")
    except (ValueError, OSError, csv.Error) as error:
        print(f"Controle mislukt: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
