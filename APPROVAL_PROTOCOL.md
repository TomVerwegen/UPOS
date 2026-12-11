# APPROVAL_PROTOCOL — wanneer keurt Tom iets goed?

> Versie 1.0 · Hoort bij [UPOS_RULES.md](UPOS_RULES.md), regels 7–9.

## 1. De vier statussen

Zodra er aan een taak of wijziging gewerkt wordt, heeft die altijd precies één van deze statussen:

| Status | Betekent | Wie zet hem? |
|---|---|---|
| `IN DEVELOPMENT` | Claude is ermee bezig. | Claude |
| `READY FOR REVIEW` | Klaar, getest, preview staat klaar. Tom mag kijken. | Claude |
| `APPROVED` | Tom heeft het **uitdrukkelijk** goedgekeurd. | Alleen Tom |
| `RELEASED` | Het staat echt live voor gebruikers. | Claude, nadat het live staat en is gecontroleerd |

Een taak die nog niet begonnen is, staat op `GEPLAND`. Dat is alleen een startpositie, geen goedkeuringsstatus.

Vergelijk het met een verbouwing: *bezig* → *klaar voor oplevering* → *opdrachtgever tekent af* → *bewoners trekken erin*.

## 2. Wat géén goedkeuring is

- Een test die slaagt.
- Een groen vinkje in GitHub.
- Een preview die werkt.
- Een pull request dat technisch klaar is.
- Geen reactie van Tom.

## 3. De twee goedkeuringsmomenten

Tom keurt in twee aparte stappen goed:

1. **Inhoudelijk akkoord** — Tom heeft de preview bekeken en zegt: "dit is goed".
   Claude zet de status op `APPROVED` en legt dat vast (zie §5).
2. **Akkoord voor productie** — Tom klikt zelf in GitHub op **Merge**.

**Waarom is de merge ook de productieknop?** Vercel zet alles wat in `main` komt automatisch live. Dus: wie merget, zet live. Daarom merget alleen Tom (regel 7).

Wil Tom een keer iets wél samenvoegen maar *niet* live zetten? Dan stelt Claude per project een andere route voor (bijvoorbeeld een `develop`-tak, of automatisch live zetten uitzetten in Vercel). Zie [DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md) §3.

## 4. Hoe "op slot" is `main`?

Dit hangt af van het GitHub-account en of het project openbaar of privé is.

| Situatie | Slot op `main` | Wat beschermt dan? |
|---|---|---|
| **Openbaar project** (zoals `upos` zelf) | **Echt slot** via GitHub-regels: niets in `main` zonder pull request en geslaagde controles. | Techniek + afspraak |
| **Privé project, gratis GitHub** | **Geen technisch slot mogelijk.** GitHub biedt dit alleen met een betaald account. | Afspraak (regels 6–8) + Claude merget nooit + GitHub-controles laten fouten zien |
| **Privé project, GitHub Pro** | Echt slot mogelijk. | Techniek + afspraak |

Eerlijk gezegd: bij een privé project op een gratis account is het slot een **bordje "niet betreden"**, geen deur op slot. Claude houdt zich eraan, maar GitHub dwingt het niet af. Wil Tom later een echt slot op privé projecten, dan is GitHub Pro de route.

## 5. Waar wordt goedkeuring vastgelegd?

Zo veel mogelijk op één vaste plek, zodat het later terug te vinden is:

- **In het pull request**: Tom schrijft een korte reactie zoals *"Akkoord"* of klikt in GitHub op **Review → Approve** (kan alleen als iemand anders het PR heeft gemaakt; anders is een reactie genoeg).
- **Of in de chat**: dan zet Claude in het pull request een reactie *"Goedgekeurd door Tom in de chat op [datum]: [wat precies]"*.
- **In `PROJECT_STATUS.md`**: de status van de taak wordt bijgewerkt.
- **Bij een productbesluit**: ook een regel in `DECISIONS.md`.

## 6. Bij afkeuring

1. Claude leest en ordent de feedback.
2. Claude maakt een kort herstelplan en zet de status terug op `IN DEVELOPMENT`.
3. Claude past het werk aan **op dezelfde tak**.
4. Claude draait de tests opnieuw.
5. Er komt automatisch een nieuwe preview.
6. Status weer op `READY FOR REVIEW`, en Claude vraagt opnieuw om een blik.

## 7. Wat mag Claude zonder te vragen?

| Mag zelf | Eerst vragen |
|---|---|
| Een nieuwe tak maken | Iets samenvoegen in `main` |
| Code schrijven en testen op een tak | Iets live zetten |
| Een pull request openen | Een productkeuze veranderen |
| Previews laten maken | De database van productie aanpassen |
| Documentatie bijwerken | Betaalde diensten toevoegen of uitbreiden |
| Kleine technische keuzes | Instellingen in GitHub, Vercel of Supabase veranderen |
