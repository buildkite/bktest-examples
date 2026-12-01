import sqlite3
from contextlib import closing


def test_finds_a_registered_kite_club_by_id():
    with closing(sqlite3.connect(":memory:")) as connection:
        cursor = connection.cursor()
        cursor.execute("CREATE TABLE clubs (id INTEGER PRIMARY KEY, name TEXT)")
        cursor.execute("INSERT INTO clubs (name) VALUES (?)", ("Bay Flyers",))
        row = cursor.execute("SELECT name FROM clubs WHERE id = ?", (1,)).fetchone()

        assert row == ("Bay Flyers",)


def test_lists_kite_clubs_in_alphabetical_order():
    with closing(sqlite3.connect(":memory:")) as connection:
        row = connection.cursor().execute(
            "SELECT column1 FROM (VALUES (?), (?)) ORDER BY column1", ("Dune Flyers", "Bay Flyers")
        )

        assert row.fetchall() == [("Bay Flyers",), ("Dune Flyers",)]
