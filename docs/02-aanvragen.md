# 2. Aanvragen verwerken: overdrachtsnotitie

**Wat het doet:** een nieuwe aanvraag via het webformulier wordt samengevat, krijgt een prioriteit en Claude zoekt uit welke informatie er nog mist.

**Stappen**
1. Formulier met de velden Naam, Bedrijf, E-mail en Wat wil je automatiseren.
2. Claude geeft vaste uitvoer: samenvatting, prioriteit (LAAG/MIDDEL/HOOG), ontbrekende info en een vervolgvraag.
3. Code-node "Mooie mail maken" zet dit om in een overzichtelijke HTML-mail met gekleurde labels.
4. De eigenaar krijgt de melding en beslist zelf over het vervolg.

**Waar het stopt:** de klant krijgt niets automatisch. De vervolgvraag is een voorstel.

**Aanpassen**
- Andere velden: pas het formulier en de prompt samen aan.
- Prioriteitsregels: staan in de systeemprompt.

**Getest:** testaanvraag leverde een samenvatting, prioriteit, de ontbrekende info en een vervolgvraag op, in de nieuwe opmaak.
