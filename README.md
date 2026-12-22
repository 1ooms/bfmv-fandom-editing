# BFMV Fandom Editing

A bot that keeps the **Live** section of every song page on the [Bullet For My Valentine Fandom wiki](https://bfmv.fandom.com) up to date with concert statistics from [setlist.fm](https://www.setlist.fm).

## What it does

For each song, the bot writes a `{{Live}}` template with:

- how many times the song has been played live
- the date and venue of its first performance
- the date and venue of its most recent performance

Songs that have never been played live get a short "never played live" note instead.

## How it works

1. **Song list:** [data/page_names.json](data/page_names.json) maps each wiki page name to its setlist.fm song ID. An empty ID means the song has never been played live.
2. **Scraping:** [src/scraper.py](src/scraper.py) fetches the song's setlist.fm statistics page and reads the play count and the first and last performances.
3. **Templating:** [src/main.py](src/main.py) fills those values into [models/live_section_base.txt](models/live_section_base.txt), or uses [models/never_played_live.txt](models/never_played_live.txt) when there is no ID.
4. **Editing:** [src/page_editor.py](src/page_editor.py) finds the page's `== Live ==` section and replaces the old `{{Live}}` template with the new one. It keeps any other text in that section, plus category lines if Live is the last section. If the wiki rate-limits the bot, it waits 60 seconds and tries again. Pages without a Live section are skipped.

The bot logs in to Fandom with [mwcleric](https://pypi.org/project/mwcleric/) and reads pages with [mwclient](https://pypi.org/project/mwclient/).

## Running it

You need Python 3.10+ and a Fandom account (a bot account is recommended).

```powershell
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
WIKI_USERNAME=your_username
WIKI_PASSWORD=your_password
```

Then run the bot from the project root:

```powershell
python src/main.py
```

### Automated runs

[.github/workflows/run_daily.yml](.github/workflows/run_daily.yml) runs the bot every day at 00:00 UTC on GitHub Actions. You can also start it manually from the Actions tab.

## Maintaining the song list

`src/main.py` has two helper functions that the main run doesn't call:

- `save_song_names(site)` adds any new pages from the wiki's *Songs by Bullet For My Valentine* category to `page_names.json`.
- `save_song_ids()` prompts you for the setlist.fm ID of each song.

You can find a song's setlist.fm ID in the `songid=` part of its statistics page URL.
