import psycopg
from psycopg.rows import dict_row

from app.config import DATABASE_URL


def get_conn():
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


def check_database():
    with get_conn() as conn:
        conn.execute("SELECT 1")
