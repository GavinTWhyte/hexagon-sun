# Hexagon Sun

An unofficial Boards of Canada listening companion. Tell it what you already love and it suggests what to hear next: albums, private tapes, rarities and long mixes.

**Open it:** https://gavintwhyte.github.io/hexagon-sun/

- Every visitor starts fresh. Your ranking stays in your own browser and nobody else can see it.
- It hosts no audio. Music plays in the page through YouTube's and SoundCloud's own players.
- Many tapes and rarities are fan uploads, so some links may disappear. A few collections include unproven or fake tracks, and the page says which.
- Listening notes were written by Claude and are opinions.
- Four tabs: Listen for the timeline and suggestions, Artists, Playlists, and Explore for search, records and rare finds.

One HTML page, built from `src/`.

## Credits

The music is by Boards of Canada and the other artists named on the page. Please buy it: https://boardsofcanada.bandcamp.com/. Most of the tape tracks play from LostArchive's YouTube channel. Every uploader, playlist maker and source is named at https://gavintwhyte.github.io/hexagon-sun/#credits.

If something here is yours and you want it credited differently or removed, open an issue.

## Adding artists

Each artist beyond Boards of Canada is one text file in `src/packs/`. The format and the steps are in [src/packs/README.md](src/packs/README.md). Run `src/build.sh` to rebuild the page.

The opening screen is a timeline of every record, tape and set (`src/timeline.js`). It builds itself from the artist and set files, so new entries appear on it without extra work. Music plays in the page by default; the YouTube Music app is optional because it needs an account.
