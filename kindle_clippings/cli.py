"""
CLI interface for Kindle Highlights to Markdown.
"""

import click
import os
from .parser import parse_clippings
from .exporter import export_to_markdown, export_to_json


@click.group()
def cli():
    """Convert Kindle highlights to markdown or JSON."""
    pass


@cli.command()
@click.argument('clippings_file', type=click.Path(exists=True))
@click.option('--output-dir', default='output', help='Output directory for markdown files.')
@click.option('--export-format', type=click.Choice(['markdown', 'json']), default='markdown', help='Export format.')
def import_clippings(clippings_file: str, output_dir: str, export_format: str) -> None:
    """Import Kindle clippings and export to markdown/JSON."""
    highlights = parse_clippings(clippings_file)
    
    if export_format == 'markdown':
        export_to_markdown(highlights, output_dir)
    elif export_format == 'json':
        export_to_json(highlights, os.path.join(output_dir, 'highlights.json'))
    
    click.echo(f"Imported {len(highlights)} highlights to {output_dir}.")


if __name__ == '__main__':
    cli()