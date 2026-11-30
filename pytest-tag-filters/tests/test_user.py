import pytest

from blog import normalize_email, profile_path


class TestUser:
    @pytest.mark.execution_tag("component", "model")
    def test_blog_account_email_discards_surrounding_spaces(self):
        assert normalize_email(" ada@example.com ") == "ada@example.com"

    @pytest.mark.execution_tag("component", "frontend")
    def test_blog_sign_in_normalizes_email_case(self):
        assert normalize_email("Ada@EXAMPLE.COM") == "ada@example.com"

    @pytest.mark.execution_tag("component", "frontend")
    def test_blog_profile_links_to_the_user(self):
        assert profile_path("ada") == "/users/ada"

    @pytest.mark.execution_tag("component", "frontend")
    @pytest.mark.skip(reason="Anonymous profiles are not implemented")
    def test_blog_profile_omits_link_for_anonymous_users(self):
        assert profile_path("") is None
