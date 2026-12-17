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
#
# The lava tubes (Lava_Tubes is D at 60; this is at 120, heavier and slower than the country above): Battle_Lava_Tubes
#   the pattern: the cave's heartbeat, lub-dub on the first two eighths, then the octave and E flat pressing down onto D
#       and sliding under it to C sharp (D double harmonic: beautiful and wrong); the heartbeat on taiko under it all
#   the cave call: the Children of the Caves' melody's first bar (A B flat F sharp E flat D) on cold brass
#   jingle: the heart beating alone, faster, with D and E flat on the men's choir; then the pattern, the cave call
#   1-8 the pattern, the heart and the drums, the cave call   9-16 darker roots (B flat, C sharp); high strings shaking
#   between E flat and D; the choir sings the melody's second bar slowly   17-24 the drums drop away: the heart and
#   the pattern alone, water dripping in the dark, the snare building back   25-32 everything: the whole cave melody on
#   low brass and men's voices, then high strings, Yoon's four notes (D F A G sharp: the ghost woke here) stabbed
#   between its phrases
#   The talk: Yoon asks up through the cave's scale; the cave answers low, on A and B flat, E flat and C sharp.
#
# The salt marsh (Salt_Marsh is E minor at 70; this is at 140): Battle_Salt_Marsh
#   the pattern: in seven (2+2+3 eighths), limping like something wading: E, E, then B flat dragging on it (the
#       Marsh tune's unease, a tritone away), the low strings and bass
#   the marsh call: the Marsh tune's first steps, E G A, onto the B flat, on cold brass
#   jingle: a hit with E and B flat on the men's choir; the pattern alone; the call
#   1-8 the pattern and the drums, the call   9-16 darker roots (C, D, B flat), high strings shaking between B and B
#   flat; the choir sings the tune's second phrase slowly   17-24 the drums drop away: the pattern alone in the reeds,
#   the Hags' lullaby (the tune in three) high on flute and bell above it, watching; the snare building back
#   25-32 everything: the Marsh tune on low brass and men's voices, then its B flat phrase high on strings, the call
#   The talk: Yoon asks up the tune; the marsh answers low, sinking onto B flat and E.
#
# The grasslands (Grasslands is G at 80; this is at 160): Battle_Grasslands
#   the pattern: a gallop in the island's 3-3-2: G, its fifth and octave climbing, then F (the island's flat seventh)
#       and D; under it dark roots (G, F, E flat, D) where the tune has none
#   the herders' call: the Island tune's first notes, G A B D, climbing on to F and left hanging, on cold brass
#   jingle: a hit, G and F together; the pattern alone; the call
#   1-8 the pattern and the drums, the call   9-16 call and answer across the valley: the Island tune's calls on brass
#   from one side, its answers on strings from the other (both cold, over the dark roots)   17-24 the drums drop away:
#   the pattern and the island's log drums in 3-3-2, a herder's horn calling from far off; the snare building back
#   25-32 everything: the tune's call on low brass and men's voices, then its answer high on strings, the call across it
#   The talk: Yoon asks with the Island tune's own phrases; whatever it is answers low, leaning on F.
# Usage: python3 battle_dread16.py country tubes marsh grass   (TALK=1 and/or FIERCE=1 for the other versions)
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

# ------------------------------------------------------------------ the lava tubes
TRIFF = (0, 0, None, 12, 1, 12, 0, -1)                              # D D - D' Eb D' D C#  (lub-dub, then pressing)
TACC = (1, 1, 0, 0, 1, 0, 0, 0)
CAVE = [(81, 1.5), (82, .5), (78, 1), (75, 1), (74, 4)]             # A Bb F# Eb D: the Children of the Caves' first bar
CAVE2 = [(74, 1), (75, 1), (78, 1), (79, 1), (81, 2), (78, 2)]
TUBES_TALK = [
    ([(74, 1), (75, 1), (78, 1), (81, 5)], [(45, 2), (46, 1), (45, 1), (50, 4)]),                # D Eb F# A?   A Bb A D
    ([(81, 1), (82, 1), (81, 1), (78, 1), (75, 4)], [(51, 1), (50, 1), (51, 2), (49, 4)]),       # A Bb A F# Eb  Eb D Eb C#
    ([(78, 1), (81, 1), (86, 1), (85, 5)], [(50, 2), (51, 2), (50, 4)]),                         # F# A D C#?   D Eb D
    ([(86, 1), (85, 1), (82, 1), (81, 1), (78, 4)], [(45, 1), (46, 1), (49, 2), (50, 4)]),       # D C# Bb A F#  A Bb C# D
]

