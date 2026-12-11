# PROJECT_STATUS — UPOS zelf

> UPOS wordt ook volgens UPOS gebouwd. Dit is de stand van zaken van de inrichting.
> Projectgrootte: klein. Het "paspoort" van dit project is [UPOS_MASTER.md](../UPOS_MASTER.md); de regels staan in [UPOS_RULES.md](../UPOS_RULES.md).
> Laatst bijgewerkt: 2026-12-11 door Claude

## Nu

| | |
|---|---|
| **Fase** | Implementatiefase E — Vercel-integratie |
| **Bezig met** | E — handleiding preview, live zetten en terugdraaien |
| **Algemene stand** | Op schema |

## Wacht op Tom

- [ ] Pull request "Fase E: Vercel-integratie" bekijken en akkoord geven.
- [ ] Na merge: slot op `main` van de upos-repo instellen (stappenplan GITHUB_SETUP.md §3a).

## Implementatiefases

| Fase | Wat | Status |
|---|---|---|
| A | Analyse en implementatieplan | APPROVED (2026-12-07) |
| B | UPOS-kern: regels, goedkeuring, werkwijze, kwaliteit, startprompt, koppeling | RELEASED (PR #1, 2026-12-11) |
| C | Projectsjablonen | APPROVED (2026-12-11), merge door Tom |
| D | GitHub-automatisering: PR- en issue-sjablonen, controles, slot op `main` | APPROVED (2026-12-11), merge door Tom |
| E | Vercel: preview, live zetten, terugdraaien | READY FOR REVIEW |
| F | Testen op een oefenproject | GEPLAND |
| G | Oplevering: handleiding, checklist, installatie in Claude Code | GEPLAND |

## Goedkeuringen

| Datum | Wat | Hoe vastgelegd |
|---|---|---|
| 2026-12-07 | Richting en implementatieplan (fase A): aparte repo `upos`, UPOS als basis van de bestaande Claude Code-opstelling, Engelse bestandsnamen met Nederlandse inhoud | Chat |
| 2026-12-11 | UPOS-kern (fase B) inhoudelijk akkoord | Chat; daarna door Tom gemerged (PR #1) |
| 2026-12-11 | Projectsjablonen (fase C) inhoudelijk akkoord, incl. besluit B006 | Chat |
| 2026-12-11 | GitHub-automatisering (fase D) inhoudelijk akkoord; controles geslaagd | Chat |

## Problemen en blokkades

- Claude kan vanuit de chat-app geen pull requests openen of GitHub-instellingen wijzigen. Tom opent het PR met één klik. Zie [DECISIONS.md](DECISIONS.md) B004.

## Risico's

| Risico | Kans | Gevolg | Wat doen we eraan |
|---|---|---|---|
| Bestaande `CLAUDE.md` op Windows botst met UPOS | middel | middel | In fase G vergelijkt Claude Code beide en vraagt akkoord vóór wijzigen |
| Privé projecten hebben geen technisch slot op `main` | zeker | middel | Afspraak in de regels; Claude merget nooit |

## Volgende stap

Na akkoord en merge van fase E: fase F, UPOS testen op een oefenproject.
