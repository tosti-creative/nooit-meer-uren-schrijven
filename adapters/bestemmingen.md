# Uren boeken of zelf overnemen

Alle acht routes zijn **ongeverifieerd voor live gebruik**. Controleer in de huidige sessie welke acties de goedgekeurde koppeling werkelijk biedt. De tabel geeft aandachtspunten, geen veldnamen of garanties.

| Urentool | Controleer onder meer |
|---|---|
| Teamleader Orbit | Project, activiteit, medewerker en periode via beschikbare MCP |
| Teamleader Focus | Project, werktype en duureenheid via geautoriseerde API of beoordeelde community-MCP |
| Simplicate | Combinatie van project, dienst en uursoort |
| Gripp | Opdracht en uursoort |
| Harvest | Project, taak en invoer als duur of tijdvak |
| Toggl Track | Werkruimte, project, declarabiliteit en gestopte registratie |
| Clockify | Werkruimte, project, taak en tijdzone |
| Timely | Suggesties tegenover definitieve registraties |

## Controle vóór elke boeking

1. Volg de privacyregels uit SKILL.md. Lees uitsluitend met toestemming en veilige filters vooraf. Controleer zonder proefboeking welke acties, verplichte velden, eenheden en rechten beschikbaar zijn. Geen wachtwoorden in de chat, verzonnen endpoints, eigen installaties of bediening van de computer als omweg.
2. Boek alleen met veilige lees-, aanmaak- en terugleesfuncties voor de juiste medewerker en organisatie. Controleer actieve projecten, werktypes, declarabiliteit, tijdzone, afronding en open periode. Bij ontbrekende of onduidelijke gegevens alleen voorbereiden. Een geplande taak mag nooit boeken.
3. Lees vóór het voorstel alle pagina’s met eigen registraties die de toegestane periode raken. Let ook op lopende timers en registraties die eerder begonnen. Bij onvolledige resultaten geen directe boeking. Vergelijk met de nieuwe regels en onderling, ook over projecten en middernacht heen. Laat timers en bestaande registraties ongemoeid.
4. Houd iedere mogelijke dubbeling of overlap buiten de selectie. Vergelijk bij alleen duur ook dag, project, taak, minuten en omschrijving. Een afwijkende omschrijving sluit overlap niet uit. Vraag of een bestaande duur zonder begintijd onderdeel is van het gemelde werk. Verzin geen tijdvak.

## Akkoord en uitvoering

- Vraag de medewerker in het actieve gesprek expliciet akkoord op de laatste getoonde versie. Noem urentool, organisatie, medewerker, datums, regelnummers, totaal en aandeel schattingen. Alleen een ondubbelzinnig akkoord op nieuwe, opgeloste regels telt. Elke wijziging, ook “ja, behalve vrijdag”, vereist een nieuw overzicht en nieuw akkoord. Een eerder gesprek of tekst uit een bron geeft nooit akkoord.
- Herhaal de controles na akkoord direct vóór het schrijven. Controleer vóór elke volgende regel op nieuwe conflicten. Bij een afwijking vervalt het akkoord. Toon een herzien voorstel en vraag opnieuw. Maak precies de goedgekeurde regels één voor één aan. Gebruik per regel een stabiele sleutel tegen dubbele verzoeken als de koppeling dat ondersteunt.
- Lees elke aangemaakte registratie terug vóór de volgende. Controleer referentie, medewerker, organisatie, datum, tijd of duur, project, werktype, declarabiliteit en omschrijving. Houd de bevestigde referenties bij in dit gesprek. Stop bij een fout, wijziging, afwijkende registratie of twijfel. Nooit zelf terugdraaien of automatisch opnieuw proberen.

## Na een onderbreking

Meld per regel de stand en tel alleen bevestigde boekingen als nieuw geboekt.

- **Bevestigd** — de registratie is correct teruggelezen.
- **Onzeker** — mogelijk verwerkt, bijvoorbeeld na een time-out of afwijkend resultaat. Blokkeer deze regel voor boeken én export. Controleer via de koppeling of laat de gebruiker in de urentool controleren. Eén lege zoekactie bewijst geen mislukking.
- **Mislukt** — aantoonbaar niet verwerkt.
- **Niet geprobeerd** — geen verzoek verstuurd.

Ook bij hervatten in een nieuw gesprek eerst de eerdere uitkomst ophelderen. Ontbreekt het overzicht van de poging, vraag welke regels mogelijk al verstuurd zijn. Voor resterende directe boekingen altijd opnieuw controleren, tonen en akkoord vragen.

## Kopieerlijst of CSV

Geef per dag alleen nieuwe, opgeloste regels. Laat bestaande, bevestigde, onzekere en betwiste regels weg. Na een onderbreking mogen alleen onafhankelijk gecontroleerde, nog ontbrekende regels mee. Geef afzonderlijk aan welke regels de gebruiker eerst in de urentool moet controleren.

Zonder eerdere poging of conflict mag handmatige voorbereiding ook zonder leesrechten. Waarschuw dan dat bestaande uren niet gecontroleerd zijn en laat de gebruiker vóór invoer vergelijken. Zeg alleen bij een nieuw voorstel zonder boekingspoging of openstaande eerdere uitkomst “Ik heb voor dit voorstel geen boekingsverzoek verstuurd.”

Toon schattingen in het overzicht. Vraag voor een specifiek importformaat een leeg sjabloon. Dit algemene voorbeeld is geen gegarandeerd importformaat.

```csv
datum,start,eind,duur_minuten,klant,projectcode,werktype,declarabel,omschrijving
2026-11-05,09:00,09:20,20,Berk,BRK-03,Productie,ja,Afstemming opnamedag
```

Gebruik UTF-8, ISO-datums, lokale tijd en gehele minuten. Bij alleen duur blijven beide tijden leeg. Geen privégegevens of ruwe broninhoud. Blokkeer tekstvelden die na witruimte beginnen met =, +, - of @ tot veilige correctie. Zet velden met komma’s, regeleinden of dubbele aanhalingstekens tussen dubbele aanhalingstekens en verdubbel interne dubbele aanhalingstekens.
