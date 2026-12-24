#!/usr/bin/env python3
"""Compare the examples and tables of the README and docs/ with the source files.

Standard library only. It reads the source as text and never imports the package.
"""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "ovos_skill_wordnet"
LOCALE = PKG / "locale"
NOT_SUPPORTED = ("hi-IN", "bn-IN", "mwr")
errors = []
counts = {}


def check(what, ok, detail):
    counts[what] = counts.get(what, 0) + 1
    if not ok:
        errors.append(f"{what}: {detail}")


def read(path):
    return path.read_text(encoding="utf-8")


def lines(lang, name):
    path = LOCALE / lang / name
    if not path.is_file():
        return []
    return [ln.strip() for ln in read(path).splitlines()
            if ln.strip() and not ln.lstrip().startswith("#")]


def expand(line):
    group = re.search(r"\(([^()]*)\)", line)
    if not group:
        return [" ".join(line.split())]
    return [out for alt in group.group(1).split("|")
            for out in expand(line[:group.start()] + alt + line[group.end():])]


def looked_up(question, lang="en-US"):
    """The text that the skill looks up: the model of WordnetSkill.extract_term."""
    patterns = []
    for line in lines(lang, "query_templates.intent"):
        for variant in expand(line):
            head, _, tail = variant.partition("{word}")
            words = lambda text: r"\s+".join(map(re.escape, text.split()))
            patterns.append(r"^\s*" + words(head) + r"\s+(?P<word>.+?)\s*"
                            + (r"\s+" + words(tail) if tail.strip() else "") + r"[\s?.!]*$")
    for pattern in sorted(patterns, key=len, reverse=True):
        found = re.match(pattern, question, re.IGNORECASE)
        if found:
            return found.group("word")
    return "the whole question"


def names_keyword(question):
    return any(re.search(rf"\b{re.escape(k)}\b", question, re.IGNORECASE)
               for k in lines("en-US", "wordnet_query.voc"))


def intent_samples():
    return [s for line in lines("en-US", "search_wordnet.intent") for s in expand(line)]


def matches_intent(request):
    return any(re.fullmatch(re.escape(s).replace(r"\{word\}", ".+"), request)
               for s in intent_samples())


def rows(text, header):
    """The cells of each row of the tables whose header line starts with `header`."""
    out, inside = [], False
    for line in text.splitlines():
        if line.startswith(header):
            inside = True
        elif not line.startswith("|"):
            inside = False
        elif inside and not line.startswith("|---"):
            out.append([c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)[1:-1]])
    return out


readme = read(ROOT / "README.md")
voice = read(ROOT / "docs" / "voice-commands.md")
languages = read(ROOT / "docs" / "languages.md")
settings = read(ROOT / "docs" / "settings.md")
index = read(ROOT / "docs" / "index.md")
source = read(PKG / "__init__.py")

# README sentences
for cells in rows(readme, "| You say"):
    said = re.findall(r'"([^"]+)"', cells[0])[0]
    if said.startswith(("ask ", "search ")):
        check("README request", matches_intent(said), f"{said!r} matches no intent sentence")
    else:
        check("README question", names_keyword(said), f"{said!r} has no wordnet_query.voc phrase")
for dialog in ("unresolved.dialog", "no_answer.dialog"):
    for text in lines("en-US", dialog):
        check("README dialog", f'"{text}"' in readme, f"{dialog} line {text!r} is missing")
for sentence, lang in re.findall(r"`([^`]*\{word\}[^`]*)` \(([a-z]{2}-[A-Z]{2})\)", readme):
    check("README other language", sentence in lines(lang, "search_wordnet.intent"),
          f"{sentence!r} is not a line of {lang}")

# intent sentences
for said in re.findall(r'^- "([^"]*\{word\}[^"]*)"$', voice, re.M):
    check("intent sentence", said.replace("wordnet", "word net") in intent_samples()
          and said in intent_samples(), f"{said!r} is not in en-US")
listed = len(re.findall(r'^- "[^"]*\{word\}[^"]*"$', voice, re.M))
check("intent count", listed == len(lines("en-US", "search_wordnet.intent")), f"page lists {listed}")
for keyword in lines("en-US", "search_wordnet.required"):
    check("required word", f"`{keyword}`" in voice, f"{keyword!r} is missing")

# question tables
for cells in rows(voice, "| Question |"):
    question, term, result = cells[0].strip('"'), cells[1], cells[2]
    claimed = names_keyword(question)
    if not claimed:
        check("question", term == "the whole question" and result == "the skill declines",
              f"{question!r} has no voc phrase, so the fallback declines it")
    else:
        check("question", looked_up(question) == term,
              f"{question!r} looks up {looked_up(question)!r}, the page says {term!r}")

# handler values
tree = ast.parse(source)
priority = next(kw.value.value for node in ast.walk(tree) if isinstance(node, ast.Call)
                and getattr(node.func, "id", "") == "fallback_handler"
                for kw in node.keywords if kw.arg == "priority")
for name, text in (("voice-commands.md", voice), ("settings.md", settings)):
    check("priority", f"priority {priority}" in text, f"{name} does not say priority {priority}")
confidence = re.search(r"return defn, ([\d.]+)", source).group(1)
check("confidence", f"confidence {confidence}" in voice, f"the source says {confidence}")
turns = re.search(r"turns_remaining=(\d+)", source).group(1)
words = {"1": "one", "2": "two", "3": "three", "4": "four", "5": "five"}
check("context turns", f"for {words[turns]} turns" in voice, f"the source says {turns}")
check("settings passed", "config=dict(self.settings)" in source, "the engine gets no settings")

skill_id = re.search(r'entry-points\."ovos\.plugin\.skill"\]\n"([^"]+)"',
                     read(ROOT / "pyproject.toml")).group(1)
check("skill id", f"skills/{skill_id}/settings.json" in settings
      and f'"{skill_id}": ' in settings, f"settings.md does not use {skill_id}")
for block in re.findall(r"```json\n(.*?)```", settings, re.S):
    check("json block", bool(json.loads(block)), "empty block")

# language table
locales = sorted(p.name for p in LOCALE.iterdir() if p.is_dir())
table = {cells[0].strip("`"): cells[1:] for cells in rows(languages, "| Locale")}
check("locale set", sorted(table) == sorted(locales + list(NOT_SUPPORTED)),
      f"difference {sorted(set(table) ^ set(locales + list(NOT_SUPPORTED)))}")
english = lines("en-US", "no_answer.dialog")
for lang in locales:
    if lang not in table:
        continue
    want = [f"`{lines(lang, 'search_wordnet.intent')[0]}`",
            "English" if lines(lang, "no_answer.dialog") == english else "translated",
            "yes" if lines(lang, "query_templates.intent") else "no"]
    check("locale row", table[lang] == want, f"{lang}: page {table[lang]}, files {want}")
check("locale count", f"for {len(locales)} locales" in index, f"index does not say {len(locales)}")

print("compared:", ", ".join(f"{n} {what}" for what, n in counts.items()))
for error in errors:
    print("FAIL", error)
print(f"{len(errors)} differences")
sys.exit(1 if errors else 0)
