"""数据库管理模块"""
import sqlite3
import os
from config import Config
from src.database.schema import SQL_CREATE_TABLES


class DatabaseManager:
    """管理 SQLite 数据库"""

    def __init__(self):
        os.makedirs(Config.DB_DIR, exist_ok=True)
        self.db_path = os.path.join(Config.DB_DIR, "learning.db")
        self._init_db()

    def _init_db(self):
        conn = self._get_conn()
        conn.executescript(SQL_CREATE_TABLES)
        conn.commit()
        conn.close()
        print(f"[DB] 数据库已初始化: {self.db_path}")

    def _get_conn(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL")
        return conn

    def execute(self, sql, params=None):
        conn = self._get_conn()
        try:
            if params:
                cursor = conn.execute(sql, params)
            else:
                cursor = conn.execute(sql)
            conn.commit()
            return cursor
        finally:
            conn.close()

    def fetch_all(self, sql, params=None):
        conn = self._get_conn()
        try:
            if params:
                cursor = conn.execute(sql, params)
            else:
                cursor = conn.execute(sql)
            return [dict(row) for row in cursor.fetchall()]
        finally:
            conn.close()

    def fetch_one(self, sql, params=None):
        conn = self._get_conn()
        try:
            if params:
                cursor = conn.execute(sql, params)
            else:
                cursor = conn.execute(sql)
            row = cursor.fetchone()
            return dict(row) if row else None
        finally:
            conn.close()