def tubes():
    np.random.seed(2502)
    b = 60 / 120; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0, **kw: pattern(S, t, b, roots, TRIFF, TACC, vol, **kw)
    drm = lambda t, bars, vol=1.0, **kw: drums(S, t, b, bars, TACC, vol, **kw)
    def heart(t, bars, vol=1.0):                                    # the cave's heart: lub-dub every bar (softer while talking)
        v = vol * (0.55 if TALK else 1)
        for k in range(bars):
            S.add(t + k * bar, drum('taiko', 0.26 * v), pan=-0.1); S.add(t + k * bar + 0.5 * b, drum('taiko', 0.16 * v), pan=-0.1)
            S.add(t + k * bar, timpani(38, 0.12 * v))
    # the jingle (two bars): the heart alone and quickening, D and E flat on the choir; then the pattern and the cave call
    if fight():
        S.add(0, drum('taiko', 0.6)); S.add(0, timpani(38, 0.4)); S.add(0, cymbal(0.07, 2.5), pan=0.2)
        for m in (50, 51): S.add(0, menchoir(m, 3.0, vol=0.08))
        for i in range(4): S.add(i * b * 0.75 + 0.5 * b, drum('taiko', 0.2 + 0.05 * i), pan=-0.1)
        for j in range(8): S.add(bar + 3 * b + j * b / 8, drum('snare', 0.05 + 0.3 * (j / 7) ** 1.5), pan=0.12)
    heart(bar, 1); pat(bar, [50], 0.9)
    call(S, bar, b, [(81, .5), (82, .5), (78, .5), (75, .5), (74, 2)], 0.9)
    # 1-8: the pattern, the heart, the drums; the cave call twice
    A = [50, 50, 50, 50, 51, 51, 50, 50]
    pat(B(1), A); drm(B(1), 8); heart(B(1), 8); voices(S, B(1), bar, A)
    call(S, B(3), b, CAVE); call(S, B(7), b, CAVE, 1.1)
    # 9-16: darker roots; high strings shaking between E flat and D; the choir sings the second bar slowly
    Bq = [50, 50, 46, 46, 49, 49, 51, 51]
    pat(B(9), Bq); drm(B(9), 8); heart(B(9), 8, 0.9); voices(S, B(9), bar, Bq, 1.1)
    tremble(S, B(9), b, 8, notes=(87, 86))
    for k in (9, 13): line(S, B(k), b, [(m, d * 2) for m, d in CAVE2], [(choir, 0, 0.07, 0.0)], talk_vol=0)
    call(S, B(16), b, CAVE[:2] + [(78, 2)], 0.8)
    if fight(): S.add(B(15), cymbal(0.07, 2), pan=-0.3)
    # 17-24: the drums drop away: the heart and the pattern alone, water dripping, the snare building back
    pat(B(17), [50] * 4, 0.85); pat(B(21), [50] * 4, 0.95)
    heart(B(17), 8, 1.1)
    drm(B(17), 4, 0.6, full=False); drm(B(21), 4, 0.8, full=False, build=True)
    for i in range(14):                                               # drips: high, irregular, echoing
        at = B(17) + np.random.uniform(0, 8 * bar); m = int(np.random.choice([86, 89, 93, 94, 98]))
        S.add(at, kalimba(m, 0.6, vol=0.05), pan=float(np.random.uniform(-0.6, 0.6)))
    for k in (17, 21):
        S.add(B(k), strings(62, 4 * bar * 0.98, vol=0.03), pan=-0.3); S.add(B(k), strings(63, 4 * bar * 0.98, vol=0.022), pan=0.3)
    call(S, B(20), b, CAVE, 0.7, 12); call(S, B(24), b, CAVE, 0.85)
    # 25-32: everything: the whole cave melody low, then high; Yoon's four notes stabbed between its phrases
    Dq = [50, 51, 50, 49, 50, 51, 46, 49]
    pat(B(25), Dq, 1.1); drm(B(25), 8, 1.1); heart(B(25), 8, 1.1); voices(S, B(25), bar, Dq, 1.2)
    line(S, B(25), b, CAVE + CAVE2, [(brass, -12, 0.22, -0.15), (menchoir, -24, 0.14, 0.15)])
    line(S, B(29), b, CAVE + CAVE2, [(strings, 0, 0.09, 0.2)])
    tremble(S, B(29), b, 4, notes=(87, 86), vol=0.8)
    call(S, B(28) + 2 * b, b, YCALL, 1.0); call(S, B(32) + 2 * b, b, YCALL, 1.2)
    talk(S, B(1), b, TUBES_TALK + TUBES_TALK)
    finish(S, 'Battle_Lava_Tubes', t0, END, drive=4.6, gain=0.87, talk_gain=0.7)

