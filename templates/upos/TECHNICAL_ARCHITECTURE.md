# TECHNICAL_ARCHITECTURE — [Projectnaam]

> De technische bouwtekening. Goedgekeurd in fase 2.
> Laatst bijgewerkt: [datum] · Goedkeuring Tom: [datum / nog niet]

## 1. Overzicht in gewone woorden

[In 3–5 zinnen: uit welke onderdelen bestaat het systeem en hoe praten ze met elkaar?]

```
[Gebruiker] → [Voorkant op Vercel] → [Database/inlog in Supabase]
                                   → [Externe dienst, bv. AI]
```

## 2. Gekozen techniek

| Onderdeel | Keuze | Alternatieven bekeken | Waarom deze |
|---|---|---|---|
| Voorkant | [...] | [...] | [...] |
| Achterkant / logica | [...] | [...] | [...] |
| Database | [...] | [...] | [...] |
| Inloggen | [...] | [...] | [...] |
| Hosting | Vercel | – | UPOS-standaard |

## 3. Datamodel

<!-- groot: uitgebreid in docs/database/ -->

| Tabel | Wat staat erin | Wie mag het zien/aanpassen |
|---|---|---|
| [...] | [...] | [...] |

## 4. Koppelingen met andere diensten

| Dienst | Waarvoor | Kosten | Sleutel opgeslagen in |
|---|---|---|---|
| [...] | [...] | [...] | [Vercel / Supabase omgevingsvariabele] |

## 5. Beveiliging en privacy

- **Inloggen:** [hoe]
- **Wie mag wat:** [rollen en rechten]
- **Persoonsgegevens:** [welke, waar opgeslagen, hoe lang]
- **Geheimen:** alleen in omgevingsvariabelen, nooit in de code.

## 6. Omgevingen

| Omgeving | Waar | Data |
|---|---|---|
| Preview | Vercel, per pull request | [test-/nepdata] |
| Productie | Vercel, vanuit `main` | Echte data |

## 7. Kosten per maand (schatting)

| Dienst | Nu | Bij [aantal] gebruikers |
|---|---|---|
| [...] | [...] | [...] |

## 8. Technische risico's

<!-- groot: in RISK_REGISTER.md -->
- [...]
