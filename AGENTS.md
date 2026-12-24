# AGENTS.md

An OpenVoiceOS skill that answers dictionary and thesaurus questions from WordNet.
`ovos-wordnet-plugin` does the lookup, the relation patterns and the translation.

## Map

| Path | Content |
|---|---|
| `ovos_skill_wordnet/__init__.py` | `WordnetSkill`: the intent, Common Query and fallback handlers |
| `ovos_skill_wordnet/version.py` | Version block, written by the release workflows |
| `ovos_skill_wordnet/locale/<lang>/` | Intent, vocabulary, dialog, blacklist and `skill.json` files |
| `test/unittests/` | Handler and locale tests |
| `test/end2end/` | Routing tests with golden utterances, one file for each locale |
| `docs/` | User pages and `check_examples.py` |

## Setup and tests

The workflows install the system packages `swig` and `libfann-dev`.

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test/unittests      # .github/workflows/build-tests.yml
.venv/bin/pytest test/end2end        # .github/workflows/ovoscope.yml
uvx ruff@0.15.22 check .             # .github/workflows/lint.yml, with its ruff release
python3 docs/check_examples.py       # tables and examples in the docs
```

`test/unittests/test_carrier_extraction.py` uses the real WordNet engine, which downloads lexicons.

## Rules that tests and workflows enforce

- Each `en-US` line of `search_wordnet.intent` names WordNet and has only the `{word}` slot.
- Bare dictionary words such as "define" stay in `wordnet_query.voc`, not in the intent.
- Each locale with `search_wordnet.intent` has a `search_wordnet.required` file with lines that have no slots.
- Each golden row of `search_wordnet` contains a word of that file.
- Each locale has `unresolved.dialog`, `no_answer.dialog` and a golden utterance file.
- `query_templates.intent` exists only in `da-DK`, `en-US`, `kab` and `pt-BR`. A new one needs a change in `test_query_templates_resource.py`.
- The skill registers no intent for `query_templates.intent`, and the locale folder has no `.list` file.
- `skill-check.yml` fails when `en-US` is missing.

Do not edit `version.py` by hand: `release_workflow.yml` writes it.
