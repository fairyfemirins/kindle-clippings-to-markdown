import argparse
from kindle_clippings.parser import parse_clippings
from kindle_clippings.exporter import export_to_markdown

def main():
    parser = argparse.ArgumentParser(description="Convert Kindle My Clippings.txt to Markdown.")
    parser.add_argument("input", help="Path to My Clippings.txt")
    parser.add_argument("-o", "--output", default="output.md", help="Output Markdown file path")
    args = parser.parse_args()

    clippings = parse_clippings(args.input)
    export_to_markdown(clippings, args.output)
    print(f"Exported {len(clippings)} clippings to {args.output}")

if __name__ == "__main__":
    main()