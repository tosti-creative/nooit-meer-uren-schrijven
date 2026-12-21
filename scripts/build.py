"""Build the pasteable skill and the installation zip from the same sources."""
import argparse
from html import escape
import json
import re
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "nooit-meer-uren-schrijven"
FILES = ("SKILL.md", "adapters/bronnen.md", "adapters/bestemmingen.md", "PROFIEL.md")
START = "START.txt"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8").strip()


def metadata():
    _, header, body = read(FILES[0]).split("---", 2)
    if f"name: {NAME}" not in header.splitlines():
        raise ValueError("Controleer de skillnaam.")
    match = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', header, re.M)
    if not match:
        raise ValueError("Versienummer ontbreekt.")
    return match.group(1), body.strip()


def prompt():
    version, body = metadata()
    blocks = [
        f"Gebruik de skill Nooit meer uren schrijven {version} in dit gesprek. "
        "De vier bestanden staan hieronder. Volg verwijzingen binnen deze tekst, "
        "zonder links te openen. Begin meteen in het Nederlands. Geef geen samenvatting. "
        "Ontbreekt de eindmarkering? Geef dan alleen een handmatig voorstel zonder externe acties."
    ]
    for path in FILES:
        blocks.append(f"## {path}\n\n{body if path == FILES[0] else read(path)}")
    blocks.append(f"Einde van de skill {version}. Gebruik wat ik al heb verteld. "
                  "Zonder verdere invoer vraag je alleen “Welke dag of week zal ik voor je uitzoeken?”")
    return "\n\n".join(blocks)


def start_page():
    cases = json.loads(read("evals/evals.json"))["evals"]
    titles = [
        "Een pitch tussendoor", "Eén uur voor twee campagnes", "Twee wijzigingen in Figma",
        "Een boeking zonder begintijd", "Meerwerk of retainer?", "Een gemengde agenda",
        "Akkoord met een wijziging", "Een afgebroken boeking", "Een ingesproken correctie",
        "Zes formaten voor een vaste prijs",
        "Een formulier dat vanzelf opslaat", "Eén regel via de website",
        "Een verdwenen bevestiging", "Plotseling een ander account",
    ]
    sections = []
    for case, title in zip(cases, titles, strict=True):
        number = case["id"]
        checks = "".join(f"<li>{escape(text)}</li>" for text in case["assertions"])
        sections.append(
            f'<details><summary>{number}. {escape(title)}</summary>'
            f'<p id="case{number}">{escape(case["prompt"])}</p>'
            f'<button data-copy="case{number}">Kopieer opdracht {number}</button>'
            '<span role="status"></span><details><summary>Controleer het antwoord</summary>'
            f'<ul>{checks}</ul></details></details>'
        )
    return (read("scripts/start.html").replace("@@VERSION@@", metadata()[0])
            .replace("@@CASES@@", "\n".join(sections)).replace("@@PROMPT@@", escape(prompt())))


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    (out / START).write_bytes((prompt() + "\n").encode())
    (out / "START.html").write_bytes(start_page().encode())
    # Fixed timestamps, order and UTF-8 line endings for byte-identical releases.
    with ZipFile(out / f"{NAME}.zip", "w") as archive:
        for path in (*FILES, "LICENSE"):
            entry = ZipInfo(f"{NAME}/{path}")
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, (ROOT / path).read_text(encoding="utf-8").encode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--update", action="store_true", help="Vernieuw ook START.txt in de repo.")
    args = parser.parse_args()
    version, _ = metadata()
    if args.update:
        (ROOT / START).write_bytes((prompt() + "\n").encode())
    if not (ROOT / START).is_file() or read(START) != prompt():
        parser.error("START.txt wijkt af. Gebruik python3 scripts/build.py --update")
    build(ROOT / "dist")
    print(f"{NAME} {version} · dist/START.html, dist/{START} en dist/{NAME}.zip")


if __name__ == "__main__":
    main()
