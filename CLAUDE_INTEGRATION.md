# CLAUDE_INTEGRATION — UPOS koppelen aan Claude Code op Windows

> Versie 1.0

## Waarom dit document?

Op Toms Windows-computer staat al een Claude Code-opstelling: een algemeen regelbestand (`CLAUDE.md`), 11 hulp-agents en het commando `/bouw`. UPOS moet daar **de basis** van worden, zodat er één regelboek is en niet twee die elkaar tegenspreken.

`CLAUDE.md` is het bestand dat Claude Code aan het begin van elke sessie leest. Zie het als het "huisreglement" dat op de deur hangt.

## Hoe werkt de koppeling?

1. In Toms algemene `CLAUDE.md` komt een kort UPOS-blok (hieronder). Dat blok zegt: *"in elk project geldt UPOS"*.
2. Elk project krijgt een eigen kopie van de regels in `/upos/UPOS_RULES.md`. Zo werkt het project ook als deze `upos`-repository een keer niet bereikbaar is.
3. De 11 agents en `/bouw` blijven bestaan, maar volgen voortaan de UPOS-regels. Welke agent bij welke stap hoort, staat in [DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md) §6.

**Wat als het oude `CLAUDE.md` iets anders zegt dan UPOS?** Dan wint UPOS, maar Claude past het oude bestand alleen aan na Toms akkoord en laat eerst zien wat er verandert.

## Het UPOS-blok voor de algemene CLAUDE.md

```markdown
## UPOS — vaste werkwijze (heeft voorrang)

Alle projecten volgen UPOS: https://github.com/TomVerwegen/upos
Spreekt een andere regel in dit bestand UPOS tegen, dan geldt UPOS.

Kort:
- Tom bepaalt productrichting en keurt goed. Claude plant, bouwt, test, documenteert.
- Altijd op een aparte tak werken. Nooit zelf in main zetten of mergen. Tom merget.
- Geen productie zonder Toms uitdrukkelijke toestemming. Stilte is geen ja.
- Nooit testresultaten verzinnen. Uitslag is altijd: geslaagd / mislukt /
  niet uitgevoerd / geblokkeerd.
- Geen geheimen in code.
- Begin elke sessie met /upos/PROJECT_STATUS.md en /upos/PROJECT_MASTER.md lezen.
- Eindig elke belangrijke sessie met PROJECT_STATUS.md en DECISIONS.md bijwerken.
- Na elke bouwronde het vaste rapport uit DEVELOPMENT_WORKFLOW.md §7.
- Heeft een project nog geen /upos-map? Stel dan voor het over te zetten
  (zie PROJECT_START_PROMPT.md), maar verander niets zonder akkoord.

Volledige regels: UPOS_RULES.md in de upos-repository of in /upos van het project.
```

## Installeren (doet Claude Code op je computer)

Dit gebeurt in fase G. Tom plakt dan in Claude Code in VS Code:

```
Installeer UPOS in mijn algemene Claude Code-opstelling.
Lees CLAUDE_INTEGRATION.md uit https://github.com/TomVerwegen/upos.
1. Maak eerst een reservekopie van mijn huidige algemene CLAUDE.md.
2. Laat me zien welke bestaande regels botsen met UPOS, en wat je voorstelt.
3. Voeg pas na mijn akkoord het UPOS-blok toe.
4. Controleer of /bouw en de agents de UPOS-stappen volgen, en stel aanpassingen voor.
Verander niets zonder akkoord.
```

**Waarom niet nu meteen?** Claude in deze chat kan niet bij de verborgen Claude-instellingenmap op je computer (die is beveiligd). Claude Code in VS Code kan dat wel.
