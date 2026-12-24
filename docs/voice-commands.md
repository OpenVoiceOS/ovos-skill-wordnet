# Voice commands

<!-- agent-hint
covers: the intent, the Common Query handler, the fallback handler, the word context and the limits
source: ovos_skill_wordnet/__init__.py, ovos_skill_wordnet/locale/en-US/
generated: no
verify: python3 docs/check_examples.py
see: docs/languages.md, docs/settings.md
-->

This page shows which requests and questions the skill answers, and what it says.

A request reaches the skill in one of three ways.

```mermaid
flowchart LR
  I["request that names WordNet<br>(search_wordnet.intent)"] --> W["look up the word"]
  C["Common Query"] --> S["remove the question words"] --> D["definition"]
  F["fallback, priority 90"] --> V{"has a phrase of<br>wordnet_query.voc?"}
  V -->|yes| R["remove the question words"] --> Q["definition or relation"]
  V -->|no| X["the skill declines"]
```

## Requests that name WordNet

These sentences are the `search_wordnet` intent in `en-US`:

- "ask wordnet about {word}"
- "search wordnet for {word}"
- "what does wordnet say about {word}"

Each sentence also accepts "word net" as two words.
The file `search_wordnet.required` lists `wordnet` and `word net` as the words that a request must contain.

The skill looks up the text in the `{word}` place and speaks the first result.
The result is a passage with these parts:

```
<word> (<part of speech>): <definition>. Also known as: <synonyms>. Example: <example>
```

The passage has up to four synonyms.
The synonym and example parts appear only when the data has them.
The plugin looks for a noun first, then a verb, an adjective and an adverb.
When the lookup finds nothing, the skill says "word net does not know the answer".

A request of this kind gives definitions.
To get a relation, ask the question without the name WordNet.

### Pronouns and follow-up requests

A pronoun or a determiner is not a word to look up.
The lists are in `pronoun.voc` and `determiner.voc`, and `word.blacklist` refers to them.
For "ask wordnet about it" with no earlier word, the skill says "I did not catch which word you mean".

After a successful request that names WordNet, the skill stores the word as the shared context entry `word`.
The entry stays for three turns.
A later request such as "what does wordnet say about it" can then look up the same word.
[ovos-skill-spelling](https://github.com/OpenVoiceOS/ovos-skill-spelling) can spell it for "spell that".
The test `test/end2end/test_word_context.py` covers both cases.
A question without the name WordNet does not store the word.

## Dictionary questions

A dictionary question does not name WordNet.
Two handlers answer it.

| Handler | What it accepts | What it speaks |
|---|---|---|
| Common Query | a question for which it finds a definition | the definition alone, with confidence 0.6 |
| Fallback, priority 90 | a sentence that has a phrase of `wordnet_query.voc` | the first passage or relation sentence |

The [Common Query pipeline](https://github.com/OpenVoiceOS/ovos-common-query-pipeline-plugin) compares the answers of several skills.
The fallback runs after intent matches and after fallbacks with a smaller priority number.
The order of these stages comes from the intent pipeline of the device.

Before the lookup, the skill removes the question words that `query_templates.intent` lists.
These are the results for `en-US` sentences:

| Question | Text that the skill looks up | Result |
|---|---|---|
| "define ephemeral" | ephemeral | definition |
| "describe serendipity" | serendipity | definition |
| "what does melancholy mean" | melancholy | definition |
| "what is a dog" | dog | definition |
| "what is the definition of stoic" | stoic | definition |
| "meaning of stoic" | stoic | definition |

## Relation questions

The plugin recognizes some relation questions.
The skill must pass the whole question to the plugin for this to work.

| Question | Text that the skill looks up | Result |
|---|---|---|
| "what are the antonyms of happy" | the whole question | antonyms of happy |
| "what are the hypernyms of dog" | the whole question | more general words |
| "what is the hyponym of dog" | the whole question | more specific words |
| "what are the holonyms of wheel" | the whole question | the wholes that a wheel is part of |
| "what are the lemmas of dog" | the whole question | other words for dog |

The answer is one sentence from the plugin, for example "dog is a type of <words>".
It names up to five words.
When WordNet has no such relation for the word, the fallback declines.

## Limits

These `en-US` questions do not give the answer that the words ask for:

| Question | Text that the skill looks up | Result |
|---|---|---|
| "what is the antonym of happy" | happy | a definition of happy, not an antonym |
| "antonyms of happy" | happy | a definition of happy, not an antonym |
| "what is the synonym of happy" | happy | a definition of happy |
| "what are the synonyms of happy" | the whole question | the skill declines |
| "what is a hypernym of dog" | hypernym of dog | the skill declines |
| "what is an apple" | the whole question | the skill declines |
| "what does ibm stand for" | ibm | the skill declines, because WordNet has no entry for ibm |

[Issue 174](https://github.com/OpenVoiceOS/ovos-skill-wordnet/issues/174) records the antonym, synonym, hypernym and "what is an" questions of this table.

For antonyms, say "what are the antonyms of happy".
For synonyms, use the word "lemmas", for example "what are the lemmas of dog".
The plugin reads only the first sense of the word for each part of speech.
When no such sense has another word, as for "happy", the skill declines.
The skill answers "what is a dog", but it does not answer "what is an apple".

---
[Home](index.md) · [Next →](languages.md)
