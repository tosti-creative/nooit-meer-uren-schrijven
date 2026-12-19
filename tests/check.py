"""Check the synthetic week and local Markdown links without network access."""
import csv
import re
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def minutes(value):
    hour, minute = map(int, value.split(":"))
    assert 0 <= hour < 24 and 0 <= minute < 60
    return hour * 60 + minute


def totals(rows):
    occupied = set()
    counts = Counter()
    for day, start, end, project, status, billable in rows:
        a, b = minutes(start), minutes(end)
        assert day in ("ma", "di", "wo", "do", "vr") and 540 <= a < b <= 720
        slots = {(day, m) for m in range(a, b)}
        assert occupied.isdisjoint(slots), "overlap"
        occupied.update(slots)
        if status == "open":
            assert not project and not billable
            counts["open"] += b - a
            continue
        assert project and billable in ("ja", "nee")
        assert status in ("bestaand", "gemeten", "opgegeven", "schatting")
        counts["bestaand" if status == "bestaand" else billable] += b - a
        if status == "schatting":
            counts["schatting"] += b - a
    assert len(occupied) == 900
    return counts


with (root / "tests/week.csv").open(encoding="utf-8") as source:
    rows = list(csv.reader(source))[1:]
assert totals(rows) == dict(ja=360, nee=210, bestaand=60, open=270, schatting=90)
for invalid in (rows + rows[:1], rows[1:], [rows[1][:-1] + ["ja"]] + rows[:1] + rows[2:]):
    try:
        totals(invalid)
    except AssertionError:
        continue
    raise ValueError("Invalid fixture accepted")
for file in root.rglob("*.md"):
    for link in re.findall(r'\]\(([^)#]+)\)', file.read_text()):
        if "://" not in link:
            assert (file.parent / link).exists(), link
print("Referentieweek, drie foutgevallen en lokale links geslaagd.")
