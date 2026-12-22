"""120 BPM track for the RAFIQ setup reel. Beat = 0.5 s. Writes /tmp/vid/music.wav."""
import sys, json
import numpy as np
import wave

SR = 44100
BPM = 120
B = 60 / BPM
T = float(sys.argv[1]) if len(sys.argv) > 1 else 33.0
DROP = 2.0          # beat starts here
END = T - 4.0       # end card: big hit, then outro
taps = json.load(open('/tmp/vid/taps.json')) if len(sys.argv) > 2 else []
cuts = json.load(open('/tmp/vid/cuts.json')) if len(sys.argv) > 2 else []
N = int(SR * (T + 1.0))
mix = np.zeros(N)
side = np.ones(N)
rng = np.random.default_rng(7)


def add(sig, t, g=1.0):
    i = int(t * SR)
    if i >= N:
        return
    j = min(N, i + len(sig))
    mix[i:j] += sig[:j - i] * g


def env(n, a=0.002, d=0.2):
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    ai = int(a * SR)
    if ai:
        e[:ai] *= np.linspace(0, 1, ai)
    return e


def kick():
    n = int(.42 * SR)
    t = np.arange(n) / SR
    f = 45 + 95 * np.exp(-t / .035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t / .16) * 1.0 + np.sin(ph * 2) * np.exp(-t / .02) * .15


def hp(x, k=1):
    for _ in range(k):
        x = np.diff(x, prepend=0)
    return x


def snare():
    n = int(.28 * SR)
    t = np.arange(n) / SR
    nz = hp(rng.standard_normal(n), 1)
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t / .05)
    return (nz * np.exp(-t / .07) * .35 + body * .35)


def clap():
    n = int(.25 * SR)
    t = np.arange(n) / SR
    nz = hp(rng.standard_normal(n), 2) * .25
    e = np.zeros(n)
    for o in (0, .01, .02):
        e += np.where(t >= o, np.exp(-(t - o) / .012), 0)
    e += np.exp(-t / .08) * .5
    return nz * e


def hat(open_=False):
    n = int((.18 if open_ else .05) * SR)
    t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 3) * np.exp(-t / (.06 if open_ else .012)) * .09


def tone(freq, dur, kind='saw', d=0.3, a=0.004, det=0.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for dd in ([0] if not det else [-det, det]):
        f = freq * (1 + dd)
        if kind == 'saw':
            for h in range(1, 9):
                out += np.sin(2 * np.pi * f * h * t) / h * (0.85 ** h)
        elif kind == 'sq':
            for h in range(1, 9, 2):
                out += np.sin(2 * np.pi * f * h * t) / h
        else:
            out += np.sin(2 * np.pi * f * t)
    return out * env(n, a, d)


def note(n):
    return 440 * 2 ** ((n - 69) / 12)


# Am - F - C - G  (one chord per bar = 2 s)
CH = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
BASS = [45, 41, 48, 43]

bars = int(T / (4 * B)) + 1
for bar in range(bars):
    t0 = bar * 4 * B
    ci = bar % 4
    full = DROP <= t0 < END
    intro = t0 < DROP
    # pad
    for nn in CH[ci]:
        add(tone(note(nn), 4 * B + .3, 'saw', d=3.0, a=.25, det=.004), t0, .028 if full else .05)
    if intro:
        # soft arp while the hook is on screen
        for k in range(8):
            nn = CH[ci][k % 3] + 12 * (1 + (k // 3) % 2)
            add(tone(note(nn), .45, 'sin', d=.18), t0 + k * B / 2, .16)
        continue
    if t0 >= END:
        continue
    for b in range(4):
        tb = t0 + b * B
        add(kick(), tb, .95)
        i = int(tb * SR)
        dk = 1 - .65 * np.exp(-np.arange(int(.3 * SR)) / SR / .09)
        j = min(N, i + len(dk))
        side[i:j] = np.minimum(side[i:j], dk[:j - i])
        if b in (1, 3):
            add(clap(), tb, .9)
            add(snare(), tb, .5)
        add(hat(), tb + B / 2, 1.0)
        add(hat(), tb + B / 4, .45)
        add(hat(), tb + 3 * B / 4, .45)
    # bass, 8ths
    for k in range(8):
        nn = BASS[ci] + (12 if k in (3, 6) else 0)
        add(tone(note(nn), B / 2 * .9, 'sq', d=.12, a=.003), t0 + k * B / 2, .16)
    # pluck arp, 16ths on the 2nd half of each bar for movement
    pat = [0, 1, 2, 1, 0, 2, 1, 2]
    for k in range(8):
        nn = CH[ci][pat[k]] + 12
        add(tone(note(nn), .3, 'saw', d=.09), t0 + 2 * B + k * B / 4, .05)

# sidechain the whole bed under the kick
mix *= side

# risers before section changes and the end hit
def riser(t_end, dur=1.0, g=.18):
    n = int(dur * SR)
    t = np.arange(n) / SR
    nz = hp(rng.standard_normal(n), 2)
    add(nz * (t / dur) ** 2 * .5, t_end - dur, g)

riser(DROP, 1.6, .22)
for c in cuts:
    if c.get('big'):
        riser(c['t'], .9, .14)
riser(END, 1.2, .2)

# end hit + outro chord
add(kick(), END, 1.1)
add(clap(), END, .6)
for nn in (45, 57, 60, 64, 69):
    add(tone(note(nn), 3.5, 'saw', d=1.4, a=.01, det=.004), END, .06)
add(hat(True), END, 1.2)

# whooshes on screen changes, ticks on taps
def whoosh(t, dur=.28):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    nz = hp(rng.standard_normal(n), 1)
    e = np.sin(np.pi * tt / dur) ** 2
    add(nz * e * .5, t - dur * .6, .10)

def tick(t):
    n = int(.06 * SR)
    tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * 1700 * tt) * np.exp(-tt / .012) + np.sin(2 * np.pi * 900 * tt) * np.exp(-tt / .02) * .5
    add(s, t, .22)

for c in cuts:
    if c['t'] > .1:
        whoosh(c['t'])
for t in taps:
    tick(t)

# fade out
fo = int(1.2 * SR)
mix[-fo:] *= np.linspace(1, 0, fo)
mix = np.tanh(mix * 1.3)
mix /= np.max(np.abs(mix)) + 1e-9
mix *= .89
st = np.stack([mix, np.roll(mix, 9)], 1)
pcm = (st * 32767).astype('<i2')
with wave.open('/tmp/vid/music.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('music', T)
