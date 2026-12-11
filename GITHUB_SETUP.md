# GITHUB_SETUP — GitHub inrichten voor een UPOS-project

> Versie 1.0 · Hoort bij [QUALITY_PROTOCOL.md](QUALITY_PROTOCOL.md) §3 en [APPROVAL_PROTOCOL.md](APPROVAL_PROTOCOL.md) §4.

## 1. Wat zet Claude in een project?

De sjablonen staan in [`templates/github/`](templates/github/). Claude kopieert ze naar de map `.github/` van het project.

| Bestand | Wat doet het | Klein | Middel | Groot |
|---|---|:-:|:-:|:-:|
| [`PULL_REQUEST_TEMPLATE.md`](templates/github/PULL_REQUEST_TEMPLATE.md) | Vast formulier voor elk pull request, zodat Tom altijd dezelfde informatie krijgt | ✓ | ✓ | ✓ |
| [`workflows/controles.yml`](templates/github/workflows/controles.yml) | Robot die bij elk pull request bouwt, test, stijl controleert en naar geheimen zoekt | ✓ | ✓ | ✓ |
| [`ISSUE_TEMPLATE/`](templates/github/ISSUE_TEMPLATE/taak.yml) | Invulformulieren voor een nieuwe taak of een foutmelding | – | ✓ | ✓ |
| [`dependabot.yml`](templates/github/dependabot.yml) | Houdt bouwstenen van anderen automatisch up-to-date | – | ✓ | ✓ |
| [`workflows/beveiliging.yml`](templates/github/workflows/beveiliging.yml) | Extra beveiligingsscans | – | alleen openbaar | alleen openbaar / Pro |

**`controles.yml` is gemaakt voor JavaScript/TypeScript-projecten** (met een `package.json`). Voor een ander soort project past Claude de stap "Controles" aan, en zegt dat in het pull request.

## 2. Wat kan er op welk account?

| Wat | Openbaar project | Privé, gratis account | Privé, GitHub Pro |
|---|:-:|:-:|:-:|
| Automatische controles (GitHub Actions) | ✓ | ✓ (2000 minuten per maand gratis) | ✓ |
| Dependabot-updates | ✓ | ✓ | ✓ |
| Geheimen-scan via `controles.yml` | ✓ | ✓ | ✓ |
| Extra beveiligingsscans (`beveiliging.yml`) | ✓ | ✗ | ✗ (vraagt een duurder pakket) |
| **Slot op `main`** (ruleset) | ✓ | ✗ | ✓ |

Zonder slot zie je de controles nog steeds als vinkje of kruisje. Ze houden alleen niets technisch tegen. Dan geldt de afspraak uit [UPOS_RULES.md](UPOS_RULES.md) regels 6–8.

## 3. Wat moet Tom zelf instellen?

Claude kan vanuit de chat-app geen GitHub-instellingen veranderen. Deze twee stappenplannen doet Tom, één keer per project.

### 3a. Slot op `main` (alleen openbaar project of GitHub Pro)

**Belangrijk:** doe dit pas nadat de controles minstens één keer hebben gedraaid. Anders kun je ze in stap 9 niet kiezen.

1. Ga naar het project op github.com.
2. Klik bovenaan rechts op het tabblad **"Settings"** (tandwieltje).
3. Klik in het menu links op **"Rules"** en daaronder op **"Rulesets"**.
4. Klik op de groene knop **"New ruleset"** en kies **"New branch ruleset"**.
5. Typ bij **"Ruleset Name"**: `main beschermen`
6. Zet **"Enforcement status"** op **"Active"**.
7. Klik bij **"Target branches"** op **"Add target"** en kies **"Include default branch"**.
8. Laat **"Restrict deletions"** en **"Block force pushes"** aangevinkt staan (dat zijn ze standaard).
9. Vink **"Require status checks to pass"** aan. Klik op **"Add checks"** en typ de namen van de controles. Kies ze uit de lijst die verschijnt.
   - Voor de `upos`-repo: `Links en sjablonen` en `Geheimen-scan`
   - Voor een app-project: `Bouwen en testen` en `Geheimen-scan`
10. Vink **"Require a pull request before merging"** aan. Laat **"Required approvals"** op **0** staan. (Jij kunt je eigen pull requests niet "approven" in GitHub, en jouw klik op Merge is al de goedkeuring.)
11. Klik onderaan op de groene knop **"Create"**.

Daarna kan niemand nog iets in `main` zetten zonder pull request en zonder geslaagde controles. Ook Claude niet, en ook jij niet per ongeluk.

### 3b. Dependabot-meldingen aanzetten (middel en groot)

1. **Settings** → in het menu links **"Advanced Security"** (of **"Code security"**).
2. Zet **"Dependabot alerts"** op **Enable**.
3. Zet **"Dependabot security updates"** op **Enable**.

## 4. Versies vastleggen (releases)

- Na elke live-gang zet Claude een **versielabel** (wordt in fase F getest) (een "tag", zoals `v1.2.0`) op `main` en schrijft het in `RELEASE_LOG.md` of `CHANGELOG.md`.
- Een versielabel is als een bladwijzer in de geschiedenis: je kunt later altijd precies terugzien wat er in die versie zat.
- Wil Tom er een nette "Release"-pagina op GitHub van: **Code** → rechts **"Releases"** → **"Draft a new release"** → kies het label → **"Generate release notes"** → **"Publish release"**. Dit is optioneel.

## 5. Bekende beperkingen

- Claude kan vanuit de chat-app geen pull requests openen. Tom opent ze met één klik via de link die Claude geeft. Vanuit Claude Code in VS Code kan dit mogelijk wel; dat testen we in fase F.
- GitHub-instellingen (slot, Dependabot) zet Tom zelf met de stappenplannen hierboven.
