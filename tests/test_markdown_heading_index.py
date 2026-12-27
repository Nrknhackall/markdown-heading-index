import unittest

from markdown_heading_index import extract_headings


class HeadingTests(unittest.TestCase):
    def test_atx_levels_and_line_numbers(self):
        self.assertEqual(extract_headings("# Top\ntext\n### Deep ##\n"), [
            {"level": 1, "text": "Top", "line": 1},
            {"level": 3, "text": "Deep", "line": 3},
        ])

    def test_atx_indent_and_empty_heading(self):
        self.assertEqual(extract_headings("   ## Spaced\n#\n"), [
            {"level": 2, "text": "Spaced", "line": 1},
            {"level": 1, "text": "", "line": 2},
        ])

    def test_setext_levels(self):
        self.assertEqual(extract_headings("Title\n===\nSubtitle\n---\n"), [
            {"level": 1, "text": "Title", "line": 1},
            {"level": 2, "text": "Subtitle", "line": 3},
        ])

    def test_setext_heading_can_span_multiple_paragraph_lines(self):
        self.assertEqual(extract_headings("Foo *bar\nbaz*\n====\n"), [
            {"level": 1, "text": "Foo *bar baz*", "line": 1},
        ])

    def test_setext_heading_does_not_span_blank_lines(self):
        self.assertEqual(extract_headings("First line\n\nSecond line\n---\n"), [
            {"level": 2, "text": "Second line", "line": 3},
        ])

    def test_fenced_code_ignored(self):
        text = "```md\n# hidden\n```\n# visible\n"
        self.assertEqual(extract_headings(text), [{"level": 1, "text": "visible", "line": 4}])

    def test_tilde_fence_ignored(self):
        self.assertEqual(extract_headings("~~~\n## hidden\n~~~\n## shown"), [{"level": 2, "text": "shown", "line": 4}])

    def test_fence_must_match_character_and_size(self):
        text = "````\n# hidden\n```\n# still hidden\n````\n# shown"
        self.assertEqual(extract_headings(text), [{"level": 1, "text": "shown", "line": 6}])

    def test_fence_closer_cannot_have_trailing_text(self):
        text = "```\n# hidden\n``` not-close\n# still hidden\n```\n# shown"
        self.assertEqual(extract_headings(text), [{"level": 1, "text": "shown", "line": 6}])

    def test_backtick_fence_info_string_cannot_contain_backticks(self):
        text = "```lang`broken\n# visible\n"
        self.assertEqual(extract_headings(text), [{"level": 1, "text": "visible", "line": 2}])

    def test_unicode_line_separator_is_not_a_physical_line_ending(self):
        text = "# first\u2028# still same heading\n# next"
        self.assertEqual(extract_headings(text), [
            {"level": 1, "text": "first\u2028# still same heading", "line": 1},
            {"level": 1, "text": "next", "line": 2},
        ])

    def test_non_heading_hashes_ignored(self):
        self.assertEqual(extract_headings("word # text\n####### too many\n#not heading"), [])

    def test_setext_requires_nonblank_previous_line(self):
        self.assertEqual(extract_headings("\n---\n"), [])

    def test_unicode(self):
        self.assertEqual(extract_headings("# 日本語"), [{"level": 1, "text": "日本語", "line": 1}])

    def test_empty_input(self):
        self.assertEqual(extract_headings(""), [])


if __name__ == "__main__":
    unittest.main()
