# RAFIQ by OOS

A personal money coach that lives on your phone. It tells you how much you can safely spend today so your salary lasts until payday. English and Arabic, free, no sign-up.

- **App:** https://oshakkman.github.io/rafiq/next/ (https://oshakkman.github.io/rafiq/ opens it too)
- **Guide in English:** https://oshakkman.github.io/rafiq/guide/index.html
- **Guide in Arabic:** https://oshakkman.github.io/rafiq/guide/ar.html
- **Privacy policy:** https://oshakkman.github.io/rafiq/privacy/index.html (Arabic: https://oshakkman.github.io/rafiq/privacy/ar.html)

The address is case-sensitive: `rafiq` must be in small letters.

## What is in this repository

| Path | What it is |
|---|---|
| `index.html` | Front door. Sends visitors to the app in `next/`. |
| `next/index.html` | The whole app in one file: screens, maths, English fonts, logo. |
| `next/ar.js`, `next/fonts/` | The Arabic text (one entry per English sentence) and Arabic fonts. |
| `next/sw.js` | Lets the app open offline. |
| `next/manifest.webmanifest`, `next/icon-*.png` | Name and icons for the Home Screen. |
| `guide/index.html`, `guide/ar.html` | The guide. Made by `guide/home.py`; do not edit these two by hand. |
| `guide/home.py`, `home.css`, `home.js` | The guide's words and layout, looks, and motion. Rebuild with `python3 guide/build.py`. |
| `guide/img/`, `guide/pdf/`, `guide/video/` | The guide's pictures, tour PDFs and setup videos. |
| `guide/tourpdf.py`, `guide/video/make/` | The scripts that make the tour PDFs and setup videos. |
| `privacy/` | The privacy policy in both languages. Made by `privacy/build.py`. |
| `tests/` | Automatic checks with made-up figures. |
| `.nojekyll` | Tells GitHub Pages to publish the files as they are. |

## Where the numbers live

Only on the person's phone, in the browser's storage for this site (`localStorage`). Nothing they enter goes to GitHub or any other server. A Content-Security-Policy in `next/index.html` blocks the app from contacting other servers; keep it when you edit the app.

A RAFIQ icon on an iPhone Home Screen keeps its own copy, separate from Safari. Removing the icon, or clearing Safari's data, deletes the numbers stored there, so save a backup first.

## Releasing a change

1. Edit the app. If an English sentence changes, change it in `next/ar.js` too.
2. Update `VERSION` in `next/index.html` and `CACHE` in `next/sw.js`.
3. Run `node tests/daily-number.js` and `node tests/arabic.js`. They need Node.js and Playwright.
4. Push to `main`. GitHub Pages publishes it in a minute or two, and phones pick it up the next time the app opens online.

## Licence

All rights reserved. The fonts (Unbounded, Readex Pro and Alexandria) are under the SIL Open Font License.
