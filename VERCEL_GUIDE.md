# VERCEL_GUIDE — preview, live zetten en terugdraaien

> Versie 1.0 · Hoort bij [APPROVAL_PROTOCOL.md](APPROVAL_PROTOCOL.md) §3 en [QUALITY_PROTOCOL.md](QUALITY_PROTOCOL.md) §6.

## 1. Hoe werkt Vercel binnen UPOS?

Vercel is gekoppeld aan GitHub. Het kijkt mee naar alles wat er in het project gebeurt:

| Wat gebeurt er in GitHub | Wat doet Vercel | Wie ziet het |
|---|---|---|
| Claude uploadt een werktak / opent een pull request | Maakt een **preview**: een proefversie met een eigen link | Alleen Tom (en wie hij toegang geeft) |
| Tom merget naar `main` | Maakt een **productieversie**: de echte, live app | Iedereen |

Vergelijk het met een restaurant: de preview is de proefkeuken, productie is wat er op tafel komt. **Alleen jouw Merge-klik brengt een gerecht van de proefkeuken naar de tafel.**

De previewlink verschijnt vanzelf als reactie van de "Vercel"-bot in het pull request. Claude zet hem ook in zijn rapport.

## 2. Preview en productie gescheiden houden

| | Preview | Productie |
|---|---|---|
| **Wie kan erbij** | Alleen ingelogde teamleden (Vercel Authentication, standaard aan) | Iedereen |
| **Instellingen** (omgevingsvariabelen) | Eigen set, aangevinkt als *Preview* | Eigen set, aangevinkt als *Production* |
| **Database** | Een testdatabase of nepdata | De echte database |

**Regel:** een preview mag nooit zomaar met de echte database praten. Bij projecten met Supabase krijgt de preview een eigen testdatabase (een apart Supabase-project of een Supabase-"branch"). Claude legt de keuze per project vast in `TECHNICAL_ARCHITECTURE.md` of `PROJECT_MASTER.md`.

## 3. Wat Claude zelf kan via de Vercel-koppeling

Claude heeft (in de chat-app) een koppeling met Toms Vercel-account. Daarmee kan Claude:

| Mag Claude zelf | Alleen na Toms uitdrukkelijke toestemming |
|---|---|
| Previews en hun status opzoeken | Iets live zetten of terugdraaien |
| Bouwlogboeken en foutmeldingen lezen | Instellingen van een project veranderen |
| De previewlink in het rapport zetten | Omgevingsvariabelen toevoegen of wijzigen |
| Na een merge controleren of de live-versie goed draait | Projecten aanmaken of verwijderen |

Zo werkt de **automatische statusrapportage**: Claude zoekt na elke upload de preview op, checkt of die gelukt is, en zet de uitkomst in het rapport.

## 4. Nieuw project koppelen aan Vercel (Tom, één keer per project)

1. Ga naar **vercel.com** en log in.
2. Klik rechtsboven op **"Add New…"** en kies **"Project"**.
3. Zoek bij **"Import Git Repository"** je project en klik ernaast op **"Import"**.
4. Laat de voorgestelde instellingen staan. Claude zegt het vooraf als er iets anders moet.
5. Heeft Claude omgevingsvariabelen genoemd? Klap **"Environment Variables"** open en vul ze in. Claude vertelt per variabele bij welke omgeving hij hoort (Production en/of Preview).
6. Klik op **"Deploy"**.

Daarna gaat alles vanzelf: elke werktak krijgt een preview en elke merge naar `main` gaat live.

## 5. Live zetten (release)

1. Tom keurt de preview goed en merget (zie [APPROVAL_PROTOCOL.md](APPROVAL_PROTOCOL.md) §3).
2. Vercel bouwt de productieversie. Dat duurt meestal 1–3 minuten.
3. Claude controleert via de koppeling: is de bouw gelukt, en zijn er foutmeldingen?
4. Claude opent de belangrijkste routes van de live-versie (zie `TEST_STRATEGY.md` of `PROJECT_MASTER.md`).
5. Claude zet de status op `RELEASED` en schrijft het op in `CHANGELOG.md` / `RELEASE_LOG.md`.
6. Gaat er iets mis? Dan volgt Claude meteen §6.

## 6. Terugdraaien (rollback)

### Snelle route: de vorige versie terugzetten

Dit gaat binnen een paar seconden en er wordt niets opnieuw gebouwd. Vercel zet de vorige live-versie gewoon weer vooraan.

**Beperking van het gratis Vercel-pakket (Hobby):** je kunt alleen terug naar de **direct vorige** live-versie, niet naar een oudere.

Claude kan dit via de koppeling doen, maar **alleen nadat Tom "ja, terugdraaien" zegt**. Wil Tom het zelf doen:

1. Ga naar **vercel.com** en open het project.
2. Klik bovenaan op het tabblad **"Deployments"**.
3. Zoek de vorige versie met het label **"Production"** (de tweede van boven met dat label).
4. Klik rechts op de **drie puntjes (⋯)** en kies **"Instant Rollback"**.
5. Bevestig met **"Confirm Rollback"**.

**Let op na een terugdraai:** Vercel zet daarna het automatisch live zetten van nieuwe versies tijdelijk stil, zodat het niet meteen opnieuw misgaat. Claude controleert dat na het herstel en geeft dan een stappenplan om het weer aan te zetten.

### Nette route: herstellen

1. Claude maakt een `hotfix/*`-tak met het herstel.
2. Die gaat door de normale route: tests → pull request → preview → Tom merget.
3. Claude schrijft in `RELEASE_LOG.md` / `CHANGELOG.md` wat er misging en hoe het is opgelost.

### Bij databasewijzigingen

Een rollback in Vercel zet alleen de **app** terug, niet de **database**. Ging er een databasewijziging mee live? Dan volgt Claude het terugweg-plan van die migratie, en alleen na Toms akkoord. Daarom moet elke databasewijziging een terugweg-plan hebben ([UPOS_RULES.md](UPOS_RULES.md) regel 17).

## 7. Grote projecten: extra rem op productie

Bij een groot project kan Tom kiezen voor een extra stap: mergen naar `main` zet dan **niet** meteen live, maar Tom drukt in Vercel nog apart op "Promote to Production". Dat geeft een moment extra om te controleren. Het kost wel een extra handeling bij elke release.

Dit staat standaard **uit**. Claude stelt het alleen voor als het project groot of risicovol is. Tom beslist, en het besluit komt in `DECISIONS.md`. De precieze instelling wordt dan per project uitgewerkt en getest.

## 8. Bekende beperkingen

- Op het gratis Vercel-pakket kan alleen naar de direct vorige versie worden teruggedraaid.
- De preview-beveiliging (alleen ingelogd) geldt voor de automatische preview-links. Wil Tom een preview aan iemand anders laten zien? Dan kan Claude een tijdelijke deel-link maken. Ook dat alleen op Toms verzoek.
- In Toms Vercel-account staan nu twee projecten voor Winesse (`winesse` en `winesse-`). Opruimen is een aparte klus en gebeurt pas als Tom dat vraagt.
