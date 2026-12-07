# DEVELOPMENT_WORKFLOW — van idee tot live

> Versie 1.0 · Hoort bij [UPOS_RULES.md](UPOS_RULES.md) en [APPROVAL_PROTOCOL.md](APPROVAL_PROTOCOL.md).

## 1. Projectgrootte bepaalt hoeveel papier

Elk project krijgt bij de start een grootte. Claude stelt die voor en legt uit waarom. Tom beslist.

| | Klein | Middel | Groot |
|---|---|---|---|
| **Voorbeeld** | Een losse hulppagina, een prototype | Een app met inlog en database | Een platform met betalingen, AI, meerdere gebruikersrollen |
| **Ongeveer** | Dagen werk | Weken werk | Maanden werk |
| **Takken** | `main` + `feature/*` / `fix/*` | `main` + `feature/*` / `fix/*` / `hotfix/*` | Ook `develop` en `release/*` als dat nodig is |
| **Documenten** (zie §2) | 3 + kopie van de regels | 7 + kopie van de regels | Alle 13 |
| **GitHub-controles** | Build (bouwt het?) | + tests, linting (stijlcontrole) | + beveiliging, afhankelijkheden, typecheck |
| **Taken bijhouden** | In `PROJECT_STATUS.md` | `TASK_REGISTER.md` of GitHub Issues | GitHub Issues + Projects |

Een project mag later groeien. Dan voegt Claude de ontbrekende documenten toe en meldt dat.

## 2. Welke documenten bij welke grootte

Alle projectdocumenten staan in de map `/upos` van het project.

| Document | Waarvoor | Klein | Middel | Groot |
|---|---|:-:|:-:|:-:|
| `PROJECT_MASTER.md` | Het "paspoort": doel, visie, scope, opbouw, belangrijkste afspraken | ✓ | ✓ | ✓ |
| `PROJECT_STATUS.md` | Waar staan we nu? Lopende taken, problemen, wat moet Tom goedkeuren | ✓ | ✓ | ✓ |
| `DECISIONS.md` | Logboek van alle belangrijke besluiten | ✓ | ✓ | ✓ |
| `PRODUCT_REQUIREMENTS.md` | Wat moet het product precies kunnen (met MoSCoW, zie §4) | – | ✓ | ✓ |
| `TECHNICAL_ARCHITECTURE.md` | Technische bouwtekening | – | ✓ | ✓ |
| `TASK_REGISTER.md` | Lijst van taken met nummers | – | ✓ | ✓ |
| `CHANGELOG.md` | Wat is er per versie veranderd | – | ✓ | ✓ |
| `RISK_REGISTER.md` | Risico's en wat we eraan doen | – | (in STATUS) | ✓ |
| `PRODUCT_VISION.md` | Uitgebreide productvisie | – | (in MASTER) | ✓ |
| `DEVELOPMENT_ROADMAP.md` | Planning op hoofdlijnen | – | (in STATUS) | ✓ |
| `TEST_STRATEGY.md` | Hoe er getest wordt | – | (in MASTER) | ✓ |
| `RELEASE_LOG.md` | Logboek van wat wanneer live ging | – | (in CHANGELOG) | ✓ |
| `UPOS_RULES.md` | Kopie van de harde regels, met versienummer | ✓ | ✓ | ✓ |

"(in STATUS)" betekent: bij een middelgroot project is dat een kopje in dat andere document in plaats van een eigen bestand.

Plus altijd een `README.md` in de hoofdmap van het project.

## 3. Takken (branches)

Een tak is een veilige werkkopie. Je kunt er alles op proberen zonder dat het origineel kapot gaat.

| Tak | Waarvoor | Naam-voorbeeld |
|---|---|---|
| `main` | De goedgekeurde versie. Bij Vercel = live. | `main` |
| `feature/*` | Iets nieuws bouwen | `feature/T012-inlogscherm` |
| `fix/*` | Een fout herstellen | `fix/T015-knop-valt-weg` |
| `hotfix/*` | Spoedherstel van iets dat live kapot is | `hotfix/inloggen-werkt-niet` |
| `develop` | Alleen bij grote projecten: verzamelplek vóór `main` | `develop` |
| `release/*` | Alleen bij grote projecten: een grote versie klaarmaken | `release/2.0` |

**Naamregel:** het taaknummer staat in de taknaam. Zo is elke wijziging terug te voeren op een taak (regel 10).

**Eén taak = één tak = één pull request.** Na het samenvoegen wordt de tak opgeruimd.

## 4. De projectfases

