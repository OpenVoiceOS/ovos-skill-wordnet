# Languages

<!-- agent-hint
covers: what each locale supports and the limits for languages other than English
source: ovos_skill_wordnet/locale/
generated: no
verify: python3 docs/check_examples.py
see: docs/voice-commands.md, docs/settings.md
-->

This page shows what works in each locale.

The "Request" column shows the first sentence of `search_wordnet.intent` in that locale.
The "No answer" column shows whether `no_answer.dialog` is translated or has the English text.
The last column shows whether the skill has a `query_templates.intent` file to remove question words.

| Locale | Request | "No answer" sentence | Removes question words |
|---|---|---|---|
| `pt-PT` | `o que diz (o\|a) wordnet sobre {word}` | English | no |
| `pt-BR` | `pergunte ao wordnet sobre {word}` | translated | yes |
| `es-CO` | `Busca {word} en Word Net` | English | no |
| `fr-FR` | `Demande à WordNet des informations sur {word}` | English | no |
| `it-IT` | `chiedere wordnet su {word}` | English | no |
| `de-DE` | `Befrage Wordnet über {word}` | English | no |
| `nl-NL` | `zoek in WordNet naar {word}` | translated | no |
| `da-DK` | `hvad siger word net om {word}` | English | yes |
| `kab` | `steqsi (word net\|wordnet) ɣef {word}` | translated | yes |
| `hi-IN` | not supported | not supported | not supported |
| `bn-IN` | not supported | not supported | not supported |
| `mwr` | not supported | not supported | not supported |
| `ar-XX` | `ابحث في ووردنت عن {word}` | translated | no |
| `bg-BG` | `търси в уърднет {word}` | translated | no |
| `ca-ES` | `(cerca\|busca) (en el tesaure\|al tesaure\|en la xarxa de mots\|a la xarxa de mots\|en el diccionari de sinònims\|al diccionari de sinònims) {word}` | English | no |
| `cmn-CN` | `在WordNet中搜索{word}` | translated | no |
| `el-GR` | `ψάξε στο WordNet για {word}` | translated | no |
| `en-US` | `ask (word net\|wordnet) about {word}` | English | yes |
| `es-ES` | `Busca {word} en Word Net` | English | no |
| `eu-ES` | `bilatu word net datu-basean {word}` | English | no |
| `fa-IR` | `از (وردنت\|wordnet) درباره {word} بپرس` | translated | no |
| `fi-FI` | `hae WordNetistä {word}` | translated | no |
| `gl-ES` | `preguntar a word net sobre {word}` | English | no |
| `he-IL` | `חפש ב-WordNet {word}` | translated | no |
| `hr-HR` | `pretraži WordNet za {word}` | translated | no |
| `id-ID` | `cari di WordNet {word}` | translated | no |
| `is-IS` | `leita í WordNet að {word}` | translated | no |
| `ja-JP` | `WordNetで{word}を検索して` | translated | no |
| `lt-LT` | `ieškoti WordNet {word}` | translated | no |
| `nb-NO` | `søk i WordNet etter {word}` | translated | no |
| `nn-NO` | `søk i WordNet etter {word}` | translated | no |
| `pl-PL` | `szukaj w WordNet {word}` | translated | no |
| `ro-RO` | `caută în WordNet {word}` | translated | no |
| `ru-RU` | `спроси (ворднет\|wordnet) о {word}` | translated | no |
| `sk-SK` | `hľadaj v WordNet {word}` | translated | no |
| `sl-SI` | `išči v WordNet {word}` | translated | no |
| `sv-SE` | `sök i WordNet efter {word}` | translated | no |
| `th-TH` | `ค้นหาใน WordNet {word}` | translated | no |
| `zsm-MY` | `cari dalam WordNet {word}` | translated | no |

In `fi-FI`, the requests that name WordNet match no intent.
The sentences use a case form such as `WordNetistä`, and `search_wordnet.required` has only `wordnet` and `word net`.
The `he-IL` request with the joined prefix `ב-WordNet` breaks the same whole-word rule, but `ovos-m2v-pipeline` matches it.
See [issue 168](https://github.com/OpenVoiceOS/ovos-skill-wordnet/issues/168).

## Languages without WordNet data

The WordNet plugin has no lexicon for Persian, Kabyle and Russian.
For Arabic, the plugin asks for the lexicon `omw-ar:1.4`, but the index of the `wn` package names it `omw-arb:1.4`, so the download fails.
See [issue 23](https://github.com/OpenVoiceOS/ovos-wordnet-plugin/issues/23).
In `ar-XX`, `fa-IR`, `kab` and `ru-RU` each lookup finds nothing.

The plugin uses Open English WordNet 2024 for English, ODENet for German and OMW 1.4 lexicons for the other languages.
The list is `_WORDNET_IDS` in [ovos-wordnet-plugin](https://github.com/OpenVoiceOS/ovos-wordnet-plugin).

## Definitions in other languages

Many lexicons have words but no definitions.
When a sense has no definition in your language, the plugin translates an English definition.
It first looks for the same spelling in the English WordNet.
Thus a word that is also an English word can get the definition of the English word.

When no translation plugin loads, or the translation fails, the definition stays in English.
The labels in a passage, such as "noun", "Also known as" and "Example", are in English.

## Questions without the name WordNet

The Common Query handler answers a question only when it can find the word.
It can do this only in the locales with "yes" in the last column.
The Common Query pipeline sends only a sentence of three or more words that has a question word.
Thus a word that you say alone gets no answer.

The fallback handler can also use the question patterns of the plugin.
The plugin has patterns for Catalan, Danish, German, English, Spanish, Basque, French, Galician, Italian and Portuguese.
The Spanish patterns start with `¿`, so a sentence without that character does not match them.
See [issue 24](https://github.com/OpenVoiceOS/ovos-wordnet-plugin/issues/24).

The OMW 1.4 lexicons that the plugin downloads hold no antonyms, hypernyms, hyponyms or holonyms.
Thus no question gets one of these relations in Catalan, Danish, Spanish, Basque, French, Galician, Italian or Portuguese.
See [issue 25](https://github.com/OpenVoiceOS/ovos-wordnet-plugin/issues/25).

The plugin reads antonyms only from links between word senses.
The German lexicon ODENet 1.4 holds only two such links.
Thus a German antonym question usually gets no answer.
See [issue 26](https://github.com/OpenVoiceOS/ovos-wordnet-plugin/issues/26).

In the `pt-BR` and `da-DK` files the question words include the words for antonym and synonym.
When the skill removes such words, it gives a definition of the word, for example for `antonym til {word}` in `da-DK`.
Other questions about an antonym in these locales get no answer.
See [issue 174](https://github.com/OpenVoiceOS/ovos-skill-wordnet/issues/174).

In the other languages, use the request that names WordNet.
In `fi-FI`, that request matches no intent.

---
[← Prev](voice-commands.md) · [Home](index.md) · [Next →](settings.md)
