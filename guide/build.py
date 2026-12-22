"""Builds the RAFIQ guide: one landing page, guide/index.html (EN) and guide/ar.html (AR).
The copy, layout and links live in home.py. Looks: home.css. Motion: home.js.
Run:  python3 guide/build.py"""
import home

if __name__ == '__main__':
    home.build()
