import pytest
from kindle_clippings.exporter import export_to_markdown
from kindle_clippings.parser import Clipping

def test_export_to_markdown(tmp_path):
    clippings = [
        Clipping("Test Book", "Test Author", "123-124", "Test content."),
    ]
    output_file = tmp_path / "output.md"
    export_to_markdown(clippings, str(output_file))

    content = output_file.read_text()
    assert "# Test Book" in content
    assert "Test Author" in content
    assert "Test content." in content