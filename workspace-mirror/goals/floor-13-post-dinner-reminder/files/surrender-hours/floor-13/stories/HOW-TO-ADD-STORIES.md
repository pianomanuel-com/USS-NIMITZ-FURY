# How to Add Stories to Floor 13

Stories live in the `stories/` folder, right next to this file. The Floor 13
page lists whatever is in there automatically — you just add the file and
rebuild the page.

## The two steps

1. **Drop your file into the `stories/` folder.**
   - A written story: a `.txt` file.
   - A recorded story: a `.mp3` (audio) or `.mp4` (video) file.
   - Name it starting with a number so stories stay in order, like this:
     - `01-the-first-night.txt`
     - `02-the-second-night.mp3`
     - `03-morning-after.mp4`
   - Use lowercase letters, numbers, and dashes in the name. No spaces.

2. **Rebuild the page.** Open a terminal in the `floor-13` folder and run:
   ```
   python3 build_index.py
   ```
   That's it. Open `index.html` again and your story is there — text stories
   get a link, audio and video stories get a player, all labeled **[NSFW]**.

## Want a story turned into audio?

If you write a story as text and want Eve to read it aloud for you, just say
so (for example: "turn stories/01-the-first-night.txt into audio"). The new
MP3 goes into `stories/` with the same number, then rebuild the page.

## Removing a story

Delete the file from `stories/` and run `python3 build_index.py` again.

## Notes

- Everything in `stories/` is private, same as the rest of Floor 13:
  for Robert only, never published or shared.
- The rebuild script also checks that every link on the page still works and
  tells you if anything is broken.
