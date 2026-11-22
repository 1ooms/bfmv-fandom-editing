import re

import requests
from bs4 import BeautifulSoup


def _find_value(list_items, label, song_id):
    """Return the value <span> of the labeled list item whose label matches `label`."""
    for item in list_items:
        spans = item.find_all("span", recursive=False)
        if len(spans) >= 2 and spans[0].get_text(strip=True) == label:
            return spans[1]
    raise ValueError(f"Could not find '{label}' on setlist.fm for song id {song_id}")


def _parse_performance(value, label, song_id):
    """Split a '<date> at <venue>' value into (date, venue)."""
    date_span = value.find("span")
    venue_link = value.find("a")
    if date_span is None or venue_link is None:
        raise ValueError(f"Unexpected '{label}' format on setlist.fm for song id {song_id}")
    return date_span.get_text(strip=True), venue_link.get_text(strip=True)


def scraper_main(song_id):
    url = "https://www.setlist.fm/stats/songs/bullet-for-my-valentine-1bd6d1ac.html?songid="
    full_url = url + song_id
    response = requests.get(full_url)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")

    main_container = soup.find("div", "artistSongStatistics beforeMainAd")
    if main_container is None:
        raise ValueError(f"No song statistics found on setlist.fm for song id {song_id}")
    list_items = main_container.find("ul", "list-unstyled").find_all("li")

    plays_text = _find_value(list_items, "Total Plays", song_id).get_text(strip=True)
    amount_match = re.match(r"\d+", plays_text.replace(",", ""))
    if amount_match is None:
        raise ValueError(f"Could not parse play count '{plays_text}' for song id {song_id}")
    amount = amount_match.group()

    first_played_date, first_played_location = _parse_performance(
        _find_value(list_items, "First Played in Concert", song_id), "First Played in Concert", song_id
    )
    last_played_date, last_played_location = _parse_performance(
        _find_value(list_items, "Most Recently Played", song_id), "Most Recently Played", song_id
    )

    return amount, first_played_date, first_played_location, last_played_date, last_played_location
