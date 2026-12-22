# Setup video sources
mock.py draws the iPhone screens, music.py makes the 120 BPM track, video.py renders setup-en.mp4 / setup-ar.mp4.
They expect the app screenshots (738x1565 PNG) in /tmp/vid/cap and write to /tmp/vid. Run: python3 video.py en, then python3 video.py ar.
