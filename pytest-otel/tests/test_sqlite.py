import sqlite3
from contextlib import closing


def test_sqlite_finds_the_saved_widget():
    with closing(sqlite3.connect(":memory:")) as connection:
        cursor = connection.cursor()
        cursor.execute("CREATE TABLE widgets (id INTEGER PRIMARY KEY, name TEXT)")
        cursor.execute("INSERT INTO widgets (name) VALUES (?)", ("Example widget",))
        row = cursor.execute("SELECT name FROM widgets WHERE id = ?", (1,)).fetchone()

        assert row == ("Example widget",)


def test_sqlite_sorts_widget_names():
    with closing(sqlite3.connect(":memory:")) as connection:
        row = connection.cursor().execute(
            "SELECT column1 FROM (VALUES (?), (?)) ORDER BY column1", ("Zebra", "Anvil")
        )

        assert row.fetchall() == [("Anvil",), ("Zebra",)]
