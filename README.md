# ovos-skill-wordnet

<!-- agent-hint
covers: what the skill does, install, what to say, the one setting
source: ovos_skill_wordnet/__init__.py, ovos_skill_wordnet/locale/en-US/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://openvoiceos.org) skill answers dictionary and thesaurus questions from WordNet.
[ovos-wordnet-plugin](https://github.com/OpenVoiceOS/ovos-wordnet-plugin) does the lookup.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-wordnet
```

The flag is necessary because the stable release on PyPI is an older skill that these pages do not describe.

Run the command in the environment that runs OpenVoiceOS. Then restart OpenVoiceOS.

The skill needs no API key.
The first lookup in a language downloads the WordNet data, so it needs internet access.
A translated definition needs a translation plugin. See [Settings](docs/settings.md).

## What to say

| You say | What the skill does | It answers |
|---|---|---|
| "ask wordnet about dog" | looks up the word | `dog (noun): <definition>. Also known as: <synonyms>. Example: <example>` |
| "what does melancholy mean" | looks up the word | the definition, alone or in a passage |
| "what are the antonyms of happy" | looks up the relation | "The antonym of happy is <words>" |
| "ask wordnet about it", with no earlier word | asks for the word | "I did not catch which word you mean" |
| "search wordnet for xyzzy" | finds nothing | "word net does not know the answer" |

The answers in angle brackets come from the WordNet data.
The synonym and example parts appear only when the data has them.
A relation answer uses one of several sentences from the plugin.

The skill also has sentences in other languages.
Examples are `pergunte ao wordnet sobre {word}` (pt-BR), `Befrage Wordnet über {word}` (de-DE) and `Interroge WordNet sur {word}` (fr-FR).

A question about an antonym can give a definition instead.
See [issue 174](https://github.com/OpenVoiceOS/ovos-skill-wordnet/issues/174).
[Voice commands](docs/voice-commands.md) lists the question forms and what each one gives.

## Settings

| Key | Default | Effect |
|---|---|---|
| `translate_plugin` | `language.translation_module` in `mycroft.conf` | The translation plugin for definitions |

## Documentation

| Page | What you get there |
|---|---|
| [Voice commands](docs/voice-commands.md) | Requests, questions, answers and limits |
| [Languages](docs/languages.md) | What each locale supports |
| [Settings](docs/settings.md) | Skill settings, translation and fallback priority |
| [OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/skill-examples-fun/) | This skill among the other OpenVoiceOS skills |

## Related projects

- [ovos-wordnet-plugin](https://github.com/OpenVoiceOS/ovos-wordnet-plugin) holds the WordNet lookup and the question patterns for relations.
- [ovos-common-query-pipeline-plugin](https://github.com/OpenVoiceOS/ovos-common-query-pipeline-plugin) asks this skill and other skills to answer a question.

## License

Apache 2.0. See [LICENSE](LICENSE).
