import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from .fixtures import ASSETS

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "data" / "market_impact_radar.db"
SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def database_path() -> Path:
    return Path(os.environ.get("MARKET_IMPACT_DB_PATH", DEFAULT_DB_PATH))


def connect(path: str | Path | None = None) -> sqlite3.Connection:
    db_path = Path(path) if path is not None else database_path()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database(path: str | Path | None = None) -> None:
    with connect(path) as connection:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        created_at = utc_now()
        connection.executemany(
            """INSERT OR IGNORE INTO assets
               (symbol, name, asset_type, country, sector, aliases_json, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            [(asset.symbol, asset.name, asset.asset_type, None, None, json.dumps([]), created_at) for asset in ASSETS],
        )
