# Newgrounds for Flare

A [Flare](https://github.com/flaresocialapp/Flare) plugin for browsing [Newgrounds](https://www.newgrounds.com).

## Features

| Feature | Notes |
| --- | --- |
| Tabs | Featured Movies, My Feed, Feed: Movies, Feed: Art (grid), Feed: Games, Feed: Blogs, Feed: Audio, Latest Movies, Featured Games, Featured Art (grid), Featured Audio |
| My Feed | Everything from people you follow (movies, games, art, audio and blog posts), with exact dates (needs "Sign in on Newgrounds"). Adult art you haven't age-verified for shows as blocked, like on the website. |
| Feed: Movies / Art / Games / Blogs / Audio | The same feed split by type, using Newgrounds' own filtered feeds. Blog posts show their text and images; open one to read it and its comments in your browser. |
| Movies | Open a movie to play it in Flare (up to 720p, with a 1080p download where available) |
| Audio | Open a track to play it in Flare |
| Art | Open a piece to see the full-size images |
| Games | Open in your browser (they can't run inside Flare) |
| Search | Movies and people |
| Profiles | Name, avatar, level and aura |
| Favourites | Favourite and unfavourite movies, games, art and audio from your feeds, the browse tabs or a post's page (needs "Sign in on Newgrounds"). In lists the button starts unpressed, since Newgrounds lists don't say what you've already favourited. |
| Profiles: posts | Every profile has Art, Movies, Audio and Games tabs with that creator's submissions (through www's search, filtered by creator) |
| Your favourites | Add the account with your profile address (`you.newgrounds.com`) as the server and your profile gets a Faves tab. Newgrounds only lists favourites there, and Flare only lets a plugin reach the account's own address plus www.newgrounds.com. Accounts added as www.newgrounds.com still work, just without Faves. |
| Reviews | A post's page lists its newest reviews (up to 30) with star scores and the author's replies |
| Ratings | A submission's score shows as a ⭐ chip (e.g. ⭐ 4.30), with the vote count on its page. It isn't tappable: voting means picking a score. |

## Limits

- Following, voting and commenting aren't supported yet.
- Favourites need the account added with your profile address: they're only listed on
  `<you>.newgrounds.com`, and Flare lets a plugin reach just the account's own address
  plus www.newgrounds.com.
- Dates in lists come from each thumbnail's upload time; opening a post shows the exact date.
- Newgrounds has no official API for this, so the plugin reads the same pages the website
  does and may need updates if Newgrounds changes its layout.

## Add the account

1. In Flare, add an account and type the full address **`www.newgrounds.com`**, or your
   profile address (**`you.newgrounds.com`**) to also get a Faves tab on your profile.
   Newgrounds won't appear in the suggested server boxes, and partial text won't find it.
2. Choose **Sign in on Newgrounds** and log in on Newgrounds' own sign-in page, with
   **Remember Me** ticked. Flare keeps the session (not your password) and the plugin
   confirms who you are with Newgrounds. Remember Me adds Newgrounds' long-lived login
   cookie, which Flare also saves, so you stay signed in after the short session ends.
   If you signed in without it and keep getting asked to sign in again, remove the
   account and add it again with Remember Me ticked.
   (Newgrounds' cookies are `newgrounds_session` and `ng_remember`; versions before 0.4.12
   didn't ask Flare for them, so sign in again after updating.)
   Favouriting also needs the session from when you signed in: Flare doesn't let plugins
   keep the replacement session Newgrounds hands out, so if Newgrounds drops it after a
   long break, favouriting asks you to sign in again while reading keeps working.

   Or choose **Browse without signing in** and just enter your username (not needed when
   you used your profile address): read-only, no favouriting.

New accounts start with Featured Movies and My Feed. Add the Feed: Movies, Art, Games, Blogs and Audio tabs (and the
other portal tabs) from Flare's tab settings. Accounts added before v0.3.0 need My Feed added there too.

## Install

In Flare, open **Settings → Plugins → Add → Install from GitHub**, enter
`https://github.com/Blazeape595692/flare-plugin-newgrounds`, review the permissions and
confirm. Flare checks this repository for new tagged versions.
