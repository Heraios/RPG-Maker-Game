# The new battle style (pilot): dread and a driving pattern, after Strange Journey. Not a big tune over an orchestra:
# a short, relentless figure in the low strings and bass that never lets up, tight military drums, cold sustained
# voices, and the area's leitmotifs used as fragments of menace rather than played whole. Fewer parts at once, so each
# is heard. Still 16-bit, still grown out of the area (same key, double its pulse).
#
# Lava tube country (Lava_Tube_Country is D minor at 72; this is at 144):
#   the pattern: D hammered in 3+3+2 eighths, the last group pressing E flat on it (the caves' wrong note), in the bass
#       and low strings, moving under a few dark roots (D, E flat, B flat, G, A)
#   Yoon's call: the first four notes of Yoon's theme, D F A and the "wrong" G sharp, left hanging, on cold brass
#   the cave's tremble: high strings shaking between A and B flat (the Children of the Caves' melody's first notes)
#   Sib's clock: Sib's three counting notes on a bell, ticking
#   jingle: a low hit with D and E flat together, the pattern starting alone, Yoon's call, a snare roll
#   1-8 the pattern and the drums, Yoon's call on brass   9-16 the strings tremble, a high choir sings Yoon's call slowly
#   17-24 the drums drop away: the pattern alone, Sib's clock ticking, the snare building back   25-32 everything; the
#   cave melody rises on low brass and men's voices, then high on strings with Yoon's call cutting across it
# Usage: python3 battle_dread16.py country   (writes Pilot_Lava_Tube_Country16.ogg; not installed until approved)
import sys; sys.path.insert(0, '.')
import numpy as np
from synth16 import *
R = None

RIFF = (0, 0, 12, 0, 0, 12, 1, 0)                                   # D D D' | D D D' | Eb D  (in eighths)
ACC = (1, 0, 0, 1, 0, 0, 1, 0)                                      # 3 + 3 + 2
FAE = [(81, 1.5), (82, .5), (78, 1), (75, 1), (74, 4), (74, 1), (75, 1), (78, 1), (79, 1), (81, 2), (78, 2)]
YCALL = [(62, .5), (65, .5), (69, .5), (68, 2.5)]                   # D F A G#: Yoon's opening, left on the wrong note

def finish(S, name, t0, end, drive=3.0, gain=1.0):
    L, Rr = snes_master(S.L, S.R, echo=0.18, fb=0.22, reverb=0.2)
    L, Rr, loop = finish_loop(L, Rr, t0, end)
    save_stereo(L, Rr, name + '16.ogg', loop=loop, preview=name + '16_preview.ogg', drive=drive, gain=gain)
    print(name + '16 intro %.1fs loop %.1fs' % (loop[0] / SR, loop[1] / SR))

def pattern(S, t, b, roots, vol=1.0, strings_too=True, octave=0):
    """The driving figure: a bar of eighths per root, in the bass and low strings, accented 3+3+2."""
    e = b / 2
    for k, r in enumerate(roots):
        for i, iv in enumerate(RIFF):
            at = t + (k * 8 + i) * e; a = 1.0 if ACC[i] else 0.62
            S.add(at, pluckbass(r + iv - 12 + octave, e * 0.8, vol=0.1 * vol * a))
            if strings_too: S.add(at, stab(r + iv + 12 + octave, e * 0.7, vol=0.11 * vol * a), pan=(-0.3, 0.3)[i % 2])

def drums(S, t, b, bars, vol=1.0, full=True, build=False):
    """Tight and military: the kick on the pattern's accents, a dry snare on two and four, the shaker ticking in 16ths."""
    e = b / 2
    for k in range(bars):
        at = t + k * 8 * e
        for i in range(8):
            if ACC[i]: S.add(at + i * e, drum('kick', 0.22 * vol))
        if full:
            for i in (2, 6): S.add(at + i * e, drum('snare', 0.34 * vol), pan=0.12)
            S.add(at + 7.5 * e, drum('snare', 0.1 * vol), pan=0.12)
        for j in range(16): S.add(at + j * e / 2, drum('shaker', (0.1 if j % 2 else 0.05) * vol), pan=0.35)
        if full and k % 4 == 0: S.add(at, drum('taiko', 0.16 * vol), pan=-0.15)
        if build:                                                    # the snare creeping back in, 16ths swelling
            for j in range(16): S.add(at + j * e / 2, drum('snare', (0.02 + 0.16 * (k * 16 + j) / (bars * 16)) * vol), pan=0.12)

def voices(S, t, bar, roots, vol=1.0):
    """Cold sustained voices: the men's choir on root and fifth only (no third, nothing warm)."""
    for k, r in enumerate(roots):
        for m in (r + 12, r + 19): S.add(t + k * bar, menchoir(m, bar * 0.99, vol=0.06 * vol), pan=0.1)

