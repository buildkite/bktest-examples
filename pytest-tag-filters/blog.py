def post_slug(title):
    return "-".join(title.lower().split())


def search_titles(titles, query):
    return [title for title in titles if query.lower() in title.lower()]


def normalize_email(email):
    return email.strip().lower()


def profile_path(username):
    return f"/users/{username}"
