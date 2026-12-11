# QUALITY_PROTOCOL — kwaliteit en veiligheid

> Versie 1.0 · Hoort bij [UPOS_RULES.md](UPOS_RULES.md), regels 12–19.

## 1. Vier mogelijke testuitslagen

Elke controle krijgt precies één van deze uitslagen. Niets anders.

| Uitslag | Betekent |
|---|---|
| **Geslaagd** | Uitgevoerd en goed gegaan. |
| **Mislukt** | Uitgevoerd en er ging iets fout. |
| **Niet uitgevoerd** | Niet gedaan (en Claude zegt waarom). |
| **Geblokkeerd** | Kon niet, omdat iets anders in de weg zat (bijvoorbeeld geen toegang). |

"Zou moeten werken" is geen uitslag.

## 2. Drie lagen controle

Denk aan een auto die van de band komt: eerst controleert de monteur zelf, dan de keuringsmachine, dan maakt de koper een proefrit.

| Laag | Wie | Wanneer | Wat |
|---|---|---|---|
| **1. Lokaal** | Claude (met de hulp-agents) | Vóór het uploaden | Tests draaien, code nakijken, beveiliging, bestaande functies nog oké? |
| **2. Automatisch** | GitHub Actions (een robot die bij elke upload controles draait) | Bij elk pull request | Bouwt het? Slagen de tests? Zie §3. |
| **3. Met de ogen** | Tom | Op de preview | Doet het wat het moet doen? Voelt het goed? |

Een preview die werkt bewijst **niet** dat alles klopt. Daarom zijn alle drie de lagen nodig.

## 3. Welke automatische controles bij welke grootte

| Controle | Wat is het | Klein | Middel | Groot |
|---|---|:-:|:-:|:-:|
| **Build** | Kan het project gebouwd worden zonder fouten? | ✓ | ✓ | ✓ |
| **Tests** | Draaien de geschreven tests goed? | als er tests zijn | ✓ | ✓ |
| **Linting** | Een "spellingscontrole" voor code: stijl en slordigheden | – | ✓ | ✓ |
| **Typecheck** | Klopt het soort gegevens (getal, tekst) overal? | – | als de taal het heeft | ✓ |
| **Geheimen-scan** | Staat er per ongeluk een wachtwoord of sleutel in de code? | ✓ | ✓ | ✓ |
| **Afhankelijkheden** | Zijn gebruikte bouwstenen van anderen veilig en actueel? | – | ✓ | ✓ |
| **Beveiligingsscan** | Bekende zwakke plekken in de code | – | – | ✓ |

**Verplichte controles moeten slagen.** Een pull request met een rood kruisje wordt niet ter goedkeuring aangeboden, behalve als Claude uitlegt waarom en Tom dat accepteert.

## 4. Wat Claude per wijziging controleert

Alleen wat van toepassing is:

- Doet de functie wat de taak vraagt (de acceptatiecriteria)?
- Werkt alles wat al bestond nog? (regressie = iets dat eerst werkte en nu kapot is)
- Werkt het op telefoon, tablet en computer?
- Wat gebeurt er bij foute invoer of als het internet wegvalt?
- Wordt data goed opgeslagen en alleen aan de juiste persoon getoond?
- Is het toegankelijk? (groot genoeg, goed contrast, met toetsenbord te bedienen)
- Is het snel genoeg?

## 5. Veiligheidsregels

1. **Geen geheimen in code.** Sleutels en wachtwoorden alleen in omgevingsvariabelen (beveiligde instellingen in Vercel/Supabase).
2. **Minimale rechten.** Elke gebruiker en elk onderdeel mag alleen wat nodig is.
3. **Productiegegevens beschermen.** Testen gebeurt met nepgegevens.
4. **Databasewijzigingen** gaan altijd via een migratie (een vastgelegd stappenplan voor de database) met een terugweg-plan. De `migration-auditor` kijkt mee.
5. **Bouwstenen van anderen** (pakketten, bibliotheken) alleen van betrouwbare bronnen, en up-to-date houden.
6. **Back-ups** van productiedata zijn geregeld voordat er iets risicovols gebeurt.
7. **Beveiligingsrisico's** komen in het risicoregister (of `PROJECT_STATUS.md` bij kleinere projecten).
8. **Twijfel? Stop en meld.**

## 6. Terugdraaien (rollback)

Gaat er iets mis na het live zetten:

1. Claude meldt het meteen aan Tom, in gewone woorden.
2. **Snelle route:** in Vercel kan de vorige live-versie met één klik worden teruggezet (Claude geeft een stappenplan). Dit kost Tom een minuut.
3. **Nette route:** Claude maakt daarna een `hotfix/*`-tak met het herstel, via de normale bouwcyclus.
4. Bij databasewijzigingen: het terugweg-plan van die migratie volgen. Pas na Toms akkoord.

Het precieze Vercel-stappenplan staat in de Vercel-handleiding (volgt in fase E).
