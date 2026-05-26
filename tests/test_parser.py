import pytest
from kindle_clippings.parser import parse_clippings, Clipping

def test_parse_clippings(tmp_path):
    # Create a mock My Clippings.txt
    mock_content = """The Pragmatic Programmer (Andrew Hunt)
- Your Highlight on Location 123-124 | Added on Monday, May 25, 2026 02:30 PM

This is a highlight.
==========
Clean Code (Robert Martin)
- Your Note on Location 456 | Added on Tuesday, May 26, 2026 03:45 PM

This is a note.
=========="""

    mock_file = tmp_path / "My Clippings.txt"
    mock_file.write_text(mock_content)

    clippings = parse_clippings(str(mock_file))
    assert len(clippings) == 2
    assert clippings[0].title == "The Pragmatic Programmer"
    assert clippings[0].author == "Andrew Hunt"
    assert clippings[0].content == "This is a highlight."
    assert clippings[1].content == "This is a note."