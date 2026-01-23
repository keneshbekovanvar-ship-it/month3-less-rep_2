CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    bought INTEGER DEFAULT 0
);
"""

INSERT_ITEM = "INSERT INTO items (name) VALUES (?);"

SELECT_ALL = "SELECT id, name, bought FROM items;"
SELECT_BOUGHT = "SELECT id, name, bought FROM items WHERE bought = 1;"
SELECT_NOT_BOUGHT = "SELECT id, name, bought FROM items WHERE bought = 0;"

UPDATE_STATUS = "UPDATE items SET bought = ? WHERE id = ?;"