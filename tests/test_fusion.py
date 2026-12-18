import unittest
from multimodal.fusion import fuse, sample
from multimodal.images import encode_gray


class FusionTests(unittest.TestCase):
    def test_both_sources(self):
        self.assertEqual(fuse(sample(), 80, 5)["priority"], "priority review")

    def test_clean(self):
        self.assertEqual(fuse(encode_gray([[150] * 12 for _ in range(12)]), 25, 1)["priority"], "routine")

    def test_disagreement(self):
        self.assertEqual(fuse(sample(), 25, 1)["priority"], "review")

    def test_invalid_sensor(self):
        with self.assertRaises(ValueError):
            fuse(sample(), float("nan"), 1)

    def test_invalid_image(self):
        with self.assertRaises(ValueError):
            fuse(b"invalid", 25, 1)
