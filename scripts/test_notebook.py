"""Regression fixtures are synthetic. Never edit a real lesson in tests."""
import tempfile
import unittest
from pathlib import Path

from bs4 import BeautifulSoup
from fix_md import process_file
from inspect_notes import article, compare, quiz
from notebook import neighbors, select


class NotebookTests(unittest.TestCase):
    def setUp(self):
        self.messages = []

    def report(self, level, message):
        self.messages.append((level, message))

    def test_fences_and_idempotence(self):
        code = "~~~~text\n$$x$$\n\\xleftrightarrow{a}\n1. **\n~~~~\n"
        with tempfile.TemporaryDirectory() as temp:
            page = Path(temp) / "a.md"
            original = code + "`\\xleftrightarrow{b}`\n$$\\xleftrightarrow{c}$$\n"
            page.write_bytes(original.replace("\n", "\r\n").encode())
            before = page.read_bytes()
            process_file(page, check_only=True)
            self.assertEqual(before, page.read_bytes())
            self.assertFalse(process_file(page)[-1])
            fixed = page.read_bytes()
            self.assertTrue(fixed.decode().startswith(code + "`\\xleftrightarrow{b}`"))
            self.assertIn(b"\\overset{c}", fixed)
            process_file(page)
            self.assertEqual(fixed, page.read_bytes())

    def test_duplicate_captions_only(self):
        fig = "<figure><figcaption>図0-2-1</figcaption></figure>"
        article("<article>図0-2-1 と図0-2-1" + fig + "</article>", "0-2", self.report)
        self.assertFalse(self.messages)
        article("<article>" + fig * 2 + "</article>", "0-2", self.report)
        self.assertIn(("ERROR", "図注の番号が重複 図0-2-1"), self.messages)

    def test_numerical_order_across_parts(self):
        ids = ["t/1/1-1.md", "t/0/0-10.md", "t/0/0-9.md", "z/0/0-1.md"]
        self.assertEqual(neighbors(ids), {ids[2]: ids[1], ids[1]: ids[0]})
        self.assertEqual(select(ids, ["docs/t/0"], False, False), ids[1:3])
        with self.assertRaises(ValueError):
            select(ids, ["../other"], False, False)

    def test_quiz_nested_items(self):
        q = BeautifulSoup("<blockquote>確認の問い<ol><li>A<ol><li>a</li></ol></li></ol></blockquote>", "html.parser")
        a = BeautifulSoup("<h3>前節（1-1）の確認問題の解答</h3><ol><li>B</li></ol>", "html.parser")
        quiz(q, a, "1-1", self.report)
        self.assertFalse(self.messages)
        a.ol.append(a.new_tag("li"))
        quiz(q, a, "1-1", self.report)
        self.assertEqual(self.messages[0][0], "REVIEW")

    def test_omissions_request_review(self):
        compare("### 根拠\n【証明】\n【確認の問い】旧", "【確認の問い】新", self.report)
        self.assertEqual(len(self.messages), 3)
        self.assertTrue(all(level == "REVIEW" for level, _ in self.messages))