def call(S, t, b, vol=1.0, octave=0):                                 # Yoon's call, on cold brass, left hanging
    seq(S, YCALL, b, t, lambda m, d: brass(m + octave, d * 0.92, vol=0.24 * vol), pan=-0.2)
    seq(S, YCALL, b, t, lambda m, d: horn(m - 12 + octave, d * 0.92, vol=0.14 * vol), pan=0.25)

def tremble(S, t, b, bars, vol=1.0):                                  # high strings shaking between A and B flat
    for j in range(bars * 16): S.add(t + j * b / 4, stab((81, 82)[j % 2], b / 4 * 0.9, vol=0.028 * vol), pan=(-0.4, 0.4)[j % 2])

def clock(S, t, b, bars, vol=1.0):                                    # Sib's three counting notes, ticking on a bell
    for k in range(0, bars, 2):
        for i in range(3): S.add(t + k * 4 * b + i * b / 2, bell(86, 0.5, vol=0.07 * vol), pan=0.45)

def country():
    np.random.seed(2501)
    b = 60 / 144; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    # the jingle (two bars): a low hit, D and E flat together; the pattern starting alone; Yoon's call; a snare roll
    S.add(0, drum('taiko', 0.6)); S.add(0, timpani(38, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
    for m in (38, 39, 50): S.add(0, brass(m, 1.6, vol=0.13), pan=-0.1)
    for m in (50, 51): S.add(0, menchoir(m, 2.0, vol=0.07))
    pattern(S, 2 * b, b, [50], 0.9, strings_too=False)
    pattern(S, bar, b, [50], 1.0)
    call(S, bar, b, 0.9)
    for j in range(16): S.add(bar + 2 * b + j * b / 8, drum('snare', 0.04 + 0.3 * (j / 15) ** 1.5), pan=0.12)
    # 1-8: the pattern and the drums; Yoon's call twice
    A = [50, 50, 50, 50, 50, 50, 51, 51]
    pattern(S, B(1), b, A); drums(S, B(1), b, 8); voices(S, B(1), bar, A)
    call(S, B(4) + 2 * b, b); call(S, B(8) + 2 * b, b, 1.1)
    # 9-16: darker roots; the strings tremble; a high choir sings Yoon's call slowly
    Bq = [50, 50, 46, 46, 43, 43, 45, 45]
    pattern(S, B(9), b, Bq); drums(S, B(9), b, 8); voices(S, B(9), bar, Bq, 1.1)
    tremble(S, B(9), b, 8)
    for k in (9, 13):
        seq(S, [(m, d * 2) for m, d in YCALL], b, B(k), lambda m, d: choir(m + 12, d * 0.98, vol=0.07), pan=0.0)
    S.add(B(15), cymbal(0.07, 2), pan=-0.3)
    # 17-24: the drums drop away: the pattern alone, Sib's clock ticking, E flat leaning on D; the snare builds back
    Cq = [50] * 8
    pattern(S, B(17), b, Cq[:4], 0.85); pattern(S, B(21), b, Cq[4:], 0.95)
    drums(S, B(17), b, 4, 0.7, full=False); drums(S, B(21), b, 4, 0.8, full=False, build=True)
    clock(S, B(17), b, 8)
    for k in (17, 19, 21, 23):
        S.add(B(k), strings(62, 2 * bar * 0.98, vol=0.03), pan=-0.3); S.add(B(k), strings(63, 2 * bar * 0.98, vol=0.022), pan=0.3)
    call(S, B(20) + 2 * b, b, 0.7, 12)
    # 25-32: everything: the cave melody rises on low brass and men's voices, then high on strings, Yoon's call across it
    Dq = [50, 50, 51, 50, 50, 50, 51, 45]
    pattern(S, B(25), b, Dq, 1.1); drums(S, B(25), b, 8, 1.1); voices(S, B(25), bar, Dq, 1.2)
    seq(S, FAE, b, B(25), lambda m, d: brass(m - 12, d * 0.95, vol=0.22), pan=-0.15)
    seq(S, FAE, b, B(25), lambda m, d: menchoir(m - 24, d * 0.98, vol=0.14), pan=0.15)
    seq(S, FAE, b, B(29), lambda m, d: strings(m, d * 0.95, vol=0.09), pan=0.2)
    tremble(S, B(29), b, 4, 0.8)
    call(S, B(30) + 2 * b, b, 1.1); call(S, B(32), b, 1.2)
    finish(S, 'Pilot_Lava_Tube_Country', t0, END, drive=4.6)

ALL = dict(country=country)
if __name__ == '__main__':
    for name in (sys.argv[1:] or ALL): ALL[name]()
