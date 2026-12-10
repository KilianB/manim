import unittest

from manimlib.constants import BLUE, DEFAULT_MOBJECT_COLOR, GREEN, RED
from manimlib.mobject.svg.text_mobject import MarkupText, Text
from manimlib.utils.color import color_to_hex


def hex_of(color):
    return color_to_hex(color).upper()


class TextColorKwargTest(unittest.TestCase):
    """`color=` must reach text, which used to apply its own white defaults afterwards."""

    def test_color_reaches_fill_and_glyphs(self):
        for cls in (Text, MarkupText):
            with self.subTest(cls=cls.__name__):
                t = cls("Ab", color=RED)
                self.assertEqual(t.get_fill_color().upper(), hex_of(RED))
                self.assertTrue(all(g.get_fill_color().upper() == hex_of(RED) for g in t))

    def test_explicit_fill_color_wins(self):
        t = Text("Ab", color=RED, fill_color=BLUE)
        self.assertEqual(t.get_fill_color().upper(), hex_of(BLUE))

    def test_color_is_the_base_for_t2c(self):
        # Parts without their own color in t2c take color=, not the default.
        t = Text("Ab", t2c={"A": GREEN}, color=RED)
        self.assertEqual(t[0].get_fill_color().upper(), hex_of(GREEN))
        self.assertEqual(t[1].get_fill_color().upper(), hex_of(RED))

    def test_default_is_unchanged(self):
        self.assertEqual(Text("Ab").get_fill_color().upper(), hex_of(DEFAULT_MOBJECT_COLOR))


if __name__ == "__main__":
    unittest.main()
