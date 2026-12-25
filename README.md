# Personal website

One place for who I am, what I research, what I write, and how I move.

## Sections

- **Research**: publications, pulled from HAL
- **Writing**: essays and philosophy, linked to Medium
- **Sport**: training summaries, from Strava
- **About**: who I am

## Structure

- `content/` Org-mode source files for each page
- `assets/css/` stylesheets (theme and layout)
- `assets/js/` small scripts (animations, dark mode)
- `scripts/` build helpers that fetch HAL, Strava and Medium data
- `publish.el` Org publishing configuration
- `docs/` generated HTML, served by GitHub Pages (do not edit by hand)
- `NOTES.md` decisions and progress log

## Building

From Emacs, with this repository open:

    M-x org-publish-project RET website RET

Then review the result in the `docs/` folder, commit, and push.

## Publishing

GitHub Pages serves the `docs/` folder on the `main` branch. Every push updates the live site.

## Secrets

API tokens (Strava, and anything else) are never committed. They are read from `~/.authinfo.gpg` or environment variables.

## Licence

Text: all rights reserved. Code: MIT (to decide).
