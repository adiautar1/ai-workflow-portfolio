# 1. Klantmail beantwoorden: overdrachtsnotitie

**Wat het doet:** leest nieuwe klantmails en laat Claude een antwoord schrijven. De eigenaar krijgt het concept met de knoppen Versturen en Niet versturen.

**Stappen**
1. Gmail-trigger, elke minuut. Filter: geen mail van het eigen adres, om lussen te voorkomen.
2. Claude schrijft een concept-antwoord in de toon van het bedrijf.
3. Goedkeuringsmail (send and wait) met de originele vraag en het concept.
4. Na Versturen: antwoord in dezelfde mailthread.

**Waar het stopt:** altijd bij stap 3. Er gaat niets weg zonder klik. Bij Niet versturen gebeurt er niets.

**Aanpassen**
- Toon of bedrijfsinfo: pas de systeemprompt in de Claude-node aan.
- Andere inbox: wissel de Gmail-credential.
- Bepaalde mails overslaan: breid het zoekfilter van de trigger uit.

**Getest:** mail vanaf een extern adres, daarna concept, goedkeuring en het antwoord kwam aan in dezelfde thread.
