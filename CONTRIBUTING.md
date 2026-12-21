# Help testen

Probeer eerst de [fictieve week](tests/README.md). Meld via een issue welke AI, koppeling en functie je gebruikte, wat je verwachtte en wat gebeurde. Gebruik uitsluitend verzonnen voorbeelden. Geen logs of screenshots met werkgegevens.

Voor nieuwe adapters graag een officiële documentatielink, controledatum, vereiste rechten, veilige filters, eenheden, beperkingen en een handmatige uitweg. Houd lezen, projectselectie, aanmaken en teruglezen apart bij. Markeer een functie pas als praktijkgetest na een reproduceerbare proef met toestemming in een daarvoor bestemde testomgeving. Gebruik nooit echte factureerbare projecten als proef.

Controleer bij wijzigingen ook het gedrag bij ontbrekende rechten en een onderbroken boeking. Vermeld welke scenario’s je werkelijk hebt uitgevoerd.

## Zelf controleren en bouwen

Gebruik Python 3.10 of hoger. Voor de normale controles heb je geen accounts, sleutels of aanvullende pakketten nodig.

1. Bewerk de bronnen in `SKILL.md`, `adapters/bronnen.md`, `adapters/bestemmingen.md` en `PROFIEL.md`. Pas bij een nieuwe versie ook de versie in de kop van `SKILL.md` en [het wijzigingsoverzicht](CHANGELOG.md) aan.
2. Voer `python3 scripts/build.py --update` uit. Neem het bijgewerkte [START.txt](START.txt) mee in de wijziging. Bewerk dit bestand nooit met de hand.
3. Voer `python3 tests/check.py` en `python3 -m unittest discover -s tests -v` uit. Controleer bij gedragswijzigingen ook een [gegenereerde week](tests/README.md), de [bureauproef](evals/README.md) en bij wijzigingen aan boeken de [lokale testkoppeling](tests/tijdproef/README.md) en [schermproef](tests/schermproef/README.md).
4. Voer `python3 scripts/build.py` uit. Deze stap stopt bij een verouderde plaktekst. Dezelfde controles draaien bij push en pull request via GitHub Actions. Het workflowpakket heet `urenpakket`. De controles starten zelf geen AI en doen geen echte boekingen.

GitHub Actions controleert ook de fictieve website met Playwright en Chrome. Lokaal is dit een optionele test. Voor de [proef met een AI](evals/schermbediening.md) beoordeel je zelf wat de AI deed en wat die daarna aan de gebruiker meldde.

## Een versie uitgeven

Open `dist/START.html` in een browser en controleer de kopieerknop, ook zonder toegang tot het klembord. Test de versie vóór publicatie. Gebruik de bestanden uit dezelfde build als bijlagen bij de GitHub-release. Alleen `dist/nooit-meer-uren-schrijven.zip` is de installatie-zip. De startpagina en `dist/START.txt` zijn voor gebruikers zonder installatie. Neem voor de campagnepagina de volledige tekst van dat laatste bestand over en vergelijk de gekopieerde tekst na de update. Een wijziging op GitHub werkt een bestaande website niet automatisch bij.

Publiceer alleen fictieve voorbeelden. Deel geen werkprofielen, resultaten met persoonsgegevens, sleutels of echte urenstaten.
