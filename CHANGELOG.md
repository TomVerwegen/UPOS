# CHANGELOG — wijzigingen aan UPOS

Indeling per versie: **Toegevoegd**, **Gewijzigd**, **Hersteld**, **Verwijderd**, **Beveiliging**.

## [1.0-vercel] — 2026-12-11

### Toegevoegd
- `VERCEL_GUIDE.md`: hoe preview en productie werken en gescheiden blijven, wat Claude via de Vercel-koppeling zelf mag, een nieuw project koppelen, live zetten, terugdraaien (incl. beperking Hobby-pakket en databasewijzigingen), optionele extra rem voor grote projecten.

### Gewijzigd
- `QUALITY_PROTOCOL.md` §6 verwijst nu naar `VERCEL_GUIDE.md`.

## [1.0-github] — 2026-12-11

### Toegevoegd
- `GITHUB_SETUP.md`: welke GitHub-bestanden per projectgrootte, wat werkt op welk account, stappenplannen voor het slot op `main` en Dependabot, versielabels.
- `templates/github/`: pull request-sjabloon, issue-formulieren (taak, fout), automatische controles (`controles.yml`), extra beveiliging (`beveiliging.yml`, alleen openbaar), Dependabot.
- `.github/` voor UPOS zelf: controles op links, YAML en geheimen, en een pull request-sjabloon.

## [1.0-sjablonen] — 2026-12-11

### Toegevoegd
- `templates/`: 13 projectsjablonen plus een project-README en een uitleg welke sjablonen bij welke projectgrootte horen. Elk sjabloon bestaat één keer; stukken voor een bepaalde grootte zijn gemarkeerd.
- `upos/PROJECT_STATUS.md` en `upos/DECISIONS.md`: UPOS houdt nu zelf ook zijn status en besluiten bij.

### Gewijzigd
- `APPROVAL_PROTOCOL.md` §1: startpositie `GEPLAND` voor taken die nog niet begonnen zijn (besluit B006). De vier goedkeuringsstatussen zijn ongewijzigd.

## [1.0-kern] — 2026-12-07

### Toegevoegd
- `UPOS_MASTER.md`: overzicht, rollen, documenten en voorrangsvolgorde, bekende beperkingen.
- `UPOS_RULES.md`: 26 harde regels.
- `APPROVAL_PROTOCOL.md`: vier statussen, twee goedkeuringsmomenten, slot op `main` per accounttype.
- `DEVELOPMENT_WORKFLOW.md`: projectgroottes, documenten per grootte, takken, fases 0–8, bouwcyclus, koppeling met agents, rapportformat.
- `QUALITY_PROTOCOL.md`: testuitslagen, drie controlelagen, controles per grootte, veiligheid, terugdraaien.
- `PROJECT_START_PROMPT.md`: starttekst voor nieuwe en bestaande projecten.
- `CLAUDE_INTEGRATION.md`: koppeling met de bestaande Claude Code-opstelling.

### Gemaakte keuzes t.o.v. het oorspronkelijke UPOS-document
- `UPOS_MASTER.md` (over UPOS zelf) en `PROJECT_MASTER.md` (per project) zijn twee verschillende documenten. In het originele document liepen die namen door elkaar.
- Kleine projecten krijgen 3 documenten in plaats van 13, middelgrote 7.
- Tom merget altijd zelf; Claude merget alleen na een uitdrukkelijke opdracht per keer.