Elk project doorloopt deze fases. Bij een klein project zijn ze kort (soms een paar alinea's), bij een groot project uitgebreid.

| Fase | Wat gebeurt er | Wat levert het op | Tom keurt goed? |
|---|---|---|---|
| **0. Inventarisatie** | Claude bekijkt idee, bestaande bestanden en code, risico's, open vragen | Korte analyse + vragenlijst | ✓ Akkoord op startpunt en richting |
| **1. Productdefinitie** | Idee → concreet product. Doelgroep, probleem, functies, wat wel/niet | `PROJECT_MASTER` (+ `PRODUCT_REQUIREMENTS`) | ✓ Akkoord op productdefinitie |
| **2. Technisch ontwerp** | Welke techniek, database, inlog, kosten. Alternatieven vergelijken | Architectuur (in MASTER of eigen document) | ✓ Akkoord op techniek |
| **3. Planning** | Werk opdelen in genummerde taken met eisen | Takenlijst + volgorde | ✓ Akkoord op planning |
| **4. Bouwen** | Per taak: bouwen, testen, pull request, preview | Werkende functie + preview | – |
| **5. Testen** | Controleren of het echt werkt | Testuitslag | – |
| **6. Review** | Tom bekijkt de preview | Feedback of akkoord | ✓ Inhoudelijk akkoord |
| **7. Live zetten** | Tom merget, Claude controleert de live-versie | Release + notities | ✓ Tom merget zelf |
| **8. Onderhoud** | Fouten, updates, kosten, nieuwe wensen | Voorstellen | ✓ Per voorstel |

**MoSCoW** is een manier om prioriteit te geven aan functies:
- **Must have** — zonder dit werkt het product niet.
- **Should have** — belangrijk, maar het kan even zonder.
- **Could have** — leuk als er tijd over is.
- **Won't have** — bewust nu níet.

## 5. De bouwcyclus per taak (fase 4 t/m 7)

Dit is de vaste route voor elke wijziging:

1. **Claude leest** `PROJECT_STATUS.md` en `PROJECT_MASTER.md`. Wat is de stand?
2. **Claude kiest** een goedgekeurde taak.
3. **Claude maakt een tak**, bijvoorbeeld `feature/T012-inlogscherm`.
4. **Claude bouwt** de wijziging.
5. **Claude controleert en test** lokaal (zie [QUALITY_PROTOCOL.md](QUALITY_PROTOCOL.md)). Ook: werkt alles wat al bestond nog?
6. **Claude slaat op en uploadt** de tak naar GitHub.
7. **Claude opent een pull request** (een "voorstel tot wijziging" waar Tom naar kan kijken).
8. **GitHub draait automatisch de controles.** Groen vinkje = geslaagd, rood kruisje = mislukt.
9. **Vercel maakt automatisch een preview** (een proefversie met een eigen link, los van de echte app).
10. **Claude rapporteert** aan Tom met het vaste rapport (§7). Status → `READY FOR REVIEW`.
11. **Tom bekijkt de preview** en geeft akkoord of feedback.
12. **Tom merget** in GitHub. Vercel zet het live.
13. **Claude controleert de live-versie**, werkt de documenten bij en zet de status op `RELEASED`.

## 6. Koppeling met de bestaande Claude Code-opstelling

Tom heeft op Windows al hulp-agents en het commando `/bouw`. In UPOS krijgen ze deze plek:

| Stap in de bouwcyclus | Agent |
|---|---|
| Fase 3, plannen | `planner` |
| Stap 4, bouwen | `builder` |
| Stap 5, tests schrijven | `test-writer` |
| Stap 5, code nakijken | `code-reviewer` |
| Stap 5, beveiliging | `security-reviewer` |
| Stap 5, databasewijzigingen | `migration-auditor` |
| Stap 5, teksten in de app | `copy-reviewer` |
| Stap 5, onnodig werk/kosten | `efficiency-auditor` |
| Stap 5, eindcontrole | `qa-verificateur` |
| Na afkeuring of fout | `bug-fixer` |
| Stap 13, documenten bijwerken | `docs-bewaker` |

`/bouw` voert stap 1 t/m 10 uit voor één taak. Hoe dit precies in Toms `CLAUDE.md` komt te staan: zie [CLAUDE_INTEGRATION.md](CLAUDE_INTEGRATION.md).

## 7. Het vaste rapport na elke bouwronde

Claude gebruikt na elke bouwronde dit format. Kort houden: lege kopjes weglaten.

```
PROJECTSTATUS
- Project / fase / taak:
- Status: IN DEVELOPMENT | READY FOR REVIEW | APPROVED | RELEASED

WAT IS ER GEDAAN
- In gewone woorden:
- Aangepaste bestanden:

CONTROLES (geslaagd / mislukt / niet uitgevoerd / geblokkeerd)
- Lokale tests:
- GitHub-controles:
- Bekende problemen:

PREVIEW
- Link:
- Wat moet Tom bekijken (concreet, klik voor klik):

OPEN PUNTEN
- Beslissingen voor Tom:
- Risico's:

VOLGENDE STAP
- Eerstvolgende taak:
- Goedkeuring nodig van Tom: ja/nee — waarvoor
```

## 8. Een nieuwe sessie beginnen

Elke nieuwe Claude-sessie in een UPOS-project begint zo:

1. Lees `/upos/PROJECT_STATUS.md` en `/upos/PROJECT_MASTER.md`.
2. Lees `/upos/DECISIONS.md` (minstens de laatste besluiten).
3. Kijk welke takken en pull requests openstaan.
4. Vertel Tom in 3–5 zinnen: waar staan we, wat is de volgende stap.
5. Pas dan verder werken.

## 9. Een sessie afsluiten

Na elke belangrijke werksessie:

1. `PROJECT_STATUS.md` bijwerken: wat is af, wat loopt, wat is de volgende stap.
2. Nieuwe besluiten in `DECISIONS.md`.
3. Nieuwe risico's noteren.
4. Alles opslaan op de tak en uploaden naar GitHub.
