# Gud apps site: agent instructions

The public website for the owner's seven iPhone apps (Talkgud (was Vocable), Lovegud (was CycleSync),
Rungud, Minglegud (was Met), Gymgud, Bolgud, Eatgud), served by GitHub Pages from this repo's `main` branch at
`https://angadb.github.io/vocable-site/`. Read `~/design-guide/AGENTS.md`
first for the brand and how the owner works.

## How it is built

- `build.py` writes every page. App names, copy, status and contact
  addresses are the `APPS` table at its top. Run `python3 build.py` and
  commit the generated HTML with it. No dependencies.
- `content/` holds the hand-written legal and support text as HTML
  fragments: `<app>-privacy.html`, `<app>-support.html`,
  `vocable-terms.html`. The first line is a comment that becomes the date
  line. `{{EMAIL}}` is replaced with the app's contact address.
- `assets/site.css` is the one stylesheet. No web fonts, no scripts, no
  analytics: the site keeps the promise the apps make.
- `assets/icons/` are the brand icons, drawn by
  `swift ~/design-guide/scripts/make-icons.swift <app> <dir>` and scaled
  to 360 px with `sips`.
- All links are relative, so the site works under any base path. Only
  the social-sharing tags use the absolute `BASE` in `build.py`.

## Rules

- Pushing to `main` publishes. Ask the owner before pushing.
- Talkgud, Lovegud and Rungud are in the App Store. Talkgud's listing links to `privacy.html` and
  `terms.html` at the site root. Those two addresses must keep working;
  they redirect to `vocable/`.
- Talkgud's legal text describes the shipped app. Do not change what it
  says without the owner. The policies of
  unreleased apps must be checked against each app before its release.
- A policy may only claim what the app's code does. Check before
  writing "no network requests" or similar.
- No em dashes. No emoji. Dry, kind voice; plain in policies.
- Lovegud: nothing here says "period".
- Names: Lovegud is the visible name, but the `APPS` key, folder `cyclesync/`, fragments
  `content/cyclesync-*` and `assets/icons/cyclesync.png` keep the old name so every address works
  (same for `vocable` and `met`).
- A page's date (the first-line comment of its fragment) changes only when that page's text changes.

## State (2026-12-31)

Seven apps, three pages each (landing, privacy, support; Talkgud also terms), all built by
`build.py`. Talkgud, Lovegud and Rungud are live and link to their App Store listings
(`store_id` in `APPS`); the other four say "Coming soon". Lovegud and Rungud pages no longer
say "has not been released yet".

Policies were checked by reading each app's code on 2026-10-25, not by running it. Seen in a
browser on 2026-12-31: home, Lovegud and Rungud landing pages, light mode, one width. Not
looked at: dark mode, the support pages.

Lovegud's privacy page was checked again against the 1.1.0 code on 2026-12-31. It says the
app's "What Lovegud keeps" page does not yet list how long each logged one lasted or a next
date the user set. When a Lovegud update shows them there, remove that sentence.

Open decisions for the owner:
- Contact address: all seven apps still use `GudApps@icloud.com`.
- Lovegud's site colour is still cobalt
  while the app now uses ink chrome.
- Where the site lives (custom domain or the `vocable-site` address).
- Talkgud icon (see earlier note: site shows the new book icon).
- App issues found while reading code, not fixed here: Lovegud setup and Calendar say
  "period" in app text; Minglegud's counts screen and "Include my numbers" switch are
  DEBUG only while the feedback email includes the counts by default; Gymgud has no in-app
  erase and leaves its iCloud copy after delete; Bolgud content is unreviewed and no audio
  ships; Eatgud "Erase everything" keeps settings.
