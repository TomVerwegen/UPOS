# Sjablonen voor projecten

> Versie 1.0 · Hoort bij [DEVELOPMENT_WORKFLOW.md](../DEVELOPMENT_WORKFLOW.md) §1–2.

Hier staan lege, kant-en-klare documenten. Bij de start van een project kopieert Claude **alleen de documenten die bij de projectgrootte horen** naar het nieuwe project.

Elk sjabloon staat hier maar één keer. Een klein project gebruikt dezelfde sjablonen als een groot project, alleen minder en korter.

## Welke bestanden per grootte

| Sjabloon | Klein | Middel | Groot |
|---|:-:|:-:|:-:|
| [`PROJECT_README.md`](PROJECT_README.md) → wordt `README.md` | ✓ | ✓ | ✓ |
| [`upos/PROJECT_MASTER.md`](upos/PROJECT_MASTER.md) | ✓ | ✓ | ✓ |
| [`upos/PROJECT_STATUS.md`](upos/PROJECT_STATUS.md) | ✓ | ✓ | ✓ |
| [`upos/DECISIONS.md`](upos/DECISIONS.md) | ✓ | ✓ | ✓ |
| `upos/UPOS_RULES.md` (kopie van [`../UPOS_RULES.md`](../UPOS_RULES.md)) | ✓ | ✓ | ✓ |
| [`upos/PRODUCT_REQUIREMENTS.md`](upos/PRODUCT_REQUIREMENTS.md) | – | ✓ | ✓ |
| [`upos/TECHNICAL_ARCHITECTURE.md`](upos/TECHNICAL_ARCHITECTURE.md) | – | ✓ | ✓ |
| [`upos/TASK_REGISTER.md`](upos/TASK_REGISTER.md) | – | ✓ | ✓ |
| [`upos/CHANGELOG.md`](upos/CHANGELOG.md) | – | ✓ | ✓ |
| [`upos/RISK_REGISTER.md`](upos/RISK_REGISTER.md) | – | – | ✓ |
| [`upos/PRODUCT_VISION.md`](upos/PRODUCT_VISION.md) | – | – | ✓ |
| [`upos/DEVELOPMENT_ROADMAP.md`](upos/DEVELOPMENT_ROADMAP.md) | – | – | ✓ |
| [`upos/TEST_STRATEGY.md`](upos/TEST_STRATEGY.md) | – | – | ✓ |
| [`upos/RELEASE_LOG.md`](upos/RELEASE_LOG.md) | – | – | ✓ |

**Totaal:** klein 3 documenten + regels, middel 7 + regels, groot alle 13 (incl. regels). Steeds plus de `README.md`.

De GitHub-sjablonen (pull request, issues, automatische controles) staan in [`github/`](github/PULL_REQUEST_TEMPLATE.md). Welke je per grootte gebruikt, staat in [GITHUB_SETUP.md](../GITHUB_SETUP.md).

## Hoe vult Claude ze in?

1. Kopieer de bestanden voor de gekozen grootte naar de map `/upos` van het project.
2. Vervang alles tussen `[vierkante haken]`.
3. **Stukken die alleen voor andere groottes bedoeld zijn** zijn gemarkeerd met bijvoorbeeld `<!-- alleen klein/middel -->`. Haal ze weg als ze niet passen.
4. Schrijf kort. Een klein project mag een PROJECT_MASTER van een halve pagina hebben.
5. Weet je iets nog niet? Schrijf dan `Nog open — vraag aan Tom` in plaats van iets te verzinnen.
6. Kopieer `UPOS_RULES.md` ongewijzigd uit de hoofdmap van de `upos`-repository. Het versienummer bovenaan laat zien welke versie het project volgt.

## Mappen in een project

Maak alleen mappen die echt nodig zijn. Geen lege mappen "voor later".

```
project/
├── README.md
├── upos/             ← de UPOS-documenten
├── src/              ← de code (naam hangt af van de techniek)
├── tests/            ← als er tests zijn
├── docs/             ← alleen bij middel/groot, en alleen als er echt iets in moet
└── .github/          ← automatische controles en sjablonen (fase D)
```
