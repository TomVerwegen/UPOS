# TEST_STRATEGY — [Projectnaam]

> Hoe wordt dit project getest? Aanvulling op [QUALITY_PROTOCOL.md](https://github.com/TomVerwegen/upos/blob/main/QUALITY_PROTOCOL.md) van UPOS.
> Laatst bijgewerkt: [datum]

## 1. Soorten tests

| Soort | Wat test het | Gereedschap | Wanneer |
|---|---|---|---|
| Unit tests | Kleine stukjes code los | [...] | Bij elk pull request |
| Integratietests | Werken onderdelen samen? (bv. app + database) | [...] | Bij elk pull request |
| End-to-end tests | Een hele route zoals een gebruiker hem klikt | [...] | [Bij elk PR / voor een release] |
| Handmatige controle | Tom op de preview | Browser | Elke wijziging |

## 2. Automatische controles in GitHub

| Controle | Verplicht om te mergen? |
|---|---|
| Build | Ja |
| Tests | Ja |
| Linting | Ja |
| Typecheck | [Ja / n.v.t.] |
| Geheimen-scan | Ja |
| Afhankelijkheden | [Ja / waarschuwing] |
| Beveiligingsscan | [Ja / waarschuwing] |

## 3. Testdata

[Waar komt testdata vandaan? Nooit echte gebruikersgegevens zonder Toms toestemming.]

## 4. Wat wordt (nog) niet getest, en waarom

- [...]

## 5. Belangrijkste routes die altijd moeten werken

Deze worden bij elke release opnieuw gecontroleerd:

1. [bv. Inloggen]
2. [...]
