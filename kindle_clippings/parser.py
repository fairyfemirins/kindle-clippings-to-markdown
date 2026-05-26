"""
Parse Kindle's "My Clippings.txt" file into structured data.
Format:
	Book Title (Author)
	- Your Highlight on Location 123-456 | Added on Monday, May 20, 2026
	Highlight text here...
	==========
"""

import re
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Highlight:
    book_title: str
    author: str
    location: str
    date: str
    text: str
    tags: Optional[List[str]] = None
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []


def parse_clippings(file_path: str) -> List[Highlight]:
    """Parse My Clippings.txt and return a list of Highlight objects.
    
    Supports:
    - English and non-English metadata (e.g., "Location" vs "位置").
    - Missing authors or dates.
    - Duplicate highlights (deduplicated by text + location).
    """
    with open(file_path, 'r', encoding='utf-8-sig') as file:
        content = file.read()
    
    # Split into entries
    entries = content.split('==========')
    highlights = []
    seen = set()
    
    for entry in entries:
        entry = entry.strip()
        if not entry:
            continue
        
        # Parse book title and author (fallback for missing author)
        title_author_match = re.match(r'^(.+) \((.+)\)$', entry.split('\n')[0].strip())
        if not title_author_match:
            title_author_match = re.match(r'^(.+)$', entry.split('\n')[0].strip())
            if not title_author_match:
                continue
            book_title = title_author_match.group(1)
            author = "Unknown Author"
        else:
            book_title, author = title_author_match.groups()

        # Parse location and date (fallback for missing location/date, multi-language support)
        meta_match = re.match(r'^- Your (?:Highlight|Note|Bookmark) on (?:Location|位置|Page) (.+?)(?: \| Added on )?(.*)$', entry.split('\n')[1].strip())
        if not meta_match:
            meta_match = re.match(r'^- Your (?:Highlight|Note|Bookmark) on (.+)$', entry.split('\n')[1].strip())
            if not meta_match:
                continue
            location = meta_match.group(1)
            date = "Unknown Date"
        else:
            location, date = meta_match.groups()
        
        # Extract text
        text = '\n'.join(entry.split('\n')[2:]).strip()
        
        # Deduplicate
        key = (book_title, author, location, text)
        if key in seen:
            continue
        seen.add(key)
        
        highlights.append(Highlight(
            book_title=book_title,
            author=author,
            location=location,
            date=date,
            text=text,
            tags=[]
        ))
    
    return highlights