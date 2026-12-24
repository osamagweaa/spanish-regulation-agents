# Spanish regulation agents

**A team of AI agents for real problems with Spanish rules: a coordinator, five specialists and a verifier that reads the law before you see the answer.**

Ask a model "I was fired in Spain, what do I do?" and you get a confident answer from memory, with no date and often the wrong paragraph. Here the same question starts two clocks, computes the last day of each, makes a specialist read the current wording of the article from the official gazette, has a second agent check it, and ends with one thing to do today.

> **بالعربية:** تعيش في إسبانيا وتفضّل الشرح بالعربية؟ [دليلك (Dalilek)](https://dalilek.net) يشرح الإجراءات خطوة بخطوة بمصادرها الرسمية، مع دليل مكاتب ومحامين حسب المدينة.
>
> **Español / English:** [Dalilek](https://dalilek.net) has plain guides to Spanish procedures and a directory of gestorías and immigration lawyers by city. The site reads in Arabic, Spanish and English.

## How it works

```
        your question
              |
        COORDINATOR  (CLAUDE.md)
   intake -> match a case -> route
              |
   +-------+-------+-------+----------+------+
 Labour  Housing   Tax  Procedures   Aids
   |        |       |       |          |
   +--- read the article live (tools/boe_article.py)
   +--- count the deadline    (tools/deadline.py)
              |
          VERIFIER  re-reads every claim, rejects what has no source
              |
   one action now, deadlines on top, official links,
   and a pointer to a human professional when one is needed
```

| Agent | Owns |
|---|---|
| **Coordinator** | Intake, routing, deadlines first, the answer format |
| **Labour** | Dismissal, trial period, wage claims, conciliation, unemployment benefit |
| **Housing** | Rental contracts, protected-housing registers, rent and purchase aids |
| **Tax** | The yearly Renta, who must file, several payers, severance, first steps as self-employed |
| **Procedures** | NIE, TIE, padrón, appointments, certificates |
| **Aids** | Minimum income, unemployment subsidies, social tariffs, eligibility verdicts |
| **Verifier** | Reads the official text itself and returns CONFIRMED, CORRECTED, UNVERIFIED or REJECTED per claim |

## What makes it different

1. **Cases, not topics.** `cases/` holds run sheets for situations that cross areas. "I was dismissed" calls Labour and Tax, and starts a 20-working-day court deadline and a 15-day benefit deadline that have nothing to do with each other. People lose one while handling the other.
2. **The law is read, not remembered.** `tools/boe_article.py` prints the wording of any article in force today from the BOE open-data API, with the date it changed and a warning when a new wording is on its way. The dismissal deadline moved from paragraph 3 to paragraph 4 of its article on 19 Nov 2026. Older answers still cite 3.
3. **Deadlines are computed.** `tools/deadline.py` counts working days, calendar days or months, takes the holidays you give it, and prints a last day and an earlier act-by day.
4. **A second agent checks the first.** The Verifier did not write the draft. Claims without an official source come out.
5. **"Unverified" is an answer.** `reference/LAW-INDEX.md` separates what was read (with the date) from what is only a pointer.
6. **It knows when to stop.** `harness/HUMAN-HELP.md` lists the situations that need a lawyer or a gestor, names the free official route first, and then helps find one.
7. **Nothing personal in the repo.** Your facts stay in local files that git ignores.

## Try it in 5 minutes

**Claude Code**

```
git clone https://github.com/osamagweaa/spanish-regulation-agents
cd spanish-regulation-agents
claude
```

The coordinator and the specialists load by themselves. Ask:

- *"My dismissal letter is dated 2 March and takes effect the same day. I work in Valencia. What do I do?"*
- *"I landed in Madrid on 10 January with a work visa. What has a deadline?"*
- *"My landlord wants the flat back for his son. Contract signed in June 2024."*
- *"I had two employers and then unemployment benefit this year. Do I have to file?"*

**Any other assistant** (ChatGPT, Gemini, Cursor, your own agent): give it this repository and tell it to read `AGENTS.md`. Without subagents it plays each specialist in turn and runs the verifier's checks on its own draft.

**Only the tools**

```
python3 tools/boe_article.py BOE-A-2015-11430 59        # deadlines for labour claims, as in force today
python3 tools/deadline.py 2027-03-01 20 --working --holidays 2027-03-19
python3 tests/test_tools.py && python3 tests/test_harness.py
```

Standard library only. No key, no account.

## When you need a person: Dalilek

Agents read the law. They cannot represent you. When a case needs a lawyer, a graduado social or a gestoría, the agents say so, name the free official route first, and then point to the [Dalilek directory](https://dalilek.net/connectors), which lists offices by city and category.

- **Disclosure:** Dalilek is run by the maker of this repository. The agents say that every time they link to it.
- Dalilek marks an entry "listed" when it comes from a public source and has not been checked, and "verified" only when its team has confirmed it. The agents repeat that label and never call an office recommended.
- **Optional connector:** `.mcp.json` declares Dalilek's assistant connector (`https://dalilek.net/mcp`), so an agent can search the guides and the directory directly. It asks you to sign in with a Dalilek account the first time. No key is stored in this repository. Decline it and the agents fall back to a plain search link.

## Layout

```
CLAUDE.md                 the coordinator: intake, routing, rules, answer format
AGENTS.md                 entry point for assistants that are not Claude Code
.claude/agents/           labour, housing, tax, procedures, aids, verifier
cases/                    run sheets for cross-area situations
harness/HUMAN-HELP.md     when to send someone to a professional, and how
harness/WATCH.md          weekly check for changes in the law
harness/PROFILE.template.md   your facts, copied to a local file git ignores
reference/LAW-INDEX.md    where each rule lives, what it said, the date read
reference/AIDS-CATALOGUE.md   ten aids for a Barcelona resident, with official links
tools/                    boe_article.py, deadline.py
tests/                    offline tests for the tools and the harness
skills/gestor-catalunya/  a single-file skill for claude.ai: tax and work questions in Catalonia
```

## Coverage, honestly

- State law applies everywhere in Spain. Regional examples are for **Catalonia and Barcelona**. For another region the agents are told to find that region's law and portal and to say they did.
- `reference/LAW-INDEX.md` lists 11 articles read on 24 Dec 2026 and 10 topics that are pointers only.
- Aid amounts and thresholds change every year. The catalogue is a dated snapshot.

## Not advice

Educational material about public rules. It is not legal or tax advice and it does not replace a lawyer, a graduado social or a tax adviser. Nothing here files, signs or logs in to anything. You perform every step.

## Contribute

A new case, another region's housing register, a row for the law index. Rules for a pull request:

1. Official sources only, with the date read.
2. Cases say which article to read. They do not restate the law.
3. No personal data, in files or in commit messages.
4. `python3 tests/test_tools.py && python3 tests/test_harness.py` passes.

## Licence

MIT. See `LICENSE`.
