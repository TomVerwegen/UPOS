# PROJECT_START_PROMPT — een nieuw project starten

> Versie 1.0

## Hoe gebruik je dit?

1. Maak in VS Code een nieuwe, lege map voor je project en open die.
2. Open Claude Code.
3. Kopieer het blok hieronder (alles tussen de streepjes) en plak het in Claude Code.
4. Vul op de plek van `[...]` in wat je weet. Weet je iets nog niet? Laat het dan staan; Claude vraagt ernaar.

---

```
Start een nieuw project volgens UPOS (https://github.com/TomVerwegen/upos).

Lees eerst UPOS_RULES.md, DEVELOPMENT_WORKFLOW.md en APPROVAL_PROTOCOL.md
uit die repository. Volg het startprotocol hieronder stap voor stap.

Mijn idee:
[beschrijf in een paar zinnen wat je wilt maken]

Gewenst eindresultaat:
[wat moet er aan het eind zijn? bijv. "een app die ouderen op een tablet kunnen gebruiken"]

Wat ik al heb:
[bestanden, ontwerpen, bestaande code, of "niets"]

Startprotocol:
1. Analyseer mijn idee en wat ik al heb.
2. Stel mij alleen de vragen die echt nodig zijn, gebundeld, met aanklikbare keuzes.
3. Stel een projectgrootte voor (klein / middel / groot) en leg uit waarom.
4. Maak een kort projectvoorstel: doel, scope (wat wel en wat niet),
   functies op hoofdlijnen, techniek, risico's, kostenrisico's, fases.
5. Vraag mijn akkoord. Doe daarvoor nog niets anders.
6. Na mijn akkoord: maak de projectstructuur en de UPOS-documenten
   die bij de gekozen grootte horen, op een aparte tak, met een pull request.
7. Maak daarna de planning met genummerde taken en vraag weer akkoord.
8. Pas na dat akkoord beginnen met bouwen.
```

---

## Wat gebeurt er daarna?

| Stap | Wat jij doet |
|---|---|
| Claude stelt vragen | Aanklikken |
| Claude stelt projectgrootte en voorstel voor | Lezen, akkoord geven of bijsturen |
| Claude maakt de projectstructuur | Pull request bekijken en mergen |
| Claude maakt de planning | Akkoord geven op de takenlijst |
| Claude bouwt taak voor taak | Per taak de preview bekijken en mergen |

## Een bestaand project overzetten naar UPOS

Gebruik dan in plaats van het blok hierboven:

```
Zet dit bestaande project over naar UPOS (https://github.com/TomVerwegen/upos).
Lees eerst UPOS_RULES.md, DEVELOPMENT_WORKFLOW.md en APPROVAL_PROTOCOL.md.
Verander nog niets aan de code.
Doe eerst fase 0 (inventarisatie): wat is er, wat werkt, wat ontbreekt,
welke risico's zie je, en welke projectgrootte past.
Stel daarna voor welke UPOS-documenten en GitHub-controles erbij moeten,
en vraag mijn akkoord.
```
