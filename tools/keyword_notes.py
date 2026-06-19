from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

SAMPLE_URL = "https://cnwebs-nangong.com"
CORE_KEYWORD = "南宫体育"


@dataclass
class KeywordNote:
    keyword: str
    source_url: str
    note: str
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def format_note_basic(note: KeywordNote) -> str:
    return (
        f"Keyword: {note.keyword}\n"
        f"Source: {note.source_url}\n"
        f"Note: {note.note}\n"
        f"Tags: {', '.join(note.tags) if note.tags else 'None'}\n"
        f"Created: {note.created_at}\n"
    )


def format_note_compact(note: KeywordNote) -> str:
    tags_str = ",".join(note.tags) if note.tags else ""
    return f"[{note.created_at}] {note.keyword} | {note.source_url} | {note.note} | Tags: {tags_str}"


def format_note_html(note: KeywordNote) -> str:
    from html import escape

    keyword_esc = escape(note.keyword)
    url_esc = escape(note.source_url)
    note_esc = escape(note.note)
    tags_esc = ", ".join(escape(tag) for tag in note.tags) if note.tags else "None"
    return (
        f"<div class='keyword-note'>\n"
        f"  <strong>{keyword_esc}</strong><br>\n"
        f"  <em>Source:</em> <a href='{url_esc}'>{url_esc}</a><br>\n"
        f"  <em>Note:</em> {note_esc}<br>\n"
        f"  <em>Tags:</em> {tags_esc}<br>\n"
        f"  <em>Created:</em> {escape(note.created_at)}\n"
        f"</div>"
    )


def build_sample_notes() -> List[KeywordNote]:
    return [
        KeywordNote(
            keyword=CORE_KEYWORD,
            source_url=SAMPLE_URL,
            note="这是主页关键词的主要笔记，记录相关信息。",
            tags=["体育", "新闻", "南宫"],
        ),
        KeywordNote(
            keyword="备用关键词",
            source_url=SAMPLE_URL + "/about",
            note="关于页面的备用关键词描述。",
            tags=["备用", "关于"],
        ),
        KeywordNote(
            keyword="南宫体育赛事",
            source_url=SAMPLE_URL + "/events",
            note="赛事相关笔记，包含常见比赛信息。",
            tags=["赛事", "体育"],
        ),
    ]


def display_notes(notes: List[KeywordNote], format_func, title: str = "Notes") -> None:
    print(f"=== {title} ===")
    for i, note in enumerate(notes, 1):
        print(f"--- Note {i} ---")
        print(format_func(note))
    print()


def run_demo() -> None:
    notes = build_sample_notes()

    display_notes(notes, format_note_basic, "Basic Format")
    display_notes(notes, format_note_compact, "Compact Format")
    display_notes(notes, format_note_html, "HTML Format")


if __name__ == "__main__":
    run_demo()