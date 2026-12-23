# Settings

<!-- agent-hint
covers: the skill setting, the translation plugin, the fallback priority and the data download
source: ovos_skill_wordnet/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/languages.md
-->

This page shows how to configure translation and the fallback priority.

## Skill settings

The settings file is `~/.config/mycroft/skills/ovos-skill-wordnet.openvoiceos/settings.json`.

| Key | Default | Effect |
|---|---|---|
| `translate_plugin` | `language.translation_module` in `mycroft.conf` | The translation plugin for definitions |

The skill gives its settings to the WordNet plugin when it loads.
Restart OpenVoiceOS after a change.

## Translation

A translation plugin is necessary only for a language other than English, when a sense has no definition in that language.
The skill does not install one.

The default OpenVoiceOS configuration names `ovos-translate-plugin-server`.
The package [ovos-translate-server-plugin](https://github.com/OpenVoiceOS/ovos-translate-server-plugin) provides it.
This plugin sends the text to a translation server over the network.
It uses public servers unless you set `host`:

```json
{
  "language": {
    "translation_module": "ovos-translate-plugin-server",
    "ovos-translate-plugin-server": {
      "host": "<URL of your translation server>"
    }
  }
}
```

## Fallback priority

The fallback handler has priority 90.
A smaller number runs earlier.
To change it, set the priority for this skill in `mycroft.conf`:

```json
{
  "skills": {
    "fallbacks": {
      "fallback_priorities": {
        "ovos-skill-wordnet.openvoiceos": 80
      }
    }
  }
}
```

## Data download

The skill loads without network access.
The plugin downloads a WordNet lexicon on the first lookup that needs it.
A translated definition can also need the English lexicon.
When a download fails, the lookup finds nothing.

---
[← Prev](languages.md) · [Home](index.md)
