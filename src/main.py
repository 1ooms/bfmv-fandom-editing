import os
import sys
from json import load, dump
from os import system

from dotenv import load_dotenv
from mwcleric.fandom_client import FandomClient
from mwcleric.auth_credentials import AuthCredentials
from mwclient import Site

from page_editor import page_editor_main
from scraper import scraper_main


def get_songs():
    with open("./data/page_names.json") as f:
        songs = load(f)
    return songs


def save_songs(new_songs):
    with open("./data/page_names.json", "w") as f:
        dump(new_songs, f, indent=4)


def save_song_names(site):
    category = site.categories["Songs by Bullet For My Valentine"]
    songs = get_songs()
    new_songs = {}
    number_of_new_songs = 0
    for song in category:
        if song.name not in songs.keys():
            new_songs[song.name] = ""
            number_of_new_songs += 1
        elif song.name in songs.keys():
            new_songs[song.name] = songs.get(song.name)
    save_songs(new_songs)
    print(f"Added {number_of_new_songs} song names to the list.")
    print(f"There are now {len(new_songs)} song names in the list.")
    return new_songs


def save_song_ids():
    songs = get_songs()
    for song in songs:
        song_id = input(
            f"Edit song id for: {songs}\n"
            f"The current id is: {songs[song]}\n"
            f"Enter new id or press enter to skip: ")
        if song_id == "":
            pass
        else:
            songs[song] = song_id
    save_songs(songs)
    return songs


def main():
    load_dotenv()

    username = os.getenv("WIKI_USERNAME")
    password = os.getenv("WIKI_PASSWORD")

    credentials = AuthCredentials(username=username, password=password)
    url = "bfmv.fandom.com/"
    site = Site(host=url, path="")
    fandom_client = FandomClient(wiki="bfmv", credentials=credentials)

    songs = get_songs()
    for song in songs:
        if sys.stdout.isatty():
            system("cls" if os.name == "nt" else "clear")

        if songs[song] != "":
            (amount,
             first_played_date,
             first_played_location,
             last_played_date,
             last_played_location
             ) = scraper_main(song_id=songs[song])

            with open("./models/live_section_base.txt", "r") as f:
                new_section = f.read()

            new_section = new_section.replace("{amount}", amount)
            new_section = new_section.replace("{first_played_date}", first_played_date)
            new_section = new_section.replace("{first_played_location}", first_played_location)
            new_section = new_section.replace("{last_played_date}", last_played_date)
            new_section = new_section.replace("{last_played_location}", last_played_location)

            page_editor_main(
                fandom_client=fandom_client,
                site=site,
                page_name=song,
                new_section=new_section
            )
        else:
            with open("./models/never_played_live.txt", "r") as f:
                new_section = f.read()
            page_editor_main(
                fandom_client=fandom_client,
                site=site,
                page_name=song,
                new_section=new_section
            )
            print("Song has never been played live.")


if __name__ == '__main__':
    main()
