import unittest

import demo


class TestDemo(unittest.TestCase):
    def setUp(self):
        self.merges = demo.train(demo.SAMPLE, 10)

    def test_frequent_word_is_one_token(self):
        self.assertEqual(demo.tokenize("low", self.merges), ["low_"])

    def test_unseen_word_falls_back_to_characters(self):
        self.assertEqual(demo.tokenize("zz", self.merges), ["z", "z", "_"])

    def test_round_trip(self):
        text = "newest widest zebra"
        joined = "".join(demo.tokenize(text, self.merges))
        self.assertEqual(joined.replace("_", " ").strip(), text)


if __name__ == "__main__":
    unittest.main()