# ------------------------------------------------------------------ the salt marsh
MRIFF = (0, 0, 6, 0, 0, 7, 6)                                       # E E Bb | E E B Bb   (in seven: 2 + 2 + 3)
MACC = (1, 0, 1, 0, 1, 0, 0)
MCALL = [(64, .5), (67, .5), (69, .5), (70, 2)]                     # E G A Bb: the Marsh tune's first steps, onto the B flat
M1 = [(64, 1.5), (67, .5), (69, 2), (71, 1), (69, .5), (67, .5), (64, 2)]
M2 = [(67, 1.5), (69, .5), (70, 2), (69, 1), (67, .5), (64, .5), (64, 2)]
LULL = [(64, 2), (67, 1), (69, 3), (71, 2), (69, 1), (64, 3), (67, 2), (69, 1), (70, 3), (69, 2), (67, 1), (64, 3)]
MARSH_TALK = [
    ([(76, 1), (79, 1), (81, 1), (82, 5)], [(58, 2), (57, 1), (55, 1), (52, 4)]),                # E G A Bb?   Bb A G E
    ([(83, 1), (81, 1), (79, 1), (76, 1), (74, 4)], [(52, 1), (58, 1), (57, 2), (58, 4)]),       # B A G E D   E Bb A Bb
    ([(79, 1), (81, 1), (83, 1), (86, 1), (82, 4)], [(52, 2), (58, 2), (52, 4)]),                # G A B D Bb  E Bb E
    ([(76, 1), (74, 1), (71, 1), (74, 1), (76, 4)], [(58, 1), (57, 1), (55, 2), (52, 4)]),       # E D B D E   Bb A G E
]

