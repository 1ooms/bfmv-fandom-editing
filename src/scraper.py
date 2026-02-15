import requests
from bs4 import BeautifulSoup


def scraper_main(song_id):
    url = "https://www.setlist.fm/stats/songs/bullet-for-my-valentine-1bd6d1ac.html?songid="
    full_url = url + song_id
    response = requests.get(full_url)
    soup = BeautifulSoup(response.content, "html.parser")

    main_container = soup.find("div", "artistSongStatistics beforeMainAd")
    list_container = main_container.find("ul", "list-unstyled")
    list_items = list_container.find_all("li")

    list_item_plays = list_items[1]
    amount = str(list_item_plays).strip(
        "<li class=\"labeledList\">\n"
        "<span>Total Plays</span>\n"
        "<span><span>\n"
    ).strip(
        "times by Bullet for My V"
    )

    list_item_first_played = list_items[3]
    span1 = list_item_first_played.find_next("span")
    span2 = span1.find_next("span")
    span3 = span2.find("span")
    span4 = span3.find_next("span")
    span5 = span4.find("span")
    first_played_date = span3.text
    first_played_location = span5.text

    list_item_last_played = list_items[4]
    span1 = list_item_last_played.find_next("span")
    span2 = span1.find_next("span")
    span3 = span2.find("span")
    span4 = span3.find_next("span")
    span5 = span4.find("span")
    last_played_date = span3.text
    last_played_location = span5.text

    return amount, first_played_date, first_played_location, last_played_date, last_played_location
