import sqlite3
from config import DB_NAME
from db.queries import *

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    with get_connection() as conn:
        conn.execute(CREATE_TABLE)

def add_item(name):
    with get_connection() as conn:
        conn.execute(INSERT_ITEM, (name,))
        conn.commit()

def get_items(filter_type="all"):
    with get_connection() as conn:
        if filter_type == "bought":
            return conn.execute(SELECT_BOUGHT).fetchall()
        elif filter_type == "not_bought":
            return conn.execute(SELECT_NOT_BOUGHT).fetchall()
        return conn.execute(SELECT_ALL).fetchall()

def update_item(item_id, status):
    with get_connection() as conn:
        conn.execute(UPDATE_STATUS, (status, item_id))
        conn.commit()
