"""Regression tests for two bugs in `pitch.py stats` found while scoring real pitches (v1.0).

Bug 1: hyphenated technology words ("microservices-based") were never counted, so a pitch
       built around its architecture reported TECH WORDS 0.
Bug 2: "thanks to" in the last sentence ("share what I know thanks to years of mentoring")
       was reported as a thank-you close, although the pitch ends on a statement.

The "still works" classes guard behaviour v1.0 already had right, so a fix cannot trade one
wrong label for another (a genuine "Thank you to my team." must stay a thank-you).

  python3 -m unittest discover -s tests -v                                 # the script in this repo
  PITCH_PY=/path/to/other/pitch.py python3 -m unittest discover -s tests -v  # any other copy, e.g. v1.0
"""
import importlib.util
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.environ.get("PITCH_PY") or os.path.join(HERE, "..", "scripts", "pitch.py")
_spec = importlib.util.spec_from_file_location("pitch", PATH)
assert _spec and _spec.loader, "cannot load %s" % PATH
pitch = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pitch)


def stats_line(text, key):
    for line in pitch.stats(text).splitlines():
        if line.startswith(key):
            return line
    raise AssertionError("no %s line in stats output" % key)


def tech(text):
    """{word: count} from the TECH WORDS line."""
    line = stats_line(text, "TECH WORDS")
    return {w: int(n) for w, n in re.findall(r"(\S+) x(\d+)", line)}


def close(text):
    """'question', 'statement' or 'thank-you' from the CLOSE line."""
    m = re.match(r"CLOSE (\S+):", stats_line(text, "CLOSE"))
    assert m, "unreadable CLOSE line"
    return m.group(1)


# Same shape as the pitch sentences that exposed the bugs.
TECH_SENTENCE = ("I led the design of a microservices-based platform that handles millions of "
                 "event-driven messages a day.")
CLOSE_PITCH = ("Next I want a staff engineer role. I also like to share what I know "
               "thanks to years of mentoring.")


class Bug1HyphenatedTechWords(unittest.TestCase):
    def test_microservices_based_is_counted(self):
        self.assertEqual(tech(TECH_SENTENCE).get("microservices"), 1)

    def test_tech_word_before_a_hyphen(self):
        for text, word in [("We run k8s-native services.", "k8s"),
                           ("I built a React-Native app.", "react"),
                           ("Our Kafka-based pipeline grew.", "kafka"),
                           ("A ci/cd-driven release flow.", "ci/cd"),
                           ("We moved to AWS-hosted Postgres.", "aws")]:
            with self.subTest(text=text):
                self.assertEqual(tech(text).get(word), 1, stats_line(text, "TECH WORDS"))

    def test_tech_word_after_a_hyphen(self):
        self.assertEqual(tech("A cloud-kubernetes platform.").get("kubernetes"), 1)


class TechWordsStillWork(unittest.TestCase):
    def test_plain_words_counted_once(self):
        self.assertEqual(tech("We use Kafka, Java and Kafka again."), {"kafka": 2, "java": 1})

    def test_slash_and_symbol_entries(self):
        self.assertEqual(tech("We set up ci/cd for c# services."), {"ci/cd": 1, "c#": 1})

    def test_no_tech(self):
        self.assertEqual(tech("I grew revenue by 300 percent."), {})

    def test_hyphen_without_tech_part(self):
        self.assertEqual(tech("An event-driven, well-tested system."), {})


class Bug2ThanksToIsNotAThankYou(unittest.TestCase):
    def test_thanks_to_close_is_a_statement(self):
        self.assertEqual(close(CLOSE_PITCH), "statement")

    def test_thanks_to_meaning_because_of(self):
        for last in ["I grew the team thanks to weekly mentoring.",
                     "We doubled revenue thanks to the new pricing engine.",
                     "Thanks to weekly code reviews, two developers now lead teams."]:
            with self.subTest(last=last):
                self.assertEqual(close("I built a platform. " + last), "statement")


class ThankYouCloseStillDetected(unittest.TestCase):
    def test_genuine_thank_you_closes(self):
        for last in ["Thank you.",
                     "Thanks.",
                     "Thanks for listening.",
                     "Thank you for your time!",
                     "That is all, thanks.",
                     "Many thanks.",
                     "Thank you to my team.",
                     "Thanks to you all.",
                     "Thanks to everyone for listening.",
                     "Thanks to all of you.",
                     "Thank-you.",
                     "Thank\u00a0you.",  # non-breaking space, common in pasted text
                     "Also, thank you to the organisers."]:
            with self.subTest(last=last):
                self.assertEqual(close("I built a platform. " + last), "thank-you")

    def test_question_wins_over_thanks(self):
        self.assertEqual(close("I built a platform. Thanks, so what would you do?"), "question")

    def test_plain_statement(self):
        self.assertEqual(close("I built a platform. Now I want to lead a team."), "statement")


if __name__ == "__main__":
    unittest.main()
