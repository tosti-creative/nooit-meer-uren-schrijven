# Nooit meer uren schrijven

Vertel in je eigen woorden waar je aan hebt gewerkt. Je AI maakt een urenvoorstel per klant en project, rekent onderbrekingen mee en vraagt wat nog onduidelijk is. Voor één medewerker of freelancer bij een creatief bureau of mediabureau.

**[Open de volledige skill om te kopiëren](START.txt)** · [Zelf testen](evals/README.md) · [Wat is er getest?](evals/schermbediening.md)

## Begin in één minuut

1. Open [START.txt](START.txt) en kies rechtsboven **Copy raw file** of kopieer de volledige tekst.
2. Plak die in een nieuw gesprek in ChatGPT, Claude of Gemini. Gebruik voor echt werk een AI-omgeving die je bureau goedkeurt.
3. Vertel welke dag of week je wilt doen. Typ of dicteer wat je nog weet. Je kunt zonder koppelingen beginnen.

Probeer bijvoorbeeld dit fictieve bericht.

> Ik werkte maandag 7 december 2026 van negen tot twaalf aan strategie voor Velo. O wacht, ik dacht tussendoor een halfuur mee over onze eigen pitch. Ik weet niet meer hoe laat. Geef me alleen de duur per project.

| Project | Duur |
|---|---:|
| Velo · Strategie | 2 uur 30 min |
| Interne pitch | 30 min |

Het precieze tijdstip van de pitch mag onbekend blijven. Wil je urentool een begin- en eindtijd? Dan moet je die eerst aanvullen.

## Je agenda, mail of andere tools gebruiken

Je kunt in één zin aangeven wat je gebruikt. Bijvoorbeeld “Doe gisteren. Ik gebruik Outlook, Teams, Figma en Simplicate.” Kies zelf welke zakelijke bronnen de AI voor die periode mag lezen. De skill slaat een bron over als privégegevens vooraf onvoldoende uit te sluiten zijn. Deel dan alleen de benodigde tijden en projectcodes. [Zo werkt de bronselectie](adapters/bronnen.md).

Je krijgt een overzicht met bestaande uren, nieuwe voorstellen, schattingen en open vragen. Corrigeer in gewone taal. Bij twee campagnes voor dezelfde klant kan het totaal zeker zijn terwijl de verdeling nog open is.

## Kan de AI het ook voor me invoeren?

Ja, als je AI en je urentool dat kunnen en je bureau het toestaat. **Alleen jij geeft akkoord op het laatste genummerde overzicht.** Bij een wijziging krijg je een nieuw voorstel.

1. **Via een koppeling.** De AI controleert of de verbinding met je urentool geschikt is om je eigen uren te lezen, toe te voegen en te controleren.
2. **Via de website (computer use).** Ontbreekt een geschikte koppeling? Als je AI één tabblad kan bedienen, log je zelf in en open je je eigen urenstaat. Je geeft eerst toestemming om die te bekijken. Pas na jouw aparte akkoord op het voorstel mag de AI de regels invullen. De AI slaat elke regel afzonderlijk op en haalt je urenstaat na elke boeking opnieuw op.
3. **Zelf overnemen.** Je kunt altijd een kopieerlijst of CSV vragen. Controleer die op eerdere registraties. Dit is ook de uitweg als het formulier tijdens het typen al opslaat of de hele week tegelijk indient.

Je kunt bijvoorbeeld zeggen “Ik gebruik Teamleader zonder koppeling. Kun je via de website helpen? Laat me eerst zien wat je wilt boeken.” De skill zelf geeft je AI geen toegang tot je browser. Deel nooit een wachtwoord of inlogcode.

Bij een storing stopt de AI. Onzekere regels blijven buiten nieuwe invoer en export totdat duidelijk is wat er is opgeslagen. [Lees alle afspraken over boeken](adapters/bestemmingen.md).

## Bewaren voor de volgende keer

- **ChatGPT, Claude en Gemini.** Waar ondersteund kun je [START.txt](START.txt) in een persoonlijk Project of een eigen Gem bewaren. Geef als instructie “Gebruik START.txt wanneer ik mijn uren wil voorbereiden.” Probeer in een nieuw gesprek “Doe gisteren”. Een gewone chat geldt voor dat gesprek.
- **Eigen skill installeren.** Ondersteunt je AI skill-uploads, zoals bepaalde Claude-omgevingen? Gebruik `nooit-meer-uren-schrijven.zip` uit het [versiepakket](https://github.com/tosti-creative/nooit-meer-uren-schrijven/releases) zodra het beschikbaar is. De algemene GitHub-download bevat ook ontwikkelbestanden. Blijf bij de plaktekst als je geen installatieoptie ziet.
- **Codex en Cursor.** Open de map als project en vraag de agent [SKILL.md](SKILL.md) met de twee bijlagen in `adapters/` te gebruiken. Installeer desgewenst via de skillfunctie van je omgeving.
- **Persoonlijke voorkeuren.** Bewaar een [profiel](PROFIEL.md) privé. Met aparte toestemming kun je hoogstens vier weken eigen uren als voorbeeld gebruiken. Een geplande taak kan alleen voorbereiden als je platform dit ondersteunt.

Kan je AI GitHub zelf lezen? Stuur dan “Lees START.txt in https://github.com/tosti-creative/nooit-meer-uren-schrijven en gebruik die instructies voor mijn uren. Zeg het als je het bestand niet kunt openen.” Plak bij problemen zelf de tekst.

## Wat is er getest?

| Onderdeel | Status |
|---|---|
| Voorstel uit eigen invoer | [Tien fictieve praktijksituaties en een referentieweek in 1.0](evals/resultaten.md) |
| Projectcontrole en herstel | [Lokale simulatie van een urentool](tests/tijdproef/README.md) |
| Website bedienen | [Schermproef in Chromium en vier aanvullende praktijkvragen in 1.1](evals/schermbediening.md) |
| Zakelijke koppelingen | [Acht urentools en CSV](adapters/bestemmingen.md). Live toegang en specifieke importformaten zijn niet geverifieerd. |

De skill bevat instructies. Je AI-platform en je werkgever bepalen welke gegevens en acties technisch toegankelijk zijn. Een prompt kan schrijfrechten niet afdwingen of blokkeren. Gebruik alleen-lezen als je boekingen technisch wilt uitsluiten. Controleer schattingen vóór je iets overneemt.

[Privacy](PRIVACY.md) · [Bijdragen en bouwen](CONTRIBUTING.md) · [Wijzigingen](CHANGELOG.md) · [MIT-licentie](LICENSE)

Een open-source initiatief van [Tosti Creative](https://tosticreative.com) voor de creatieve industrie.
