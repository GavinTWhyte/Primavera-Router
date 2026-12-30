# Primavera Sound Router

An unofficial map of the Primavera Sound Barcelona 2027 lineup. Pick the genres you like, add artists if you want to, and all 150 acts re-rank around them.

Live: https://gavintwhyte.github.io/Primavera-Router/

- **The week**: a waveform of the five days, one bar per act. Taller is closer to your taste.
- **Plan**: your schedule by day, a few acts to hear each week until June, songs to learn by hiding the words bit by bit, and a comparison with whoever you are going with.
- **Trails**: sixteen genres, each a walk from the easy act to the strange one. Play one, follow it so the ranking leans that way, or add it to your schedule.
- **Genres** (under Map): every act graded from 0 to 3 in sixteen genres, so you can find who sits in several at once.
- **Map**: who leads to whom, with a reason on every line, and routes between any two acts.
- **Poster**: the same bill, resized to your taste.
- **Sets**: full shows, sessions and albums.
- **Taste**: rate acts, then copy a link that carries your picks.

It opens blank, on genres rather than names. Picks, ratings and pasted words are saved in your browser only.

## How it ranks

Each act has six sound scores (loud, driving, dark, warm, voice-led, hazy) and a family. An act rises when it sits near artists you love or shares a link with them, and falls when it sits near acts you skip. Genres add up: an act that is part post-punk, part indie and part shoegaze gains from each one you like. The scores are opinion. Acts that could not be placed have no score.

Links are checked facts (against Spotify credits, Wikipedia or press), facts from memory marked "not checked yet", or opinion marked "by ear". Wrong one? Please open an issue.

## Changing the data

Edit `src/acts.json`, `src/favourites.json`, `src/links.json`, `src/songs.json`, `src/trails.json` or `src/genres.json`, then run `python3 src/build_data.py`. It stops if anything is malformed. Add new acts, favourites and trails at the end, because shared links depend on the order.

No audio, lyrics, artwork or photos are hosted here. Words you paste to practise stay in your browser. The site works offline after one visit. Not connected to Primavera Sound. Fonts: Anybody and Familjen Grotesk, SIL Open Font License.
