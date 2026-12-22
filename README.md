# RAFIQ by OOS

A personal money coach that lives on your iPhone. It tells you how much you can safely spend today so your salary lasts until payday.

- **App:** https://oshakkman.github.io/Rafiq-by-OOS/ (opens `/next/`)
- **Guide (EN):** https://oshakkman.github.io/Rafiq-by-OOS/guide/
- **Guide (AR):** https://oshakkman.github.io/Rafiq-by-OOS/guide/ar.html
- **Privacy:** https://oshakkman.github.io/Rafiq-by-OOS/privacy/

## What is in this folder

| Path | What it is |
|---|---|
| `index.html` | Front door. Sends visitors to the app in `/next/`. |
| `next/index.html` | The whole app in one file: screens, maths, fonts, logo. |
| `next/ar.js`, `next/fonts/` | The Arabic text (one line per English sentence) and Arabic fonts. When you change a sentence in `index.html`, change it here too. |
| `next/sw.js` | Lets the app work offline. Bump `CACHE` on every release. |
| `next/manifest.webmanifest`, `next/icon-*.png` | Name and icons for "Add to Home Screen". |
| `tests/daily-number.js` | Checks the daily number, backups, app lock and hidden amounts with made-up figures. Run `node tests/daily-number.js` before every release. |
| `tests/arabic.js` | Opens every screen in Arabic and lists any English left. Run `node tests/arabic.js` before every release. |
| `guide/` | The guide: one landing page (`index.html`, `ar.html`), made by `home.py` (copy and layout; run `python3 guide/build.py`), looks in `home.css`, motion in `home.js`. Header: English, العربية, Privacy policy, Open RAFIQ, nothing else. Three sections: what it is (white), what you get (blue: a 3D phone you tap, swipe or tilt, the real app with sample numbers, and a small calculator, each playing once by itself the first time it is seen), how to start (yellow: three steps and a QR code). No footer links. Screens live in `img/`. `overview.html` and `full.html` (and their `-ar` pages) only forward old links to the guide. The page remembers the chosen language, and the privacy page follows it. |

## Where the data lives

Only on the phone, inside Safari's storage for this site (`localStorage`, keys `rafiq.v7` and `rafiq.meta7`, plus small settings for look, language, lock and hidden amounts).
Nothing goes to GitHub or any server. A Content-Security-Policy lock in `next/index.html` blocks the page from contacting any other server; keep it when you edit the app. GitHub only stores the app's code, the same for everyone.
If someone deletes the app or clears Safari data, their numbers go too, so the weekly backup file matters.

## Releasing a change

1. Edit `next/index.html` and update `VERSION`.
2. In `next/sw.js`, bump `CACHE` (for example `rafiq-next-v4`).
3. Push to `main`. GitHub Pages updates in about a minute. Phones pick it up the next time the app is opened online.

## Licence

No licence file yet, so all rights are reserved by the owner. Fonts: Unbounded, Readex Pro and Alexandria are under the SIL Open Font License (free to use commercially).
