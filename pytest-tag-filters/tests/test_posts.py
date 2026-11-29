import pytest

from blog import post_slug, search_titles


class TestPost:
    @pytest.mark.execution_tag("component", "model")
    def test_blog_post_slug_joins_lowercase_words(self):
        assert post_slug("  Making Tea  ") == "making-tea"

    @pytest.mark.execution_tag("component", "frontend")
    def test_blog_search_matches_titles_regardless_of_case(self):
        assert search_titles(["Making Tea", "Making Coffee"], "tea") == ["Making Tea"]
