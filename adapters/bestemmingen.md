# Bestemmingen en boekingscontrole

Alle onderstaande producten zijn **ongeverifieerd** voor live gebruik. De tabel noemt controlepunten voor de beschikbare integratie. Het zijn geen API-veldnamen of garanties. Gebruik uitsluitend de door het platform aangeboden acties en hun actuele schema. Installeer geen externe brug op eigen initiatief.

| Urentool | Te controleren in de eigen omgeving |
|---|---|
| Teamleader Orbit | Project, activiteit, medewerker en periode via beschikbare MCP |
| Teamleader Focus | Projectkoppeling, werktype en duureenheid via geautoriseerde API-integratie of beoordeelde community-MCP |
| Simplicate | Geldige combinatie van project, dienst en uursoort |
| Gripp | Opdracht, uursoort en beschikbare eigen integratie |
| Harvest | Project, taak en invoer als duur of tijdvak |
| Toggl Track | Werkruimte, project, declarabiliteit en gestopte registratie |
| Clockify | Werkruimte, project, taak en tijdzone |
| Timely | Eerdere suggesties versus definitieve registraties |

## Beslis per sessie

1. Controleer zonder proefboeking welke acties, verplichte velden, eenheden en rechten beschikbaar zijn. Verifieer medewerker en organisatie. Geen wachtwoorden in chat. Geen onbevestigde verbinding, verzonnen URL of alternatieve actie bij geweigerde toegang.
2. Haal eigen bestaande registraties volledig op vóór het voorstel en opnieuw na expliciet akkoord. Controleer ook lopende timers en registraties die over middernacht lopen. Vergelijk tijdvakken over alle projecten heen. Controleer bij alleen duur ook dag, project, taak, duur en omschrijving. Leg twijfel voor. Nooit zelf bestaande uren overschrijven.
3. Bij ontbrekende leesrechten, onvolledige resultaten, gesloten periode, ontbrekende velden of onduidelijke eenheid geen directe boeking. Toon wat ontbreekt. Bij gewijzigde gegevens vervalt het akkoord. Herbereken en laat opnieuw beoordelen.
4. Maak alleen de exact goedgekeurde regels aan, één voor één. Gebruik een stabiele sleutel per goedgekeurde regel als de koppeling dubbele verzoeken daarmee kan voorkomen. Controleer de teruggelezen registratie inclusief datum, project, duur en declarabiliteit. Houd bevestigde regels en hun referenties bij binnen de sessie.
5. Stop bij fout of onzekere uitkomst. Controleer opnieuw via lezen. Meld afzonderlijk bevestigd, mislukt, onzeker en nog niet geprobeerd. Een time-out kan betekenen dat de regel al bestaat. Nooit blind herhalen of automatisch terugdraaien. Onzekere regels blijven geblokkeerd tot opheldering. Voor een resterende selectie opnieuw een overzicht en akkoord.
6. Rapporteer alleen aantoonbaar geboekte totalen. Een verzoek versturen is geen bevestiging.

## Handmatig

Geef per dag alleen nieuwe opgeloste regels in invoervolgorde. Vermeld schattingen in het controleoverzicht. Waarschuw als bestaande uren niet gecontroleerd zijn. Vraag bij een specifiek importformaat om een leeg sjabloon. Onderstaand algemeen formaat is geen gegarandeerd importformaat.

```csv
datum,start,eind,duur_minuten,klant,projectcode,werktype,declarabel,omschrijving
2027-01-11,09:00,10:00,60,Velo,VEL-01,Strategie,ja,Afstemming campagneconcept
```

Gebruik UTF-8, ISO-datums, lokale tijd en gehele minuten. Laat onbekende start en eind leeg. Quote velden met komma’s, regeleinden of dubbele aanhalingstekens en verdubbel interne aanhalingstekens. Blokkeer formulegevoelige tekstvelden (na witruimte beginnend met =, +, - of @) tot veilige correctie. Geen broninhoud, privégegevens of open regels. Sluit af met “Er is niets geboekt.”
