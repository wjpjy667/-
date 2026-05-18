import os
import sqlite3
from datetime import datetime, timedelta


class ClipboardStorage:
    def __init__(self, db_path="clipboard.db", image_dir="images"):
        self.db_path = db_path
        self.image_dir = image_dir
        os.makedirs(image_dir, exist_ok=True)
        self._init_db()
        self._migrate()

    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL")
        return conn

    def _init_db(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS clipboard_history (
                    id          INTEGER PRIMARY KEY AUTOINCREMENT,
                    type        TEXT    NOT NULL,
                    content     TEXT,
                    image_path  TEXT,
                    preview     TEXT,
                    created_at  TEXT    NOT NULL,
                    is_pinned   INTEGER DEFAULT 0
                )
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_created_at
                ON clipboard_history(created_at DESC)
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_is_pinned
                ON clipboard_history(is_pinned)
            """)

    def _migrate(self):
        with self._connect() as conn:
            cols = {r[1] for r in conn.execute("PRAGMA table_info(clipboard_history)")}
            if "is_starred" not in cols:
                conn.execute("ALTER TABLE clipboard_history ADD COLUMN is_starred INTEGER DEFAULT 0")
            if "note" not in cols:
                conn.execute("ALTER TABLE clipboard_history ADD COLUMN note TEXT")

    def add_entry(self, type, content=None, image_path=None, preview=None):
        now = datetime.now().isoformat(timespec="seconds")
        with self._connect() as conn:
            cursor = conn.execute(
                """INSERT INTO clipboard_history (type, content, image_path, preview, created_at)
                   VALUES (?, ?, ?, ?, ?)""",
                (type, content, image_path, preview, now),
            )
            return cursor.lastrowid

    def get_entries(self, search="", days=3):
        cutoff = (datetime.now() - timedelta(days=days)).isoformat(timespec="seconds")

        query = """SELECT * FROM clipboard_history
                    WHERE created_at >= ? OR is_starred = 1
                    ORDER BY is_pinned DESC, created_at DESC"""
        params = [cutoff]

        with self._connect() as conn:
            rows = conn.execute(query, params).fetchall()

        results = [dict(r) for r in rows]

        if search:
            keyword = search.lower()
            results = [
                r
                for r in results
                if r["type"] == "text"
                and (keyword in (r["content"] or "").lower()
                     or keyword in (r.get("note") or "").lower())
            ]

        return results

    def toggle_pin(self, entry_id):
        with self._connect() as conn:
            row = conn.execute(
                "SELECT is_pinned FROM clipboard_history WHERE id = ?", (entry_id,)
            ).fetchone()
            if row is None:
                return False
            new_val = 0 if row["is_pinned"] else 1
            conn.execute(
                "UPDATE clipboard_history SET is_pinned = ? WHERE id = ?",
                (new_val, entry_id),
            )
            return True

    def toggle_star(self, entry_id):
        with self._connect() as conn:
            row = conn.execute(
                "SELECT is_starred FROM clipboard_history WHERE id = ?", (entry_id,)
            ).fetchone()
            if row is None:
                return False
            new_val = 0 if row["is_starred"] else 1
            conn.execute(
                "UPDATE clipboard_history SET is_starred = ? WHERE id = ?",
                (new_val, entry_id),
            )
            return True

    def set_note(self, entry_id, note):
        with self._connect() as conn:
            conn.execute(
                "UPDATE clipboard_history SET note = ? WHERE id = ?",
                (note, entry_id),
            )
            return True

    def delete_entry(self, entry_id):
        with self._connect() as conn:
            row = conn.execute(
                "SELECT image_path FROM clipboard_history WHERE id = ?", (entry_id,)
            ).fetchone()
            if row is None:
                return False
            if row["image_path"]:
                img_file = os.path.join(self.image_dir, row["image_path"])
                if os.path.exists(img_file):
                    os.remove(img_file)
            conn.execute("DELETE FROM clipboard_history WHERE id = ?", (entry_id,))
            return True

    def cleanup_old(self, days):
        cutoff = (datetime.now() - timedelta(days=days)).isoformat(timespec="seconds")
        with self._connect() as conn:
            rows = conn.execute(
                """SELECT image_path FROM clipboard_history
                   WHERE created_at < ? AND is_starred = 0 AND image_path IS NOT NULL""",
                (cutoff,),
            ).fetchall()
            for r in rows:
                if r["image_path"]:
                    img_file = os.path.join(self.image_dir, r["image_path"])
                    if os.path.exists(img_file):
                        os.remove(img_file)
            cursor = conn.execute(
                "DELETE FROM clipboard_history WHERE created_at < ? AND is_starred = 0",
                (cutoff,),
            )
            return cursor.rowcount

    def get_latest_hash(self):
        with self._connect() as conn:
            row = conn.execute(
                "SELECT content, image_path, type FROM clipboard_history ORDER BY created_at DESC LIMIT 1"
            ).fetchone()
            return dict(row) if row else None
