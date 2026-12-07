# 4. Documentcontrole: overdrachtsnotitie

**Wat het doet:** controleert een geüploade factuur of een geüpload contract op rekenfouten en ontbrekende gegevens.

**Stappen**
1. Formulier: bestand uploaden en het soort document kiezen (Factuur, Contract of Anders).
2. Tekst uit het bestand halen.
3. Claude controleert per punt en geeft een status: OK, TWIJFEL, ONTBREEKT of FOUT.
4. Code-node "Mooie mail maken" zet dit om in een tabel met gekleurde labels.
5. De uitslag gaat naar een mens.

**Waar het stopt:** de workflow keurt nooit iets goed of af. Hij wijst de mens op wat hij moet nakijken.

**Evaluatie:** zie [`evals/`](../evals). Hiermee meet je de nauwkeurigheid, de tijd per document en de kosten.

**Getest:** de workflow vond een btw-fout (€ 120,00 in plaats van € 136,50), ontbrekende KvK- en btw-nummers en een contract zonder handtekeningen.
