# Wijzigingen

## 1.1.0

- De skill kan de website van je urentool bedienen (computer use) als er geen geschikte koppeling is. Dit vereist een AI-omgeving met die mogelijkheid en toestemming voor het tabblad met je eigen uren.
- Inloggen doe je zelf. De AI controleert je bestaande uren, vraagt apart akkoord voor de getoonde regels en leest elke nieuwe regel na het opslaan terug. Bij twijfel stopt de invoer. Onzekere regels blijven ook buiten de export.
- Vier extra [praktijkvragen](evals/README.md) en een [fictieve urentool](tests/schermproef/README.md) maken de nieuwe route testbaar zonder accounts. Live urentools zijn nog niet getest.

## 1.0.0

- De skill start met één vraag en verwerkt een complete omschrijving of correctie direct.
- Duur, projectkeuze en boekingsstatus hebben elk een eigen beoordeling. Er zijn regels voor onderbrekingen, meerdere campagnes, interne pitches, retainerwerk en vaste prijzen.
- Vooraf filteren en apart akkoord blijven verplicht. Na een time-out komen onzekere regels niet meer in een handmatige export. Een algemene melding dat niets geboekt is vervalt bij een onduidelijke of gedeeltelijke uitkomst.
- Eén bouwstap levert de plaktekst, de startpagina en de installatie-zip. De startpagina bevat tien fictieve oefeningen.
- De weekcontrole toetst 900 minuten per veld. Een lokale testkoppeling simuleert een afgebroken boeking. Zie de [eerste proefresultaten](evals/resultaten.md) voor de beperkingen.

## Eerdere bèta

De eerste publieke [bèta](https://github.com/tosti-creative/nooit-meer-uren-schrijven/tree/a6f149b7f5859b6f8bdba5657bd5dc1cd5e62abe) bevatte de basisinstructies, bron- en bestemmingskeuze, het profiel en een controle op weektotalen.
