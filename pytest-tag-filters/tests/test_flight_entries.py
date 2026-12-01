import pytest

from flight_journal import flight_slug, search_flight_titles


class TestFlightJournalEntry:
    @pytest.mark.execution_tag("component", "model")
    def test_flight_entry_slug_joins_lowercase_title_words(self):
        assert flight_slug("  Dune Flight  ") == "dune-flight"

    @pytest.mark.execution_tag("component", "frontend")
    def test_flight_journal_finds_entry_titles_regardless_of_case(self):
        assert search_flight_titles(["Dune Flight", "Harbor Flight"], "dune") == ["Dune Flight"]
