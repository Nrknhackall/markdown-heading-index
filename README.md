# Markdown Heading Index

Extract ATX (`# Heading`) and Setext (underlined) headings from Markdown, with their level and source line number. Fenced code blocks are skipped. Output is a UTF-8 JSON array for easy scripting.

## Requirements

- Python 3.11 or later
- No dependencies or network access

## Usage

```powershell
py markdown_heading_index.py README.md
Get-Content README.md -Raw | py markdown_heading_index.py -
```

The parser recognizes up to three leading spaces, one to six ATX markers, and `=`/`-` Setext underlines, including Setext headings whose text spans multiple lines. The reported line for a multi-line Setext heading is its first text line. It is a focused indexer rather than a complete CommonMark parser; inline HTML and headings inside blockquote/list containers are not specially interpreted.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```
