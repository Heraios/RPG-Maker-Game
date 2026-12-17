# Area battle themes in the new style (dread and a driving pattern, after Strange Journey; see dread_kit.py), each grown
# out of its area's music (same key, double its pulse), each in four versions: the fight, the Talk version (TALK=1),
# the miniboss (FIERCE=1) and the miniboss's Talk version (TALK=1 FIERCE=1).
#
# Lava tube country (Lava_Tube_Country is D minor at 72; this is at 144): Battle_Lava_Tube_Country
#   the pattern: D hammered in 3+3+2 eighths, the last group pressing E flat on it (the caves' wrong note), in the bass
#       and low strings, moving under a few dark roots (D, E flat, B flat, G, A)
#   Yoon's call: the first four notes of Yoon's theme, D F A and the "wrong" G sharp, left hanging, on cold brass
#   the cave's tremble: high strings shaking between A and B flat (the Children of the Caves' melody's first notes)
#   Sib's clock: Sib's three counting notes on a bell, ticking
#   jingle: a low hit with D and E flat together, the pattern starting alone, Yoon's call, a snare roll
#   1-8 the pattern and the drums, Yoon's call on brass   9-16 the strings tremble, a high choir sings Yoon's call slowly
#   17-24 the drums drop away: the pattern alone, Sib's clock ticking, the snare building back   25-32 everything; the
#   cave melody rises on low brass and men's voices, then high on strings with Yoon's call cutting across it
#   The talk: Yoon asks with their own call, ending on the wrong note like a question; the enemy answers low, leaning
#   on E flat. Four exchanges, then again.
# Usage: python3 battle_dread16.py country   (TALK=1 and/or FIERCE=1 for the other versions)
import sys; sys.path.insert(0, '.')
import numpy as np
from synth16 import *
from dread_kit import *

# ------------------------------------------------------------------ lava tube country
RIFF = (0, 0, 12, 0, 0, 12, 1, 0)                                   # D D D' | D D D' | Eb D  (in eighths)
ACC = (1, 0, 0, 1, 0, 0, 1, 0)                                      # 3 + 3 + 2
FAE = [(81, 1.5), (82, .5), (78, 1), (75, 1), (74, 4), (74, 1), (75, 1), (78, 1), (79, 1), (81, 2), (78, 2)]
YCALL = [(62, .5), (65, .5), (69, .5), (68, 2.5)]                   # D F A G#: Yoon's opening, left on the wrong note
COUNTRY_TALK = [
    ([(74, 1), (77, 1), (81, 1), (80, 5)], [(51, 1.5), (50, .5), (48, 2), (50, 4)]),            # D F A G#?   Eb D C D
    ([(81, 1), (80, 1), (77, 1), (76, 1), (74, 4)], [(50, 1), (51, 1), (50, 2), (45, 4)]),       # A G# F E D   D Eb D A
    ([(81, 1), (84, 1), (81, 1), (80, 5)], [(51, 2), (51, 1), (50, 1), (51, 4)]),                # A C A G#?   Eb Eb D Eb
    ([(74, 1), (77, 1), (81, 1), (86, 1), (85, 4)], [(50, 2), (49, 2), (50, 4)]),                # D F A D C#  D C# D
]

def country():
    np.random.seed(2501)
    b = 60 / 144; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0, **kw: pattern(S, t, b, roots, RIFF, ACC, vol, **kw)
    drm = lambda t, bars, vol=1.0, **kw: drums(S, t, b, bars, ACC, vol, **kw)
    # the jingle (two bars): a low hit, D and E flat together; the pattern starting alone; Yoon's call; a snare roll
    if fight():
        S.add(0, drum('taiko', 0.6)); S.add(0, timpani(38, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        for m in (38, 39, 50): S.add(0, brass(m, 1.6, vol=0.13), pan=-0.1)
        for m in (50, 51): S.add(0, menchoir(m, 2.0, vol=0.07))
        for j in range(16): S.add(bar + 2 * b + j * b / 8, drum('snare', 0.04 + 0.3 * (j / 15) ** 1.5), pan=0.12)
    pat(2 * b, [50], 0.9, strings_too=False); pat(bar, [50], 1.0)
    call(S, bar, b, YCALL, 0.9)
    # 1-8: the pattern and the drums; Yoon's call twice
    A = [50, 50, 50, 50, 50, 50, 51, 51]
    pat(B(1), A); drm(B(1), 8); voices(S, B(1), bar, A)
    call(S, B(4) + 2 * b, b, YCALL); call(S, B(8) + 2 * b, b, YCALL, 1.1)
    # 9-16: darker roots; the strings tremble; a high choir sings Yoon's call slowly
    Bq = [50, 50, 46, 46, 43, 43, 45, 45]
    pat(B(9), Bq); drm(B(9), 8); voices(S, B(9), bar, Bq, 1.1)
    tremble(S, B(9), b, 8)
    for k in (9, 13): line(S, B(k), b, [(m, d * 2) for m, d in YCALL], [(choir, 12, 0.07, 0.0)], talk_vol=0)
    if fight(): S.add(B(15), cymbal(0.07, 2), pan=-0.3)
    # 17-24: the drums drop away: the pattern alone, Sib's clock ticking, E flat leaning on D; the snare builds back
    pat(B(17), [50] * 4, 0.85); pat(B(21), [50] * 4, 0.95)
    drm(B(17), 4, 0.7, full=False); drm(B(21), 4, 0.8, full=False, build=True)
    for k in range(0, 8, 2):                                          # Sib's clock: three counting notes on a bell
        for i in range(3): S.add(B(17 + k) + i * b / 2, bell(86, 0.5, vol=0.07), pan=0.45)
    for k in (17, 19, 21, 23):
        S.add(B(k), strings(62, 2 * bar * 0.98, vol=0.03), pan=-0.3); S.add(B(k), strings(63, 2 * bar * 0.98, vol=0.022), pan=0.3)
    call(S, B(20) + 2 * b, b, YCALL, 0.7, 12)
    # 25-32: everything: the cave melody rises on low brass and men's voices, then high on strings, Yoon's call across it
    Dq = [50, 50, 51, 50, 50, 50, 51, 45]
    pat(B(25), Dq, 1.1); drm(B(25), 8, 1.1); voices(S, B(25), bar, Dq, 1.2)
    line(S, B(25), b, FAE, [(brass, -12, 0.22, -0.15), (menchoir, -24, 0.14, 0.15)])
    line(S, B(29), b, FAE, [(strings, 0, 0.09, 0.2)])
    tremble(S, B(29), b, 4, vol=0.8)
    call(S, B(30) + 2 * b, b, YCALL, 1.1); call(S, B(32), b, YCALL, 1.2)
    # the talk: four exchanges, twice round
    talk(S, B(1), b, COUNTRY_TALK + COUNTRY_TALK)
    finish(S, 'Battle_Lava_Tube_Country', t0, END, drive=4.6)

ALL = dict(country=country)
if __name__ == '__main__':
    for name in (sys.argv[1:] or ALL): ALL[name]()
