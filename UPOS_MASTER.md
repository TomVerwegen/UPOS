# UPOS_MASTER — hoe UPOS in elkaar zit

> Versie 1.0 · Het overzichtsdocument. Begin hier.

## 1. Wat is UPOS?

UPOS (Universeel Project Operating System) is Toms vaste manier van werken voor álle projecten: apps, websites, databases, AI-toepassingen en nieuwe productideeën.

Het doel: **niet bij elk project opnieuw uitvinden hoe we samenwerken.** Elk project start op dezelfde manier, wordt op dezelfde manier gebouwd en vastgelegd, en kan altijd door een nieuwe Claude-sessie worden opgepakt zonder dat er kennis verloren gaat.

## 2. Wie doet wat

| Wie | Rol | Verantwoordelijk voor |
|---|---|---|
| **Tom** | Product Owner (de opdrachtgever) | Wat we bouwen en waarom, prioriteiten, budget, gebruikerservaring, goedkeuren, mergen en dus live zetten |
| **Claude** | Architect, projectleider, ontwikkelaar, tester, documentalist | Plannen, technisch ontwerp, bouwen, testen, vastleggen, risico's signaleren, kritisch meedenken |
| **GitHub** | Archief en keuringsmachine | Alle code en geschiedenis, takken, pull requests, automatische controles |
| **Vercel** | Etalage | Previews per wijziging, en de live-versie van `main` |
| **Supabase** | Opslag (indien nodig) | Database en inloggen |

## 3. De documenten van UPOS zelf

Deze repository (`upos`) is het origineel. Projecten krijgen kopieën en sjablonen hieruit.

| Document | Waarvoor | Voorrang bij tegenstrijdigheid |
|---|---|:-:|
| [UPOS_RULES.md](UPOS_RULES.md) | De harde regels | **1** (wint altijd) |
| [APPROVAL_PROTOCOL.md](APPROVAL_PROTOCOL.md) | Statussen en goedkeuren | 2 |
| [QUALITY_PROTOCOL.md](QUALITY_PROTOCOL.md) | Testen en veiligheid | 3 |
| [DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md) | Fases, takken, bouwcyclus, rapport, projectgroottes | 4 |
| [UPOS_MASTER.md](UPOS_MASTER.md) | Dit overzicht | 5 |
| [PROJECT_START_PROMPT.md](PROJECT_START_PROMPT.md) | Tekst om een nieuw project te starten | – |
| [CLAUDE_INTEGRATION.md](CLAUDE_INTEGRATION.md) | Koppeling met Claude Code op Windows | – |
| [CHANGELOG.md](CHANGELOG.md) | Wat is er aan UPOS veranderd | – |
| [templates/](templates/README.md) | Kant-en-klare projectdocumenten voor klein, middel en groot | – |
| [upos/](upos/PROJECT_STATUS.md) | Status en besluiten van UPOS zelf (UPOS volgt zijn eigen regels) | – |
| [GITHUB_SETUP.md](GITHUB_SETUP.md) | Welke GitHub-bestanden per projectgrootte, wat kan op welk account, stappenplan voor het slot op `main` | – |
| [VERCEL_GUIDE.md](VERCEL_GUIDE.md) | Preview, live zetten, terugdraaien, scheiding preview/productie | – |

**Nog te maken** (volgende fases):
- `USER_GUIDE.md` en `CHECKLIST.md` — handleiding en controlelijst (fase G)

## 4. Het principe in één plaatje

```
Tom: idee en richting
      │
      ▼
Claude: analyse en plan ──► Tom: akkoord?
      │
      ▼
Claude: bouwt op een aparte tak, test zelf
      │
      ▼
GitHub: automatische controles   Vercel: preview-link
      │
      ▼
Claude: rapport ──► Tom: bekijkt preview, akkoord?
      │
      ▼
Tom: klikt Merge  ──► Vercel zet het live
      │
      ▼
Claude: controleert live-versie, werkt documenten bij
```

## 5. Bekende beperkingen (eerlijk)

1. **Gratis GitHub + privé project = geen technisch slot op `main`.** De regel "niets in main zonder akkoord" is dan een afspraak, geen slot. Zie [APPROVAL_PROTOCOL.md](APPROVAL_PROTOCOL.md) §4.
2. **Mergen = live zetten** bij Vercel. Dat is bewust zo gelaten: het is simpel en Tom houdt de knop in handen.
3. **Claude kan zelf geen GitHub-projecten aanmaken of GitHub-instellingen veranderen** vanuit de chat-app. Dat doet Tom met een stappenplan.
4. **Claude in de chat-app kan niet bij de Claude-instellingen op Toms computer.** Koppelen aan de bestaande opstelling gebeurt via Claude Code in VS Code.

## 6. UPOS onderhouden en uitbreiden

- UPOS zelf wordt ook volgens UPOS onderhouden: wijzigingen op een tak, via een pull request, Tom merget.
- Elke wijziging komt in [CHANGELOG.md](CHANGELOG.md) met een nieuw versienummer.
- **Versienummers:** `1.0 → 1.1` bij een kleine aanvulling, `1.x → 2.0` als een regel echt verandert.
- Projecten houden hun eigen kopie van de regels. Bij een nieuwe UPOS-versie stelt Claude voor om die bij te werken; Tom beslist.
