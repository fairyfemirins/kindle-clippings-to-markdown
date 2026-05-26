# Kindle Clippings to Markdown CLI

Convert Kindle "My Clippings.txt" into structured Markdown notes.

## Features
- Parse Kindle "My Clippings.txt" into structured data.
- Export highlights, notes, and bookmarks to Markdown.
- Group by book and sort by location.
- Support for **multi-language metadata** (e.g., `Location` vs `位置`).
- Deduplicate highlights by text + location.
- Export to **Markdown** or **JSON**.

## Installation
```bash
pip install -e .
```

## Usage
```bash
kindle-clippings import-clippings /path/to/My\ Clippings.txt --output-dir notes
```

## Example
**Input (`My Clippings.txt`)**:
```text
The Pragmatic Programmer (Andrew Hunt)
- Your Highlight on Location 123-124 | Added on Sunday, May 17, 2026 12:00:00 AM

The most important thing is to THINK about what you read.
==========
```

**Output (`notes/The Pragmatic Programmer.md`)**:
```markdown
# The Pragmatic Programmer

**Author**: Andrew Hunt

## Location 123-124 | Added on Sunday, May 17, 2026 12:00:00 AM

The most important thing is to THINK about what you read.
```

## License
MIT