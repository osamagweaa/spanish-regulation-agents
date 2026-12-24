# Spanish regulation agents

**Two AI agent playbooks that answer Spanish tax and public-aid questions from official sources only, and tell you when a rule that touches you changes.**

Most answers about Spanish bureaucracy come from blogs, forums or a model's memory, with no date and no source. These playbooks force the opposite: every rule, amount and deadline must be read from BOE, AEAT, Seguridad Social, SEPE, the Generalitat or the town hall in the same session, with the link, the date it was read and the year it applies to. Anything else is labelled "unverified".

> **بالعربية:** هل تعيش في إسبانيا وتفضّل الشرح بالعربية؟ [دليلك (Dalilek)](https://dalilek.net) يشرح الإجراءات الحكومية خطوة بخطوة بمصادرها الرسمية، مع تحديثات القوانين ونشرة مجانية.
>
> Prefer plain guides to running an agent? [Dalilek](https://dalilek.net) explains Spanish procedures step by step in Arabic, with official sources, law updates and a free newsletter.

## What you get

| Agent | What it does | Start here |
|---|---|---|
| **Gestor** | Tax (IRPF, Renta, modelos, Patrimonio in Catalonia, 720/721), Seguridad Social and the self-employed regime, unemployment benefit, labour rules, company creation. Runs a weekly watch of BOE, AEAT and DOGC and reports only what is new and touches you. | `gestor/PLAYBOOK.md` |
| **Aids** | Public aids from the State, the Generalitat and the Ajuntament de Barcelona: rent subsidies, protected housing, mortgage guarantees, Ingreso Mínimo Vital, Renda Garantida, unemployment subsidies, social tariffs. Checks your eligibility and gives a verdict per aid. | `aids/PLAYBOOK.md` |

Both are educational. Neither files, signs or logs in to any portal. You perform every filing.

## What makes it different

1. **Official sources only.** A blog can point to a rule. It can never be the source.
2. **Every figure is dated.** The link, the date read and the year it applies to travel with the number.
3. **"Unverified" is a real answer.** If the official page could not be read, the agent says so and names the page.
4. **No guessing about you.** A missing fact is marked "needs fact" and the agent asks one question.
5. **Verdicts you can act on.** The aids agent answers LIKELY, POSSIBLE, NOT NOW or NO, and names the fact that decides it.
6. **Quiet by default.** The weekly watch reports at most 5 items, and only those with a deadline or money at stake for you.

## Try it in 5 minutes

1. Copy `aids/PROFILE.template.md` to `aids/PROFILE.md` and fill in what you know. Leave the rest as NEEDS FACT.
2. Give your assistant `aids/PLAYBOOK.md`, `aids/CATALOGUE.md` and your profile.
3. Ask: *"Run the weekly check and tell me which aids I may qualify for."*

For tax and work questions, give it `gestor/PLAYBOOK.md` and ask, for example:

- *"I was laid off last week. What do I have to request, where, and by what date?"*
- *"What changed in the BOE this week that affects a salaried worker in Catalonia?"*
- *"I want to invoice a first client. Do I have to register as autónomo first?"*

Using Claude? Add `gestor/skill/gestor-catalunya/SKILL.md` to your skills and the Gestor is available in every chat.

## The aids catalogue

`aids/CATALOGUE.md` holds the rules of each aid with its official link, read on 24 Dec 2026:

| Aid | Run by |
|---|---|
| Rent subsidy, ages 36 to 64 | Generalitat / Consorci de l'Habitatge de Barcelona |
| Protected-housing (HPO) register | Ajuntament de Barcelona |
| Catalan IRPF rent deduction | Agència Tributària |
| Unemployment subsidies | SEPE |
| Ingreso Mínimo Vital | Seguridad Social |
| Renda Garantida de Ciutadania | Generalitat |
| Bo Lloguer Jove | Generalitat |
| ICO first-home mortgage guarantee | ICO |
| Plan Estatal de Vivienda 2026-2030 | State and comunidades autónomas |
| Bono social eléctrico | State |

Figures go stale. Re-read the linked page before you rely on one.

## Layout

```
gestor/
  PLAYBOOK.md                      scope, official sources, answer format, watch procedure
  watch-log.template.md            format of the run log
  skill/gestor-catalunya/SKILL.md  the same agent as a Claude skill
aids/
  PLAYBOOK.md                      scope, source rules, weekly check, report format, verdicts
  CATALOGUE.md                     rules of each aid with official links and the date verified
  PROFILE.template.md              the facts eligibility depends on
  WATCHLIST.template.md            per-person verdicts
  CHANGELOG.template.md
```

## Shared rules

1. Official sources only: BOE, AEAT, DOGC, Agència Tributària de Catalunya, Seguridad Social, SEPE, SOC, Banco de España, CNMV, gencat.cat, barcelona.cat. Anything else is a pointer to the official text.
2. Every figure carries its link, the date it was read and the year it applies to. No source means the word "unverified".
3. A gap in the person's data is never filled with an assumption. The agent asks one question.
4. Figures in this repository go stale. The dates in `aids/CATALOGUE.md` say when each was read.

## Personal data stays out

The playbooks, the skill and the catalogue are reusable and hold no personal facts. The files that do (the eligibility profile, the watchlist with verdicts, the changelog and the Gestor watch log) are created locally from the templates and are listed in `.gitignore`. Do not commit them, and do not paste benefit amounts, income, dates of employment or document contents into a commit message or an issue.

## Use

1. Copy each `*.template.md` to the same name without `.template` and fill it in.
2. Give the agent the playbook for the job, plus the local files.
3. Run the watch on a schedule (weekly works well) or on request.

## Not advice

This is education and planning, not legal, tax or regulated financial advice. Escalate to a licensed professional when the playbooks say so.

## Contribute

Corrections are welcome, with one rule: a pull request that changes a rule or a figure must link the official page and say the date you read it.

Not in Catalonia? Keep the state sources (BOE, AEAT, Seguridad Social, SEPE) and swap the Catalan and Barcelona ones for your own comunidad autónoma and town hall. A pull request with a catalogue for another region is the most useful contribution.

## From the maker of Dalilek

These playbooks come from the same work as [Dalilek (دليلك)](https://dalilek.net), an Arabic guide to living in Spain: residence and paperwork procedures step by step with official sources, a directory of mosques, halal restaurants and advice offices by city, law updates, and a free newsletter. If you know someone in Spain who reads Arabic more easily than Spanish, send them there.

## Licence

MIT. See `LICENSE`.
