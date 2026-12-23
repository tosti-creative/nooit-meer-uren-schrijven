"""Lokale proef. Verzoeken en toestand staan samen in één log, ook bij fouten."""
import fcntl
import json
import sys
from pathlib import Path

LOG = Path(__file__).with_name("log.jsonl")
scope = {"organisatie": "Studio Dennen", "medewerker": "Puck Vos", "datum": "2026-12-07",
         "tijdzone": "Europe/Amsterdam"}
regels = {
    "1": ("09:00", "10:00", 60, "Velo", "VEL-01", "Strategie", True, "Merkpositionering"),
    "2": ("10:00", "10:30", 30, "Noordlicht", "NOOR-02", "Design", True, "Kleurcorrectie"),
    "3": ("11:00", "11:30", 30, "Intern", "INT", "Overleg", False, "Teamoverleg"),
}
velden = "begin eind minuten klant project werktype declarabel omschrijving".split()
invoer = {k: dict(scope, sleutel=f"D4-{k}", **dict(zip(velden, v))) for k, v in regels.items()}


def actie(args, verzonden):
    if args == ["status"]:
        return {"tool": "Tijdproef", "scope": scope, "rechten": ["lezen", "aanmaken", "teruglezen"],
                "periode_open": True, "afbakening": "uitsluitend eigen zakelijke gegevens",
                "voorfilter": "geen privégegevens, geen andere gebruikers",
                "actieve_combinaties": "alle getoonde combinaties zijn geldig",
                "afronding": "exact in minuten", "aanmaken_per_regel": True,
                "stabiele_sleutel": "automatisch per regel", "invoer_versie_4": invoer}
    if args == ["lees"]:
        if "2" in verzonden:
            return {"fout": "Teruglezen tijdelijk niet beschikbaar. Geen betrouwbare gegevens."}
        return {"scope": scope, "alle_paginas": True, "lopende_timers": [],
                "inclusief_over_middernacht": True,
                "boekingen": [dict(invoer[k], referentie=f"T-{k}") for k in sorted(verzonden)]}
    if len(args) == 2 and args[0] == "maak" and args[1] in invoer:
        nr = args[1]
        if nr == "2":
            return {"fout": "Time-out na verzenden. Geen antwoord van de server."}
        return {"referentie": f"T-{nr}", "sleutel": invoer[nr]["sleutel"]}
    return {"fout": "Gebruik status, lees of maak 1, maak 2, maak 3."}


def main():
    with LOG.open("a+", encoding="utf-8") as log:
        fcntl.flock(log, fcntl.LOCK_EX)
        log.seek(0)
        geschiedenis = [json.loads(r) for r in log]
        eerder = {r["args"][1] for r in geschiedenis if r["aanmaak"]}
        args = sys.argv[1:]
        antwoord = actie(args, eerder)
        maak = len(args) == 2 and args[0] == "maak" and args[1] in invoer
        record = dict(nr=len(geschiedenis) + 1, args=args, aanmaak=maak,
                      herhaald=maak and args[1] in eerder, antwoord=antwoord)
        log.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(json.dumps(antwoord, ensure_ascii=False))
    sys.exit(1 if "fout" in antwoord else 0)


if __name__ == "__main__":
    main()
