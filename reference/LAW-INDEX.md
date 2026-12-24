# Law index

Where each rule lives, and what the official consolidated text said on the date it was read. **This is a map, not the source.** Before relying on a row, read the article again:

```
python3 tools/boe_article.py <BOE id> <article>
```

"In force since" is the date the current wording started. If the tool shows a later date than this table, the rule changed after the index was written: trust the tool and open a pull request.

All rows read on **24 Dec 2026** from the BOE consolidated-legislation API.

## Work

| Rule | Law | BOE id | Article | In force since | What it said |
|---|---|---|---|---|---|
| Deadlines for labour claims | Estatuto de los Trabajadores | BOE-A-2015-11430 | 59 | 2026-11-19 | Par. 1 and 2: one year for contract and wage claims. Par. 3: three years for pay-discrimination claims. Par. 4: 20 working days to challenge a dismissal, a deadline of caducidad, interrupted by the conciliation request. Par. 5: the same for mobility and substantial changes. |
| Trial period | Estatuto de los Trabajadores | BOE-A-2015-11430 | 14 | 2026-11-19 | Without a collective agreement: at most 6 months for qualified technicians, 2 months for others, 3 months in firms under 25 workers. Fixed-term contracts of 6 months or more: at most 1 month, shorter ones in proportion. Void if the worker already did the same job in the firm. Either side may end it. Ending it because of pregnancy is void. |
| Objective dismissal: form | Estatuto de los Trabajadores | BOE-A-2015-11430 | 53 | 2025-04-03 | Written notice stating the cause. 20 days' pay per year of service, capped at 12 monthly payments, made available with the letter. 15 days' notice. 6 paid hours a week to look for work. Can be challenged like a disciplinary dismissal. |
| Unfair dismissal: effects | Estatuto de los Trabajadores | BOE-A-2015-11430 | 56 | 2015-11-13 | The employer chooses within 5 days between readmission and compensation of 33 days' pay per year, capped at 24 monthly payments. Back pay if readmitted. Older contracts have a transitional rule: read disposición transitoria 11 (`--block dt11`). |
| Conciliation and the clock | Ley reguladora de la jurisdicción social | BOE-A-2011-15936 | 65 | 2025-04-03 | The request suspends caducidad and interrupts prescription. The count resumes the day after the attempt, or after 15 working days if it was not held. After 30 working days the step counts as done. |
| Requesting unemployment benefit | Ley General de la Seguridad Social | BOE-A-2015-11724 | 268 | 2023-03-02 | Request within 15 days of legal unemployment. Requires registering as a job seeker and signing the activity agreement. A late request loses the days in between. Unused paid holiday delays the start. The dismissal itself proves legal unemployment: challenging it is not required. |
| Who gets unemployment benefit | Ley General de la Seguridad Social | BOE-A-2015-11724 | 266 | read 2026-12-24 | Requirements include the minimum contribution period of art. 269.1 within the previous six years and registration as a job seeker. |

## Residence and registration

| Rule | Law | BOE id | Article | In force since | What it said |
|---|---|---|---|---|---|
| Foreigner identity card (TIE) | Ley Orgánica 4/2000 | BOE-A-2000-544 | 4 | 2009-12-13 | Par. 2: foreigners granted a visa or authorisation to stay longer than six months must apply for the card in person within one month of entering Spain or of the grant. |
| Padrón | Ley 7/1985, Bases del Régimen Local | BOE-A-1985-5392 | 16 | 2023-12-21 | Par. 1: the padrón proves residence in the municipality. Non-EU foreigners without long-term residence must renew their entry every two years, or it can be declared lapsed without a hearing. |

## Housing

| Rule | Law | BOE id | Article | In force since | What it said |
|---|---|---|---|---|---|
| Minimum length of a rental | Ley de Arrendamientos Urbanos | BOE-A-1994-26003 | 9 | 2026-10-08 | Compulsory yearly extensions up to 5 years, 7 if the landlord is a legal person. The tenant can refuse an extension with 30 days' notice before the term ends. No term written means one year. A landlord who is a natural person can recover the home for own or close-family use after the first year only if the contract said so, with 2 months' notice. |
| Right to register for protected housing (Catalonia) | Llei 18/2007, dret a l'habitatge | BOE-A-2008-3657 | 95 | 2026-07-14 | Right to be entered in the register of applicants. One entry per household. Requires residence in a Catalan municipality shown by the padrón, income under limits set by regulation, and housing need. Paragraphs after 95.7 were not read. |

## Not read yet: pointers only

Treat everything about these as **unverified** until you read them in your session.

| Topic | Where to read |
|---|---|
| Which days count for the dismissal deadline | LRJS (BOE-A-2011-15936) art. 103 |
| Length and amount of unemployment benefit | LGSS (BOE-A-2015-11724) arts. 269 and 270, and the SEPE page for the year's IPREM |
| Who must file the Renta, thresholds | LIRPF (BOE-A-2006-20764) art. 96, and the AEAT campaign page for the year |
| Exempt dismissal compensation | LIRPF (BOE-A-2006-20764) art. 7.e |
| Rental deposit | LAU (BOE-A-1994-26003) art. 36, plus the regional deposit rule |
| Rent updates and stressed areas | LAU art. 18; Ley 12/2023 (BOE-A-2023-12203) |
| TIE procedure, renewals, forms, fees | RD 1155/2024 (BOE-A-2024-24099) and the immigration portal |
| Nationality by residence | Código Civil (BOE-A-1889-4763) art. 22 |
| State housing plan aids | RD 326/2026 (BOE-A-2026-8872) |
| Ingreso Mínimo Vital | Ley 19/2021 (BOE-A-2021-21007) |
