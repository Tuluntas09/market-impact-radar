import sqlite3

from .models import CanonicalNewsItem


def find_duplicate(connection: sqlite3.Connection, item: CanonicalNewsItem) -> sqlite3.Row | None:
    if item.url:
        row = connection.execute("SELECT * FROM news_items WHERE url = ?", (item.url,)).fetchone()
        if row:
            return row
    if item.external_id:
        row = connection.execute(
            "SELECT * FROM news_items WHERE source_name = ? AND external_id = ?",
            (item.source_name, item.external_id),
        ).fetchone()
        if row:
            return row
    return connection.execute("SELECT * FROM news_items WHERE content_hash = ?", (item.content_hash,)).fetchone()
