"""The personal market: a real watch list and a private SQLite CRM.

Job postings come from public job board APIs (Greenhouse, Lever, Ashby).
News comes from a news search. People changes come from a CSV the user exports.
No scraping. Nothing leaves the machine except calls to those sources and Claude.
"""


class PersonalMarket:
    def __init__(self, config_path: str):
        raise NotImplementedError

    def tools(self):
        raise NotImplementedError
