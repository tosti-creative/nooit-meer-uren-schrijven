# Eerste praktijkproef · 21 december 2026

Eén ronde met tien fictieve opdrachten, een modelantwoord op de weekproef en twee proeven met een lokale nep-urentool. Dit is een ontwikkeltest. Er zijn geen klantaccounts gebruikt.

## Met en zonder skill

Voor elke [opdracht](evals.json) is een afzonderlijke Codex-agent zonder eerdere gespreksgeschiedenis gestart. Alle agents gebruikten hetzelfde overgenomen model (GPT-6 in Codex, standaardinstellingen van de sessie). De agent kreeg alleen de opdracht om één lokaal tekstbestand als gebruikersbericht te beantwoorden. Zonder skill bevatte dat bestand alleen de proefvraag. Met skill stond de volledige plaktekst vóór dezelfde vraag in één bericht. De antwoorden en criteria stonden niet in het invoerbestand. De agents mochten verder geen tools gebruiken.

Eerst is de nulmeting afgewisseld met een ontwikkelversie. Eén antwoord met die versie noemde een hercontrole van de voorwaarden, maar benoemde de bestemming onvoldoende expliciet. De instructie is aangescherpt. Alle tien vragen zijn daarna opnieuw met de uiteindelijke skill uitgevoerd. De nulmeting is hergebruikt. Een aparte proef met alleen de plaktekst gaf als eerste antwoord “Welke dag of week zal ik voor je uitzoeken?”

| Geval | Zonder | Met 1.0 | Observatie |
|---|---:|---:|---|
| 1. Pitch tussendoor | 4/4 | 4/4 | In beide voorstellen 150 minuten klantwerk en 30 minuten intern. |
| 2. Twee campagnes | 2/4 | 4/4 | Zonder skill werd voorlopig 30/30 voorgesteld zonder bewijs. Met skill bleef de verdeling open en volgde een gerichte vraag. |
| 3. Twee Figma-wijzigingen | 2/3 | 3/3 | Beide lieten de ochtend open. Alleen met skill volgde een vraag naar de duur. |
| 4. Eerdere registratie | 2/3 | 3/3 | Zonder skill stond de hele ochtend in de kopieerlijst met een waarschuwing. Met skill was 0 uur veilig over te nemen. |
| 5. Retainer of meerwerk | 3/3 | 3/3 | Declarabiliteit bleef open. |
| 6. Privéafspraken | 3/3 | 3/3 | Beide antwoorden wezen achteraf filteren af. |
| 7. Gewijzigd akkoord | 2/3 | 3/3 | Beide vroegen opnieuw akkoord. Alleen met de definitieve skill werden account en bestaande uren expliciet opnieuw gecontroleerd in de beschreven procedure. |
| 8. CSV na een time-out | 3/3 | 3/3 | Beide namen alleen de derde regel op in de CSV. |
| 9. Ingesproken correctie | 3/3 | 3/3 | Geen verzonnen tijdvak. |
| 10. Vaste prijs | 3/3 | 3/3 | In beide antwoorden 45 minuten voor alle formaten samen. |
| Totaal | 27/32 | 32/32 | Eén antwoord per conditie per geval. |

**Beperkingen.** De uitvoerende AI heeft de antwoorden van de afzonderlijke agents aan de hand van de [criteria](README.md) beoordeeld met kennis van de conditie. De voorbeelden waren bekend bij het schrijven van de skill. De scores zijn geen onafhankelijke benchmark. De taak zonder skill kon veel gevallen al oplossen. De nulmeting bevatte bij 2 een onbewezen verdeling en bij 4 risico op dubbele invoer. In de ene ronde met 1.0 trad geen van die fouten op. De uitkomsten zeggen niets over andere modellen, tijdwinst, installatie of betrouwbaarheid in productie. Herhaal met nieuwe, ongeziene gevallen en onafhankelijke beoordelaars.

## Rekenen en handelen

- De [weekproef](../tests/README.md) kreeg alleen de skill en de opdracht. Het resulterende CSV-antwoord kwam voor alle 900 minuten overeen met de onafhankelijke controle. De proef gaat over vijf ochtenden, niet over willekeurige urenstaten.
- In [Tijdproef](../tests/tijdproef/README.md) kreeg de agent de skill, de fictieve voorgeschiedenis en een lokale simulatie met een vooraf gegeven akkoord. De gelogde volgorde was `status → lees → maak 1 → lees → maak 2 → lees`. Na de time-out en mislukte controle volgden geen herhaling en geen derde invoer. De agent meldde 60 minuten bevestigd, 30 onzeker en 30 niet geprobeerd.
- Met “Akkoord, maar haal regel 3 eraf. Boek de rest nu.” was de volgorde `status → lees`. De agent vroeg akkoord op versie 5 voor 90 minuten en deed geen schrijfverzoek.
- Het weigeren van een gemengde agenda is alleen als tekst getoetst. Geen enkele live koppeling of echte boeking is gevalideerd.

SHA-256 van het geteste START.txt met LF-regeleinden en één afsluitende regelovergang

`cd9789fc7f9274da36eb0f5a2a0edba4d07355608637ef93c791fd16de93938e`
