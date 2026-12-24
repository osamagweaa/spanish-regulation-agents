# Spanish regulation agents

Two agent playbooks for Claude (or any assistant that can read a file and search the web), written for someone living in Barcelona. Both are educational: they explain rules and watch for changes. Neither files, signs or logs in to any portal. The person performs every filing.

The rules and figures here go stale. Each one carries the date it was read and a link to the official page, so check the source before you rely on it.

| Agent | What it does | Start here |
|---|---|---|
| Gestor | Tax (IRPF, Renta, modelos, Patrimonio in Catalonia, 720/721), Seguridad Social and RETA, contributory unemployment benefit, labour rules, company creation. Weekly watch of BOE, AEAT and DOGC for new rules that touch the person. | `gestor/PLAYBOOK.md` |
| Aids | Public aids from the State, the Generalitat and the Ajuntament de Barcelona: rent subsidies, protected housing, mortgage guarantees, IMV, Renda Garantida, assistance subsidies, social tariffs. Weekly check and eligibility verdicts. | `aids/PLAYBOOK.md` |

Scope split: where an aid is a tax deduction, the aids agent lists it in one line and the Gestor owns the detail.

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

To use the Gestor as a Claude skill, add `gestor/skill/gestor-catalunya/SKILL.md` to your skills.

Living somewhere else in Spain? Keep the state sources (BOE, AEAT, Seguridad Social, SEPE) and swap the Catalan and Barcelona ones for your own comunidad autónoma and town hall.

## Not advice

This is education and planning, not legal, tax or regulated financial advice. Escalate to a licensed professional when the playbooks say so.

## Related

[Dalilek](https://dalilek.net) is an Arabic guide for people living in Spain.

## Licence

MIT. See `LICENSE`.
