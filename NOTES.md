# Website project notes

## Goal
A personal website, one place for research (HAL), writing (Medium), sport
(Strava) and about. Built in Emacs with Org-mode and published with
org-publish. Design: one centred column, light and dark themes, minimal,
inspired by pavpanchekha.com. Stays on GitHub Pages for now; a domain can be
bought later.

## Accounts and tools
- GitHub: existing professional account. Website repo kept separate.
- Editor: Emacs on macOS. Git through Magit.
- Claude: free plan. Use one Claude Project for planning, short chats per task.
- Strava API, HAL and Medium: not yet connected.

## Repository
Name: yourusername.github.io (public, GitHub Pages)
Cloned with M-x magit-clone using an SSH key (ed25519).

Layout:
- publish.el            build configuration
- content/              index, about, research, writing, sport (.org)
- assets/css/style.css  stylesheet
- docs/                 generated HTML, served by GitHub Pages
- .gitignore, README.md

## Build workflow
1. Open publish.el, M-x eval-buffer.
2. M-x org-publish RET website RET (C-u for a full rebuild).
3. Check docs/index.html in the browser (hard refresh with Cmd+Shift+R).
4. Magit: S to stage, c c to commit, P p to push.

GitHub Pages setting: Settings > Pages > Deploy from a branch > main > /docs.
An empty docs/.nojekyll file is recommended. Not yet confirmed as created.

## Design decisions
- Single centred column for nav, content and footer (max width 40rem).
- Body font: Iowan Old Style / Palatino / Georgia (serif), system UI sans for nav.
- Light and dark colours via CSS variables and prefers-color-scheme.
- Subtle entrance animation, disabled when prefers-reduced-motion is set.
- Org default styles turned off (:html-head-include-default-style nil).

## Known issue and fix applied
Text looked too small. Fix: fixed body font size of 20px, html at 100%,
headings and nav sized in rem. To tune, change the body size in style.css
and rebuild. Not yet confirmed as resolved.

## Pending
- Confirm the font size on screen; adjust if needed (21px or 22px).
- Confirm docs/.nojekyll exists and the Pages site is live.
- Fill in content: about, research, writing, sport.
- Research page: connect HAL (author ID or ORCID, build-time fetch).
- Writing page: link to Medium profile, or use its RSS feed.
- Sport page: Strava stats (API authorisation, token kept out of git).
- Later: decide on a domain and point it at GitHub Pages.
- Later: optional nightly rebuild with GitHub Actions.

## Next session
Start a new chat. Paste this file and any relevant source file (publish.el or
style.css). Keep one task per chat.
