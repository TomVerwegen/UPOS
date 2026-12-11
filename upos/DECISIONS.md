# DECISIONS — UPOS zelf

> Logboek van besluiten over UPOS. Nieuwste onderaan. Oude besluiten worden nooit aangepast.

## B001 — Aparte repository voor UPOS

| | |
|---|---|
| **Datum** | 2026-12-07 |
| **Aanleiding** | UPOS moet herbruikbaar zijn en los staan van bestaande projecten. |
| **Overwogen** | A: nieuwe repo `upos` · B: in de bestaande Claude Code-map op Windows |
| **Besluit** | A — nieuwe, openbare repo `upos` |
| **Waarom** | Eén centrale plek, geschiedenis bewaard, en openbaar betekent dat `main` echt op slot kan op een gratis account. Er staan geen geheimen in. |
| **Gevolgen** | Iedereen kan UPOS lezen. Projecten verwijzen naar deze repo. |
| **Status** | Goedgekeurd door Tom op 2026-12-07 |

## B002 — UPOS wordt de basis van de bestaande Claude Code-opstelling

| | |
|---|---|
| **Datum** | 2026-12-07 |
| **Aanleiding** | Op Windows staan al een `CLAUDE.md`, 11 agents en `/bouw`. Twee systemen naast elkaar geven tegenstrijdige regels. |
| **Overwogen** | A: UPOS als basis · B: los ernaast |
| **Besluit** | A |
| **Waarom** | Eén regelboek. |
| **Gevolgen** | Agents krijgen een vaste plek in de bouwcyclus. Installatie in fase G, via Claude Code in VS Code. |
| **Status** | Goedgekeurd door Tom op 2026-12-07 |

## B003 — Engelse bestandsnamen, Nederlandse inhoud

| | |
|---|---|
| **Datum** | 2026-12-07 |
| **Besluit** | Bestandsnamen zoals in het originele UPOS-document (Engels), inhoud in eenvoudig Nederlands. |
| **Status** | Goedgekeurd door Tom op 2026-12-07 |

## B004 — Tom merget altijd zelf; mergen = live zetten

| | |
|---|---|
| **Datum** | 2026-12-07 |
| **Aanleiding** | Het originele document laat Claude na goedkeuring mergen. Tom merget al zelf via de GitHub-website. Vercel zet alles uit `main` automatisch live. |
| **Overwogen** | A: Claude merget na akkoord · B: Tom merget zelf |
| **Besluit** | B. Claude merget alleen na een uitdrukkelijke opdracht per keer. |
| **Waarom** | Tom houdt de "live-knop" letterlijk in handen; past bij hoe hij al werkt. |
| **Gevolgen** | Goedkeuren gaat in twee stappen: akkoord op de preview, daarna zelf mergen. Zie APPROVAL_PROTOCOL §3. |
| **Status** | Goedgekeurd door Tom op 2026-12-11 (met de UPOS-kern) |

## B005 — Minder documenten voor kleinere projecten

| | |
|---|---|
| **Datum** | 2026-12-07 |
| **Aanleiding** | 13 documenten per project is te zwaar voor kleine projecten. |
| **Besluit** | Klein: 3 + regels. Middel: 7 + regels. Groot: alle 13. Elk sjabloon bestaat maar één keer. |
| **Status** | Goedgekeurd door Tom op 2026-12-11 (met de UPOS-kern) |

## B006 — Status `GEPLAND` voor taken die nog niet begonnen zijn

| | |
|---|---|
| **Datum** | 2026-12-11 |
| **Aanleiding** | Takenlijsten hebben ook taken die nog niet gestart zijn. De vier statussen dekken dat niet. |
| **Besluit** | `GEPLAND` toegevoegd als startpositie. Het is géén goedkeuringsstatus. |
| **Gevolgen** | Aanvulling in APPROVAL_PROTOCOL §1. |
| **Status** | Goedgekeurd door Tom op 2026-12-11 (met fase C) |
