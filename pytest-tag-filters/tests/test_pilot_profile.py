import pytest

from flight_journal import normalize_email, pilot_profile_path


class TestFlightJournalPilot:
    @pytest.mark.execution_tag("component", "model")
    def test_pilot_account_email_discards_surrounding_spaces(self):
        assert normalize_email(" ada@example.com ") == "ada@example.com"

    @pytest.mark.execution_tag("component", "frontend")
    def test_flight_journal_sign_in_normalizes_email_case(self):
        assert normalize_email("Ada@EXAMPLE.COM") == "ada@example.com"

    @pytest.mark.execution_tag("component", "frontend")
    def test_flight_journal_links_to_the_pilot_profile(self):
        assert pilot_profile_path("ada") == "/pilots/ada"

    @pytest.mark.execution_tag("component", "frontend")
    @pytest.mark.skip(reason="Guest pilots cannot submit flight journal entries yet")
    def test_guest_flight_entry_has_no_pilot_profile_link(self):
        assert pilot_profile_path("") is None