def marsh():
    np.random.seed(2503)
    b = 60 / 140; bar = 3.5 * b; INTRO = 2; BARS = 32               # bars of seven eighths
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0, **kw: pattern(S, t, b, roots, MRIFF, MACC, vol, **kw)
    drm = lambda t, bars, vol=1.0, **kw: drums(S, t, b, bars, MACC, vol, **kw)
    # the jingle (two bars of seven): a hit, E and B flat on the choir; the pattern alone; the call
    if fight():
        S.add(0, drum('taiko', 0.6)); S.add(0, timpani(40, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        for m in (40, 46): S.add(0, brass(m, 1.4, vol=0.12), pan=-0.1)
        for m in (52, 58): S.add(0, menchoir(m, 2.0, vol=0.07))
        for j in range(12): S.add(bar + 2 * b + j * b / 8, drum('snare', 0.04 + 0.3 * (j / 11) ** 1.5), pan=0.12)
    pat(2 * b, [52], 0.9, strings_too=False); pat(bar, [52], 1.0)
    call(S, bar, b, MCALL, 0.9)
    # 1-8: the pattern and the drums; the call twice
    A = [52, 52, 52, 52, 52, 52, 58, 58]
    pat(B(1), A); drm(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A])
    call(S, B(3) + b, b, MCALL); call(S, B(7), b, MCALL, 1.1)
    # 9-16: darker roots; high strings shaking between B and B flat; the choir sings the B flat phrase slowly
    Bq = [52, 52, 48, 48, 50, 50, 46, 46]
    pat(B(9), Bq); drm(B(9), 8); voices(S, B(9), bar, [r - 12 for r in Bq], 1.1)
    tremble(S, B(9), b, 7, notes=(83, 82))
    line(S, B(9), b, [(m, d * 1.75) for m, d in M2], [(choir, 12, 0.07, 0.0)], talk_vol=0)
    if fight(): S.add(B(15), cymbal(0.07, 2), pan=-0.3)
    # 17-24: the drums drop away: the pattern alone in the reeds; the Hags' lullaby high above, watching
    pat(B(17), [52] * 4, 0.85); pat(B(21), [52] * 4, 0.95)
    drm(B(17), 4, 0.6, full=False); drm(B(21), 4, 0.8, full=False, build=True)
    seq(S, LULL, b * 0.75, B(17), lambda m, d: flute(m + 24, d * 0.9, vol=0.07 * (0.7 if TALK else 1)), pan=0.5)
    seq(S, LULL, b * 0.75, B(17), lambda m, d: bell(m + 24, max(d * 0.4, 0.4), vol=0.03), pan=0.6)
    for k in (17, 21):
        S.add(B(k), strings(64, 4 * bar * 0.98, vol=0.03), pan=-0.3); S.add(B(k), strings(70, 4 * bar * 0.98, vol=0.02), pan=0.3)
    call(S, B(24), b, MCALL, 0.85)
    # 25-32: everything: the Marsh tune low, then its B flat phrase high on strings; the call
    Dq = [52, 52, 48, 52, 52, 50, 58, 52]
    pat(B(25), Dq, 1.1); drm(B(25), 8, 1.1); voices(S, B(25), bar, [r - 12 for r in Dq], 1.2)
    line(S, B(25), b, M1 + M2, [(brass, -12, 0.22, -0.15), (menchoir, -24, 0.14, 0.15)])
    line(S, B(25) + 16 * b, b, M2, [(strings, 12, 0.09, 0.2)])
    tremble(S, B(29), b, 3, notes=(83, 82), vol=0.8)
    call(S, B(25) + 24 * b, b, MCALL, 1.2)
    T = MARSH_TALK
    talk(S, B(1), b, T + [T[0], T[2], T[3]])                          # seven exchanges: 112 beats, the whole loop
    finish(S, 'Battle_Salt_Marsh', t0, END, drive=4.6, gain=0.84, talk_gain=0.6, fierce_gain=1.12)

# ------------------------------------------------------------------ the grasslands
GRIFF = (0, 7, 12, 0, 7, 12, 10, 7)                                 # G D G' | G D G' | F' D   (the island's 3-3-2, galloping)
GACC = (1, 0, 0, 1, 0, 0, 1, 0)
GCALL = [(67, .5), (69, .5), (71, .5), (74, .5), (77, 2)]           # G A B D ... F: the Island tune's call, onto the flat seventh
CALL1 = [(67, 1), (69, .5), (71, .5), (74, 1), (74, 1), (76, 1), (74, 1), (74, 2)]
ANS1 = [(71, 1), (69, 1), (67, 1), (69, 1), (71, 1.5), (69, .5), (67, 2)]
CALL2 = [(74, 1), (76, 1), (79, 1), (76, 1), (74, 1), (71, 1), (69, 2)]
ANS2 = [(67, 1), (65, 1), (62, 1), (65, 1), (67, 1.5), (69, .5), (67, 2)]
GRASS_TALK = [
    ([(67, 1), (69, 1), (71, 1), (74, 5)], [(53, 2), (55, 1), (53, 1), (50, 4)]),                # G A B D?   F G F D
    ([(74, 1), (76, 1), (79, 1), (76, 1), (74, 4)], [(55, 1), (53, 1), (55, 2), (51, 4)]),       # D E G E D   G F G Eb
    ([(71, 1), (69, 1), (67, 1), (69, 1), (71, 4)], [(53, 2), (53, 1), (55, 1), (53, 4)]),       # B A G A B   F F G F
    ([(67, 1), (65, 1), (62, 1), (65, 1), (67, 4)], [(50, 2), (53, 2), (55, 4)]),                # G F D F G   D F G
]

def grass():
    np.random.seed(2504)
    b = 60 / 160; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0, **kw: pattern(S, t, b, roots, GRIFF, GACC, vol, **kw)
    drm = lambda t, bars, vol=1.0, **kw: drums(S, t, b, bars, GACC, vol, **kw)
    def logs(t, bars, vol=1.0):                                     # the island's own drums, 3-3-2
        for k in range(bars):
            for j, kind in ((0, 'tom'), (1.5, 'log'), (3, 'tomhi')): S.add(t + k * bar + j * b, drum(kind, 0.2 * vol * (0.6 if TALK else 1)), pan=0.35)
    # the jingle (two bars): a hit, G and F together; the pattern alone; the call
    if fight():
        S.add(0, drum('taiko', 0.6)); S.add(0, timpani(43, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        for m in (43, 41, 55): S.add(0, brass(m, 1.4, vol=0.12), pan=-0.1)
        for m in (55, 53): S.add(0, menchoir(m, 2.0, vol=0.07))
        for j in range(16): S.add(bar + 2 * b + j * b / 8, drum('snare', 0.04 + 0.3 * (j / 15) ** 1.5), pan=0.12)
    pat(2 * b, [43], 0.9, strings_too=False); pat(bar, [43], 1.0)
    call(S, bar, b, GCALL, 0.9)
    # 1-8: the pattern and the drums; the call twice
    A = [43, 43, 43, 43, 41, 41, 43, 43]
    pat(B(1), A); drm(B(1), 8); voices(S, B(1), bar, A)
    call(S, B(4) + b, b, GCALL); call(S, B(8) + b, b, GCALL, 1.1)
    # 9-16: call and answer across the valley, cold, over dark roots
    Bq = [43, 43, 39, 39, 41, 41, 38, 38]
    pat(B(9), Bq); drm(B(9), 8); voices(S, B(9), bar, Bq, 1.1)
    for k, (ph, side) in enumerate(((CALL1, -1), (ANS1, 1), (CALL2, -1), (ANS2, 1))):
        if side < 0: line(S, B(9 + 2 * k), b, ph, [(brass, 0, 0.16, -0.45), (horn, -12, 0.1, -0.3)], talk_vol=0)
        else: line(S, B(9 + 2 * k), b, ph, [(strings, 12, 0.1, 0.45), (choir, 0, 0.05, 0.3)], talk_vol=0.03)
    tremble(S, B(13), b, 4, notes=(86, 87), vol=0.8)
    if fight(): S.add(B(15), cymbal(0.07, 2), pan=-0.3)
    # 17-24: the drums drop away: the pattern and the log drums; a herder's horn far off; the snare builds back
    pat(B(17), [43] * 4, 0.85); pat(B(21), [43] * 4, 0.95)
    logs(B(17), 8); drm(B(17), 4, 0.5, full=False); drm(B(21), 4, 0.8, full=False, build=True)
    for k in (18, 22): seq(S, CALL1[:5], b, B(k), lambda m, d: lowpass(horn(m, d * 0.9, vol=0.08), 1400) if isinstance(horn(m, 0.01), np.ndarray) else horn(m, d, vol=0.08), pan=-0.6)
    for k in (17, 21):
        S.add(B(k), strings(67, 4 * bar * 0.98, vol=0.028), pan=-0.3); S.add(B(k), strings(65, 4 * bar * 0.98, vol=0.022), pan=0.3)
    call(S, B(24) + b, b, GCALL, 0.85)
    # 25-32: everything: the call low on brass and men's voices, the answer high on strings; the call across it
    Dq = [43, 41, 43, 39, 43, 41, 38, 43]
    pat(B(25), Dq, 1.1); drm(B(25), 8, 1.1); logs(B(25), 8, 0.7); voices(S, B(25), bar, Dq, 1.2)
    line(S, B(25), b, CALL1 + ANS2, [(brass, -12, 0.22, -0.15), (menchoir, -24, 0.14, 0.15)])
    line(S, B(29), b, CALL2 + ANS2, [(strings, 12, 0.09, 0.2)])
    call(S, B(28) + b, b, GCALL, 1.0); call(S, B(32) + b, b, GCALL, 1.2)
    talk(S, B(1), b, GRASS_TALK + GRASS_TALK)
    finish(S, 'Battle_Grasslands', t0, END, drive=4.6, gain=0.9, talk_gain=0.72)

ALL = dict(country=country, tubes=tubes, marsh=marsh, grass=grass)
if __name__ == '__main__':
    for name in (sys.argv[1:] or ALL): ALL[name]()
