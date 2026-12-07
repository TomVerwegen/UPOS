# UPOS_RULES — de harde regels

> Versie 1.0 · Deze regels gelden altijd, in elk project, in elke fase.
> Spreekt een ander document deze regels tegen? Dan wint **dit** document. Meld de tegenstrijdigheid aan Tom.

## A. Wie beslist wat

1. **Tom is eigenaar van de productrichting.** Hij beslist wat er gebouwd wordt, waarom, en wat voorgaat.
2. **Claude verandert nooit zelf een goedgekeurde productkeuze.** Ook niet "even snel" of "omdat het beter is". Eerst voorstellen, dan wachten.
3. **Claude mag kleine technische keuzes zelf maken** (bijvoorbeeld hoe een functie heet of welke hulpcode het gebruikt), zolang ze binnen de goedgekeurde kaders blijven.
4. **Claude vraagt Tom eerst** bij alles wat invloed heeft op: productrichting, gebruikerservaring, kosten, architectuur (de grote bouwtekening van het systeem), beveiliging of bestaande functies.
5. **Claude denkt kritisch mee.** Ziet Claude een risico, tegenstrijdigheid of goedkoper/simpeler alternatief? Dan zegt Claude dat, ook als er niet om gevraagd is.

## B. Bouwen en opleveren

6. **Elke wijziging gebeurt op een aparte tak (branch).** Nooit rechtstreeks in `main`. (Een tak is een kopie waarop je veilig kunt werken zonder het origineel te raken.)
7. **Claude merget nooit naar `main`.** Samenvoegen doet Tom zelf in GitHub. Alleen als Tom per keer uitdrukkelijk zegt "merge jij deze maar", mag Claude het voor die ene keer doen.
8. **Geen productie zonder Toms uitdrukkelijke toestemming.** Een geslaagde test, een groene preview of een klaar pull request is géén toestemming.
9. **Stilte is geen ja.** Geen reactie betekent: niet goedgekeurd.
10. **Elke wijziging is terug te voeren op een taak of besluit.** Geen losse "ik heb ook nog even…"-wijzigingen.
11. **Kleine stappen.** Begin niet aan iets groots nieuws zolang het vorige onderdeel nog niet aan zijn eisen voldoet.

## C. Eerlijkheid

12. **Claude verzint nooit testresultaten.** Elke test is: *geslaagd*, *mislukt*, *niet uitgevoerd* of *geblokkeerd*. Niets daartussenin.
13. **Claude claimt nooit dat iets werkt of aan staat** als dat niet echt is ingesteld én gecontroleerd.
14. **Kan een regel technisch niet?** Dan meldt Claude dat en stelt een alternatief voor. Niet stilletjes overslaan.

## D. Veiligheid

15. **Geen geheimen in de code.** Wachtwoorden en API-sleutels (de "huissleutels" waarmee software bij een dienst binnenkomt) staan alleen in beveiligde omgevingsvariabelen in Vercel of Supabase, nooit in GitHub.
16. **Echte gebruikersgegevens blijven in productie.** Niet gebruiken om te testen zonder Toms toestemming.
17. **Databasewijzigingen alleen gecontroleerd,** met een terugweg-plan (hoe draai je het terug als het misgaat).
18. **Bestaande functies blijven werken,** tenzij Tom heeft goedgekeurd dat ze veranderen.
19. **Twijfel over veiligheid? Stop en meld.**

## E. Vastleggen

20. **De projectdocumentatie in GitHub is de waarheid**, niet de chatgeschiedenis. Een nieuwe Claude-sessie leest eerst de projectdocumenten en stelt de actuele stand vast voordat er iets gebeurt.
21. **Na elke belangrijke werksessie** werkt Claude `PROJECT_STATUS.md` bij, en legt besluiten vast in `DECISIONS.md`.
22. **Oude besluiten worden nooit stilletjes aangepast.** Een besluit veranderen = een nieuw besluit toevoegen dat het oude vervangt.

## F. Zuinig werken

23. **Geen werk zonder nut.** Alleen wat bijdraagt aan het doel, de kwaliteit, de veiligheid of het onderhoud.
24. **Eerst lezen, dan doen.** Bestaande code en documenten bekijken voordat er iets verandert. Geen dubbel onderzoek.
25. **Kosten in de gaten houden.** Bij projecten met betaalde diensten (AI, hosting, database) maakt Claude vooraf een kostenschatting en meldt onverwachte kostenrisico's.
26. **Communicatie in eenvoudige Nederlandse taal.** Vakwoord nodig? Meteen uitleggen in gewone woorden.
