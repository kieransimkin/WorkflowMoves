import runpy
import unittest
from pathlib import Path

api = runpy.run_path(str(Path(__file__).with_name("tero_lrc.py")))
render, verify = api["render"], api["verify"]
clock = (1000, 130000)


def line(a, b):
    return dict(start_frame=a, end_frame=b, text="A")


class TeroTests(unittest.TestCase):
    def test_precise_word_input(self):
        source = "[offset:0]\n[00:15.140]<00:15.140>Voilà —<00:16.000> yes<00:17.100>\n[00:44.612494]\n"
        lines, _ = api["combined_lrc"].parse(source, *clock)
        self.assertEqual(render(lines, *clock), "[00:15.14]Voilà — yes\r\n[00:44.61]\r\n")

    def test_strict_readback(self):
        for fraction in ("1", "140", "140000"):
            with self.assertRaises(ValueError):
                verify(f"[00:15.{fraction}]A\n[00:16.00]\n", [line(15140,16000)], *clock)

    def test_carry_and_gap(self):
        rows = [line(59996,61005), line(62000,63000), line(63000,64000)]
        self.assertEqual(render(rows,*clock).splitlines(),
                         ["[01:00.00]A","[01:01.01]","[01:02.00]A","[01:03.00]A","[01:04.00]"])

    def test_refuse_collapsed_or_overlapping_line(self):
        for rows in ([line(1,3)], [line(0,999),line(998,2000)]):
            with self.assertRaises(ValueError):
                render(rows,*clock)

    def test_too_long(self):
        with self.assertRaises(ValueError):
            render([line(0,6000000)],1000,6000001)


if __name__ == "__main__":
    unittest.main()
