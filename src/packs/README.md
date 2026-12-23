# Adding an artist

One text file here is one artist. Drop in `artist-name.txt`, run `src/build.sh`, push. The menu, landing page, moods, records, unreleased shelf, search, ranking and "Everything" pick it up with no code changes.

## The file

```
name: Plaid
line: Ed Handley and Andy Turner, London
label: Unreleased            (the word used for the obscure shelf and mood)
intro: ID ID ID ...          (12 YouTube ids, all listed below)
feature: ID | title | small line | one or two sentences
## Record | year | playlist id without the OLAK5uy_ prefix | as Alias (optional)
Track|m:ss|YouTube id|1234567
!! rare
Track|m:ss|YouTube id|plays in thousands|where it comes from|uploader|1234567 (optional)
!! long
Title|h:mm:ss|YouTube id|what it is|uploader
```

- The seven digits are 0 to 9 for tune, drums, dread, warmth, voices, haze, familiarity. They are a judgement, not a measurement. Leave them empty if you do not know the track: it will still appear, but only in the obscure mood and as a detour.
- Two tracks in one video: `ID@0-341` and `ID@341-653`, in seconds.
- Every rare or long item names its uploader. The build refuses one that does not.

## Finding the material

1. Records: open music.youtube.com signed in, paste `src/harvest.js` in the console, then `artist()`, `records()`, `find()`, `dump()`. Do it from the country you listen in, because availability differs.
2. Obscure: search YouTube for the aliases, unreleased albums, radio sessions, bootlegs and SoundCloud uploads. Prefer the most played upload. Check a claim about where a track comes from before writing it down.
3. Sets live in `sets.txt`. Keep it to IDM and to sets somebody credible stands behind: a named critic, or a label, station or series that commissioned it. One header line, then the track list:

```
=== title | who | artist slugs, or blank | when | length in seconds | yt:VIDEOID or sc:user/track | uploader | who stands behind it | https link to that | one line on it
26:15 Aphex Twin - Schottkey 7th Path
- Autechre - Lowride
```

   Times are m:ss (minutes can pass 60) and must run in order. Use `-` when the time is unknown. The site matches these to the archive by artist and title, so spell both as released. The build stops on a bad line.

No audio is hosted here. Everything is a link.
