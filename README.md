# AI-workflows voor mkb-kantoorwerk

Vier workflows die terugkerend kantoorwerk overnemen. Ze zijn gebouwd in n8n met Claude en draaien echt. Elke workflow stopt bij een mens voordat er iets naar een klant gaat.

| # | Workflow | Start | Mens keurt goed? | Notitie |
|---|---|---|---|---|
| 1 | Klantmail beantwoorden | Nieuwe mail in Gmail | Ja, knop Versturen / Niet versturen | [docs/01-klantmail.md](docs/01-klantmail.md) |
| 2 | Aanvragen verwerken | Webformulier | Ja, eigenaar krijgt samenvatting en vervolgvraag | [docs/02-aanvragen.md](docs/02-aanvragen.md) |
| 3 | Offerte voorbereiden | Formulier met klantwens | Ja, concept-offerte wacht op goedkeuring | [docs/03-offerte.md](docs/03-offerte.md) |
| 4 | Documentcontrole | Upload van factuur of contract | Ja, uitslag OK / TWIJFEL / FOUT naar mens | [docs/04-documentcontrole.md](docs/04-documentcontrole.md) |

## In deze map

- `CV.md`: mijn cv en ander werk (AVR Reach, HCMS, acaexecutive.nl).
- `workflows/`: de n8n-workflows als JSON, zonder sleutels of wachtwoorden. Te importeren in elke n8n.
- `docs/`: een overdrachtsnotitie per workflow.
- `evals/`: testset en evaluatiescript.
- `screenshots/`: de workflows zoals ze in n8n draaien.
- `Adi-Autar-Portfolio-AI-Workflows.pdf`: alles op een rij, met uitleg per workflow.

![Documentcontrole in n8n](screenshots/04-documentcontrole.png)

## Ontwerpregels

- **Het model stopt bij twijfel.** Ontbreekt er informatie, dan zegt de workflow wat er mist. Hij vult niets zelf in.
- **Vaste uitvoer.** Claude antwoordt in een vast JSON-formaat (tool use), zodat de volgende stap niet hoeft te raden.
- **Mens als laatste stap.** Mails, offertes en uitslagen gaan pas weg na een klik.
- **Geen gevoelige data in logs.** Sleutels staan in de credential-opslag van n8n, niet in de workflows.

## Evaluatie

In [`evals/`](evals) staat een testset met 12 facturen: goede, foute (rekenfouten, verkeerde btw) en onvolledige (geen KvK, geen factuurnummer, geen echte factuur). Het script meet nauwkeurigheid, tijd per document en kosten.

```bash
pip install anthropic
export ANTHROPIC_API_KEY=...
python evals/run_eval.py --prijs-in 3 --prijs-uit 15
```

Zo zie je vooraf of een workflow goed genoeg is en wat hij per maand kost, voordat een klant hem gebruikt.

## Getest

Alle vier draaiden in december 2026 met testdata. De documentcontrole vond onder meer een btw-fout (€ 120,00 in plaats van € 136,50), ontbrekende KvK- en btw-nummers en een contract zonder handtekeningen.

## Contact

Adi Autar · adiautar1@gmail.com
