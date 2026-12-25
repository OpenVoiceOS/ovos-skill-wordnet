"""
``voc_list`` must honour the ``lang`` argument it is given instead of
always resolving vocabulary through the skill's own default language.
The skill's default is en-US; a caller asking ``voc_list`` for da-DK
vocabulary must get back da-DK strings, not the en-US ones.
"""
import unittest
from os.path import dirname
from unittest.mock import patch

from ovos_config.config import Configuration
from ovos_spec_tools import SpecMessage
from ovos_utils.messagebus import FakeBus

import ovos_skill_wordnet
from ovos_skill_wordnet import WordnetSkill

DA_PRONOUNS = ["han", "ham", "hans", "hun", "hende", "hendes", "den", "det",
               "dens", "dets", "de", "dem", "deres"]
EN_PRONOUNS = ["he", "him", "his", "she", "her", "hers", "it", "its",
               "they", "them", "their", "theirs"]


class TestVocListLang(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.skill_id = "ovos-skill-wordnet.openvoiceos"
        cls.root_dir = dirname(ovos_skill_wordnet.__file__)

    def setUp(self):
        self.bus = FakeBus()
        self.skill = WordnetSkill()
        self.skill._startup(self.bus, self.skill_id)
        self.addCleanup(self.skill.default_shutdown)

    def test_voc_list_returns_requested_lang_vocab(self):
        self.assertEqual(self.skill.lang, "en-US")

        da_pronoun = self.skill.voc_list("pronoun", lang="da-DK")
        self.assertEqual(sorted(da_pronoun), sorted(DA_PRONOUNS))

        en_pronoun = self.skill.voc_list("pronoun", lang="en-US")
        self.assertEqual(sorted(en_pronoun), sorted(EN_PRONOUNS))

        self.assertNotEqual(sorted(da_pronoun), sorted(en_pronoun))

    def test_registration_carries_the_excluded_words_of_each_language(self):
        # the engine applies word.blacklist, so its <pronoun> and <determiner>
        # references reach the engine as the words of the registered language
        excluded = {}
        bus = FakeBus()
        bus.on(SpecMessage.INTENT_REGISTER_TEMPLATE.value,
               lambda m: excluded.update({m.data["lang"]: m.data["slot_blacklist"]["word"]}))
        with patch.dict(Configuration(), {"lang": "en-US", "secondary_langs": ["pt-BR"]}):
            skill = WordnetSkill()
            skill._startup(bus, self.skill_id)
            self.addCleanup(skill.default_shutdown)
        self.assertEqual(set(excluded), {"en-US", "pt-BR"})
        self.assertLessEqual({"it", "she", "that"}, set(excluded["en-US"]))
        self.assertLessEqual({"ele", "dela", "aquele"}, set(excluded["pt-BR"]))
        self.assertNotIn("she", excluded["pt-BR"])


if __name__ == "__main__":
    unittest.main()
