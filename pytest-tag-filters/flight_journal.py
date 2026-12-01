def flight_slug(title):
    return "-".join(title.lower().split())


def search_flight_titles(titles, query):
    return [title for title in titles if query.lower() in title.lower()]


def normalize_email(email):
    return email.strip().lower()


def pilot_profile_path(username):
    return f"/pilots/{username}"
