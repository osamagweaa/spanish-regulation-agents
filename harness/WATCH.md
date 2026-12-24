# Weekly watch

A scheduled run that tells a person what changed in the law this week and touches them. Quiet by default.

1. Read the person's `PROFILE.md` if they keep one, and the local `watch-log.md` (ignored by git) for what was already reported.
2. Read the BOE summary for each of the last 7 days (section I, general provisions) and the regional gazette. Open-data summary: `https://www.boe.es/datosabiertos/api/boe/sumario/<YYYYMMDD>`.
3. For each article in `reference/LAW-INDEX.md`, run `tools/boe_article.py`. If the "in force since" date is newer than the date in the index, or the tool warns of a coming wording, that is a change.
4. Open each link in `reference/AIDS-CATALOGUE.md` that is marked with a call or a yearly figure.
5. Keep only what touches the person: their work status, region, housing, residence status.
6. Report at most 5 items, each with what changed, from when, what the person should do and the official link. If nothing touches them, say "no change" in one line.
7. Append the run to `watch-log.md`. Propose an update to `reference/LAW-INDEX.md` as a change for review: the index is public, so it gets rules only, never the person's facts.
