#!/usr/bin/env python3
"""Print the wording of one article of a Spanish law as it stands today.

Reads the BOE open-data API for consolidated legislation, which returns every
version of an article with the date each came into force. This prints the
latest one, plus the notes that say which norm changed it.

    python3 tools/boe_article.py BOE-A-2015-11430 59        # Estatuto de los Trabajadores, art. 59
    python3 tools/boe_article.py BOE-A-2015-11724 268 --all # every version, oldest first
    python3 tools/boe_article.py --file saved.xml           # parse a saved response

The block id is "a" + the article number (a59, a268). Additional and transitional
provisions use other ids (da1, dt11...): pass --block to name one exactly.

Standard library only. No key, no account.
"""
import argparse
import html
import re
import sys
import urllib.request

API = "https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/{law}/texto/bloque/{block}"
VERSION = re.compile(r"<version\b([^>]*)>(.*?)</version>", re.S)
ATTR = re.compile(r'(\w+)="([^"]*)"')
NOTE = re.compile(r"<blockquote\b.*?</blockquote>", re.S)


def url_for(law, block):
    return API.format(law=law, block=block)


def text_of(fragment):
    """Paragraphs of an XML fragment as plain lines."""
    lines = []
    for p in re.findall(r"<p\b[^>]*>(.*?)</p>", fragment, re.S):
        line = html.unescape(re.sub(r"<[^>]+>", "", p))
        line = " ".join(line.split())
        if line:
            lines.append(line)
    return lines


def iso(yyyymmdd):
    s = yyyymmdd or ""
    return f"{s[:4]}-{s[4:6]}-{s[6:8]}" if len(s) == 8 and s.isdigit() else "unknown"


def parse(xml):
    """Return the versions of the block, oldest first.

    Each is a dict: in_force (ISO date), published, changed_by (BOE id of the norm
    that produced this wording), text (list of lines), notes (list of lines).
    Raises ValueError when the response holds no version, so that an empty or
    error response can never pass for "the article says nothing".
    """
    versions = []
    for attrs, body in VERSION.findall(xml):
        a = dict(ATTR.findall(attrs))
        notes = []
        for block in NOTE.findall(body):
            notes.extend(text_of(block))
        versions.append({
            "in_force": iso(a.get("fecha_vigencia")),
            "published": iso(a.get("fecha_publicacion")),
            "changed_by": a.get("id_norma", ""),
            "text": text_of(NOTE.sub("", body)),
            "notes": notes,
        })
    if not versions:
        raise ValueError("no version found in the response: wrong law id, wrong block id, or an error page")
    versions.sort(key=lambda v: v["in_force"])
    return versions


def current(versions, today):
    """The latest version already in force on `today` (ISO date)."""
    live = [v for v in versions if v["in_force"] != "unknown" and v["in_force"] <= today]
    return (live or versions)[-1]


def pending(versions, today):
    """Versions published but not yet in force on `today`."""
    return [v for v in versions if v["in_force"] != "unknown" and v["in_force"] > today]


def render(v, source):
    out = [f"In force since: {v['in_force']}   (wording from {v['changed_by']})", f"Source: {source}", ""]
    out += v["text"]
    if v["notes"]:
        out += ["", "Change notes:"] + [f"  - {n}" for n in v["notes"]]
    return "\n".join(out)


def main(argv=None):
    import datetime
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("law", nargs="?", help="BOE id of the consolidated law, e.g. BOE-A-2015-11430")
    ap.add_argument("article", nargs="?", help="article number, e.g. 59")
    ap.add_argument("--block", help="exact block id instead of an article number, e.g. dt11")
    ap.add_argument("--file", help="parse a saved API response instead of fetching")
    ap.add_argument("--all", action="store_true", help="print every version, oldest first")
    ap.add_argument("--today", default=datetime.date.today().isoformat(), help="ISO date to treat as today")
    args = ap.parse_args(argv)

    if args.file:
        source = args.file
        xml = open(args.file, encoding="utf-8").read()
    else:
        if not args.law or not (args.article or args.block):
            ap.error("give a law id and an article number, or --file")
        source = url_for(args.law, args.block or f"a{args.article}")
        req = urllib.request.Request(source, headers={"Accept": "application/xml", "User-Agent": "regulation-agents"})
        with urllib.request.urlopen(req, timeout=30) as r:
            xml = r.read().decode("utf-8")

    try:
        versions = parse(xml)
    except ValueError as e:
        print(f"UNVERIFIED: {e}\nSource tried: {source}", file=sys.stderr)
        return 2

    if args.all:
        print("\n\n".join(render(v, source) for v in versions))
    else:
        print(render(current(versions, args.today), source))
        for v in pending(versions, args.today):
            print(f"\nWARNING: a new wording comes into force on {v['in_force']} (from {v['changed_by']}). Run with --all to read it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
