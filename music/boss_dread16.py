# Boss themes (and the Seafarers' battle theme) in the dread style, to match the area battle themes in
# battle_dread16.py: a relentless pattern in the bass and stabs, cold voices, tight drums. Bosses are bigger: the
# drums on every beat, no quiet stretch, the boss's own melody in front (melody first, as before), and a lift into a
# higher key near the end of the loop. Each comes in two versions on one timeline: the fight, and its Talk version
# (TALK=1: the band holding its breath, a conversation over it; see dread_kit.py). No miniboss versions.
#
# Boss_Great_Boar (D minor at 176): the boar's stomp as the pattern (D D F D E-flat D F E-flat, hammered); Pada's tune
#   in D minor (as in Hunt) on horns and brass; the boar's own motif low on brass and men's voices with roars; Pada's
#   tune high on strings with his horn call answering; Pada rising, his tune in D major at full tilt; the boar against
#   the horn call a step up, in E minor. Jingle: the roar, and Pada's horn call blown in full.
# Boss_Parl (A minor, 12/8 at a dotted quarter = 112, the Chase's key and speed, so the Chase runs straight in): the
#   pattern galloping in 12/8 (A A E, A A C, A A D-sharp: the jig's cheeky D sharp, A E G); his jig on horns and
#   strings; the Seafarer riff from his old drill on low brass and men's voices, his whistle darting above; his
#   homesick fanfare broad, the second time a step up in B minor; the jig against the riff.
# Boss_Daughter_Wells (E minor, 3/4 at 176): a relentless dark waltz (E, B, E, and F, her mother's key, pressing on it);
#   her lament (Falmi's theme bent into E minor and 3/4) broad on strings and horns; Tou's minuet (the First Sailors
#   built the well) on low brass and men's voices, bells chiming it; her lament a semitone up in F minor, pulling
#   against the well; E against F hammered.
# Boss_Lady_Woods (F minor at 168): her stomp (F F F' F F G-flat' F' C) under everything, organ and choir; Falmi's theme
#   in her temper (the minor) broad on horns, low brass and men's voices; her ancient self, the theme in F major on
#   full choir, organ and brass; the temper again with the second half against it; a step up into G minor, the sprout
#   climbing. Jingle: a huge snort and her chord.
# Battle_Seafarers (C phrygian at 156; any fight with Seafarers): the drill: the pattern hammering C with Thenmy's dark
#   D flat; the snare drilled in sixteenths, the kick marching; the Seafarer fanfare as cold brass calls, then in full
#   on low brass and men's voices; the drill alone with the fanfare's runs on a piccolo; everything, a fourth up.
# Boss_Meneswa (C minor at 172; the Princess, Act 5): her own theme (Thenmy's noble fifth twisted into a tritone, C up
#   to G flat, falling through his dark D flat) taken out of its slow waltz and made brutal. The pattern: C hammered
#   with the tritone leaping out of it (C C G-flat C C D-flat C G-flat); the kick in double sixteenths, the snare and
#   organ chords cracking on two and four, a war drum on every beat, bells tolling on the tritones. Her theme on organ
#   and low brass; her army's drill, the Seafarer fanfare, on low brass and men's voices over the drilled snare; her
#   theme high on the choir with strings shivering and the bells; then unmasked (her mother's blood): Thenmy's fifth
#   called and answered by her tritone, fire roaring, and her theme a step up in C-sharp minor; the tritone hammered.
#   Jingle: the bell tolling twice over an organ drone, and the tritone slashed on the brass.
# Usage: python3 boss_dread16.py boar parl daughter lady seafarers meneswa   (TALK=1 for the Talk versions)
import sys; sys.path.insert(0, '.')
import numpy as np
from synth16 import *
from dread_kit import *
from bosses16 import snort
_line = line                                                         # dread_kit's
R = None
broad = lambda ph: [(m, d * 2) for m, d in ph]
up = lambda ph, n: [(m + n if m is not None else None, d) for m, d in ph]
T = lambda v: v * (0.6 if TALK else 1)                               # quieter while talking

def boss_drums(S, t, b, bars, beats=4, vol=1.0, kicks=(0, 1, 2, 3), snares=(1, 3), sub=4, fills=True):
    """Boss drums, never letting up: a double kick rolling in sixteenths under the main kicks, the war drum on every
    beat, the snare cracking where asked with ghost notes between, a crash every fourth bar, a snare-and-tom fill
    into every fourth bar. While talking: the shaker and a soft kick on one."""
    bar = beats * b
    for k in range(bars):
        at = t + k * bar
        for j in range(beats * sub): S.add(at + j * b / sub, drum('shaker', T((0.09 if j % 2 else 0.06) * vol)), pan=0.35)
        if TALK:
            S.add(at, drum('kick', 0.12 * vol)); continue
        fill = fills and k % 4 == 3
        for j in range(beats * 4):                                    # the double kick rolling
            if fill and j >= (beats - 1) * 4: break
            S.add(at + j * b / 4, drum('kick', (0.12 if j % 2 == 0 else 0.085) * vol))
        for j in range(beats): S.add(at + j * b, drum('taiko', (0.24 if j == 0 else 0.14) * vol), pan=-0.15)
        for j in kicks: S.add(at + j * b, drum('kick', 0.26 * vol))
        for j in snares: S.add(at + j * b, drum('snare', 0.4 * vol), pan=0.12)
        for j in range(beats * 4):                                    # ghost snares
            if j % 4 == 3 and not fill: S.add(at + j * b / 4, drum('snare', 0.07 * vol), pan=0.12)
        if k % 4 == 0: S.add(at, cymbal(0.08 * vol, 1.6), pan=(0.3, -0.3)[k // 4 % 2])
        if fill:
            for i in range(8): S.add(at + (beats - 1) * b + i * b / 8, drum(('snare', 'tomhi', 'tomhi', 'tom')[i // 2] if i < 6 else 'tom', (0.16 + 0.03 * i) * vol), pan=(-0.3, 0.3)[i % 2])

def tension(S, t, b, bars, beats=4, notes=(86, 87), vol=1.0):
    """High strings trembling all the way through, quietly: there is never a moment to breathe."""
    for j in range(int(bars * beats * 4)): S.add(t + j * b / 4, stab(notes[j % 2], b / 4 * 0.9, vol=T(0.016 * vol)), pan=(-0.45, 0.45)[j % 2])

def line(S, t, b, notes, layers, talk_vol=0.04):
    """dread_kit's line, with a bright brass doubling an octave up on top (or in unison, if that would be too high)."""
    top = max([m for m, d in notes if m is not None] or [0]) + layers[0][1]
    sh = layers[0][1] + (12 if top + 12 <= 93 else 0)
    return _line(S, t, b, notes, list(layers) + [(brass, sh, 0.07, 0.35)], talk_vol)

def drive(S, t, b, roots, riff, acc, vol=1.0, beats=4, unit=None):
    """The pattern (as pattern() in dread_kit), one root per bar, at any bar length: unit is the length of one step.
    In the fight the bass churns in twice the notes (each step struck twice), and every second bar ends on a hit:
    the whole band stabbing the root together on the last step."""
    unit = unit or b / 2; bv, sv = (0.75, 0.5) if TALK else (1.0, 1.0); bar = len(riff) * unit
    for k, r in enumerate(roots):
        for i, iv in enumerate(riff):
            if iv is None: continue
            at = t + k * bar + i * unit; a = 1.0 if acc[i] else 0.62
            if TALK: S.add(at, pluckbass(r + iv - 12, unit * 0.8, vol=0.095 * vol * a * bv))
            else:
                for h in (0, 1): S.add(at + h * unit / 2, pluckbass(r + iv - 12, unit / 2 * 0.85, vol=0.09 * vol * (a if h == 0 else 0.7)))
            S.add(at, stab(r + iv + 12, unit * 0.7, vol=0.1 * vol * a * sv), pan=(-0.3, 0.3)[i % 2])
            if not TALK and acc[i]: S.add(at, brass(r + iv, unit * 0.6, vol=0.05 * vol), pan=0.1)
        if not TALK and k % 2 == 1:                                    # the band hit
            at = t + k * bar + (len(riff) - 1) * unit
            for m in (r - 12, r, r + 7, r + 12): S.add(at, brass(m, unit * 0.9, vol=0.07 * vol), pan=-0.1)
            S.add(at, stab(r + 24, unit * 0.8, vol=0.06 * vol), pan=0.3); S.add(at, drum('taiko', 0.3 * vol), pan=-0.1)

def jingle_hit(S, roots, choir_notes):
    if not fight(): return
    S.add(0, drum('taiko', 0.6)); S.add(0, timpani(roots[0], 0.4)); S.add(0, cymbal(0.09, 2.5), pan=0.2)
    for m in roots: S.add(0, brass(m, 1.6, vol=0.12), pan=-0.1)
    for m in choir_notes: S.add(0, menchoir(m, 2.0, vol=0.07))

def roll_in(S, t, beats, b, vol=1.0):                                # a snare roll into the top
    if not fight(): return
    n = int(beats * 4)
    for j in range(n): S.add(t + j * b / 4, drum('snare', (0.05 + 0.3 * j / (n - 1)) * vol), pan=0.12)

# ------------------------------------------------------------------ the Great Boar
PCALL = [(74, 1), (69, .5), (74, .5), (81, 2)]                       # Pada's horn call
PADA = [(74, 1), (69, .5), (74, .5), (78, 1), (76, 1), (74, 1.5), (71, .5), (69, 2), (71, 1), (74, 1), (76, 1), (78, 1), (76, 3), (R, 1),
        (78, 1), (81, 1), (83, 1), (81, .5), (78, .5), (76, 1), (74, 1), (71, 2), (69, 1), (71, .5), (74, .5), (76, 1), (78, .5), (76, .5), (74, 3), (R, 1)]
HUNT = [({78: 77, 71: 70, 83: 82}.get(m, m), d) for m, d in PADA]   # ... in D minor
BOARM = [(50, 1), (50, .5), (53, .5), (50, 1), (51, 1), (50, 1), (50, .5), (53, .5), (56, 1), (55, 1),
         (50, 1), (50, .5), (53, .5), (50, 1), (51, 1), (58, 1.5), (57, .5), (53, 1), (51, 1)]   # the boar's motif: 4 bars
BRIFF = (0, 0, 3, 0, 1, 0, 3, 1)                                     # D D F D Eb D F Eb: the stomp
BACC = (1, 0, 1, 0, 1, 0, 1, 0)
JRIFF = (0, 0, 7, 0, 12, 0, 7, 0)                                    # in D major: no minor third, no E flat
BOAR_TALK = [
    ([(74, 1), (77, 1), (81, 1), (80, 5)], [(50, 1), (51, 1), (50, 2), (45, 4)]),                # D F A G#?   D Eb D A
    ([(81, 1), (77, 1), (74, 1), (76, 1), (74, 4)], [(53, 1), (51, 1), (50, 2), (50, 4)]),       # Pada's call, softly
    ([(74, 1), (69, 1), (74, 1), (81, 5)], [(50, 2), (51, 2), (50, 4)]),                         # D A D A      D Eb D
    ([(81, 1), (80, 1), (77, 1), (76, 1), (74, 4)], [(51, 2), (53, 2), (50, 4)]),                # A G# F E D   Eb F D
]

def boar():
    np.random.seed(3101)
    b = 60 / 176; bar = 4 * b; INTRO = 3; BARS = 36
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    def roar(t, vol=0.3):
        if TALK: vol *= 0.4
        for m in (38, 39, 45): S.add(t, brass(m + 12, 1.6 * b, vol=vol * 0.5))
        n = int(1.3 * SR); x = np.random.uniform(-1, 1, n); x = np.convolve(x, np.ones(30) / 30, 'same'); tt = np.arange(n) / SR
        S.add(t, x * np.exp(-tt / 0.45) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 24 * tt))) * vol * 3)
    pat = lambda t, roots, vol=1.0, riff=BRIFF: drive(S, t, b, roots, riff, BACC, vol)
    drm = lambda t, bars, vol=1.0: boss_drums(S, t, b, bars, vol=vol, kicks=(0, 0.5, 1, 2, 2.5, 3))
    # the jingle (three bars): a hit and the roar; Pada's horn call blown in full; the stomp starting; a roll
    jingle_hit(S, (38, 39, 50), (50, 51)); roar(0.1, 0.3)
    line(S, bar, b, PCALL + PCALL, [(horn, -12, 0.3, -0.2), (brass, 0, 0.22, 0.2)], talk_vol=0)
    pat(bar, [50, 50], 0.9); roll_in(S, 2 * bar + 2 * b, 2, b)
    # 1-8: Pada's tune in D minor on horns and brass, over the stomp
    A = [50, 43, 46, 45, 50, 45, 43, 50]
    pat(B(1), A); drm(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A])
    line(S, B(1), b, HUNT, [(horn, 0, 0.24, -0.15), (brass, -12, 0.16, 0.15), (strings, 12, 0.06, 0.3)])
    # 9-16: the boar: its motif low on brass and men's voices; high strings shaking; roars
    Bq = [50, 50, 51, 50, 50, 50, 51, 45]
    pat(B(9), Bq, 1.05); drm(B(9), 8, 1.05); voices(S, B(9), bar, [r - 12 for r in Bq], 1.1)
    line(S, B(9), b, BOARM + BOARM, [(brass, 12, 0.22, -0.1), (menchoir, 0, 0.16, 0.15), (horn, 12, 0.1, 0.3)])
    tremble(S, B(9), b, 8, notes=(86, 87))
    for k in (9, 13): roar(B(k), 0.24)
    roar(B(16) + 2 * b, 0.2)
    # 17-24: Pada's tune high on strings and choir; his horn call answering every other bar
    pat(B(17), A, 1.05); drm(B(17), 8, 1.05); voices(S, B(17), bar, [r - 12 for r in A], 1.1)
    line(S, B(17), b, HUNT, [(strings, 12, 0.1, 0.2), (brass, 0, 0.18, -0.15), (choir, 0, 0.06, 0.0)])
    for k in (18, 20, 22, 24): call(S, B(k) + 2 * b, b, [(m, d / 2) for m, d in PCALL], 0.8)
    if fight(): S.add(B(17), cymbal(0.1, 2), pan=0.3)
    # 25-32: Pada rises: his tune in D major at full tilt
    J = [50, 43, 47, 45, 50, 45, 43, 50]
    pat(B(25), J, 1.1, riff=JRIFF); drm(B(25), 8, 1.1); voices(S, B(25), bar, [r - 12 for r in J], 1.2)
    line(S, B(25), b, PADA, [(brass, 0, 0.24, -0.15), (horn, -12, 0.16, 0.15), (strings, 12, 0.09, 0.3)])
    if fight(): S.add(B(25), cymbal(0.11, 2.5), pan=-0.3)
    # 33-36: the boar against the horn call, a step up (E minor); a roll and a roar back to the top
    Dq = [52, 52, 53, 52]
    pat(B(33), Dq, 1.15); drm(B(33), 4, 1.15); voices(S, B(33), bar, [r - 12 for r in Dq], 1.2)
    line(S, B(33), b, up(BOARM, 2), [(brass, 12, 0.22, -0.1), (menchoir, 0, 0.16, 0.15)])
    for k in (33, 34, 35): call(S, B(k) + 2 * b, b, up(PCALL, 2), 1.0)
    roar(B(33), 0.26); roll_in(S, B(36) + 2 * b, 2, b)
    talk(S, B(1), b, BOAR_TALK + BOAR_TALK + BOAR_TALK[:1])          # nine exchanges: 36 bars
    tension(S, t0, b, BARS, 4, (86, 87))
    finish(S, 'Boss_Great_Boar', t0, END, drive=5.2, gain=0.72, talk_gain=0.73)

# ------------------------------------------------------------------ Parl
A4, B4, C5, D5, Ds5, E5, G4, Gs4, Fs4, E4 = 69, 71, 72, 74, 75, 76, 67, 68, 66, 64
JIG = [(A4, 1), (C5, 1), (E5, 1), (Ds5, 1), (E5, 1), (C5, 1), (B4, 2), (G4, 1), (A4, 3),
       (E4, 1), (G4, 1), (A4, 1), (B4, 1), (C5, 1), (D5, 1), (E5, 2), (D5, 1), (B4, 3),
       (C5, 1), (B4, 1), (A4, 1), (Gs4, 1), (A4, 1), (B4, 1), (C5, 2), (E5, 1), (A4, 3),
       (Fs4, 1), (G4, 1), (A4, 1), (C5, 2), (B4, 1), (A4, 6)]          # Parl's jig, in eighths: 4 bars of 12/8
_q = [(72, .5), (67, .5), (72, .5), (73, .5), (75, 1), (72, 1), (79, 1.5), (77, .5), (75, .5), (73, .5), (72, 1),
      (70, .5), (72, .5), (73, .5), (75, .5), (77, .5), (75, .5), (73, 1), (72, 2), (67, 2)]
SRIFF = [(m - 3, int(d * 2)) for m, d in _q] + [(R, 4)]              # the Seafarer riff (A phrygian), in eighths: 3 bars
HOME = [(A4, 3), (E4, 3), (A4, 3), (B4, 3), (C5, 6), (B4, 3), (A4, 3),
        (C5, 3), (G4, 3), (C5, 3), (D5, 3), (E5, 9), (R, 3)]          # his homesick fanfare, broad: 4 bars
PRIFF = (0, 0, 7, 0, 0, 3, 0, 0, 6, 0, 7, 10)                        # A A E | A A C | A A D# | A E G
PACC = (1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0)
PARL_TALK = [
    ([(69, 1), (72, 1), (76, 1), (75, 5)], [(57, 2), (52, 2), (57, 4)]),                         # A C E D#?    A E A
    ([(76, 1), (72, 1), (71, 1), (67, 1), (69, 4)], [(58, 1), (57, 1), (55, 2), (57, 4)]),       # E C B G A    Bb A G A
    ([(69, 1), (64, 1), (69, 1), (71, 1), (72, 4)], [(52, 2), (55, 2), (57, 4)]),                # the fanfare  E G A
    ([(72, 1), (71, 1), (69, 1), (68, 1), (69, 4)], [(58, 2), (57, 2), (52, 4)]),                # C B A G# A   Bb A E
]

def parl():
    np.random.seed(3102)
    e = 60 / 112 / 3; b = 3 * e; bar = 4 * b; INTRO = 2; BARS = 28   # 12/8: b is a dotted quarter
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0: drive(S, t, b, roots, PRIFF, PACC, vol, unit=e)
    def drm(t, bars, vol=1.0):                                       # a gallop: the kick on every beat, the high drum on the last eighth
        boss_drums(S, t, b, bars, vol=vol, kicks=(0, 1, 2, 3), snares=(1, 3), sub=3)
        if TALK: return
        for k in range(bars):
            for j in range(4): S.add(t + k * bar + (j * 3 + 2) * e, drum('taikohi', 0.14 * vol), pan=0.3)
    eighths = lambda ph: [(m, d * e) for m, d in ph]
    def ln(t, ph, layers, talk_vol=0.04): line(S, t, 1, eighths(ph), layers, talk_vol)
    # the jingle (two bars): a hit; his whistle answered by the Seafarer fanfare's chord; the gallop starting
    jingle_hit(S, (45, 52, 57), (57, 64))
    if fight():
        seq(S, [(93, 1), (96, 1), (100, 1)], e, b, lambda m, d: flute(m, d * 0.9, vol=0.16), pan=0.4)
        for m in (57, 64, 69): S.add(2 * b, brass(m, 2 * b, vol=0.1), pan=-0.1)
    pat(bar, [45], 0.9); roll_in(S, bar + 3 * b, 1, b)
    # 1-8: his jig on horns and strings, twice
    A = [45, 43, 45, 40, 45, 43, 40, 45]
    pat(B(1), A); drm(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A])
    ln(B(1), JIG, [(horn, 0, 0.24, -0.15), (strings, 12, 0.07, 0.25)])
    ln(B(5), JIG, [(brass, 0, 0.22, -0.15), (strings, 12, 0.09, 0.25), (flute, 12, 0.05, 0.4)])
    # 9-14: the Seafarer riff, his old drill, on low brass and men's voices; his whistle darting above
    Bq = [45, 46, 45, 45, 46, 45]
    pat(B(9), Bq, 1.05); drm(B(9), 6, 1.05); voices(S, B(9), bar, [r - 12 for r in Bq], 1.1)
    ln(B(9), SRIFF + SRIFF, [(brass, -12, 0.22, -0.1), (menchoir, -12, 0.16, 0.15)])
    if fight():
        for k in (10, 12, 14): seq(S, [(93, 1), (96, 1), (100, 1)], e, B(k) + 2 * b, lambda m, d: flute(m, d * 0.9, vol=0.1), pan=0.45)
    # 15-22: his homesick fanfare, broad, on horns, choir and strings; the second time a step up, in B minor
    H = [45, 45, 40, 40, 48, 48, 40, 40]
    pat(B(15), H[:4], 1.05); drm(B(15), 4, 1.05); voices(S, B(15), bar, [r - 12 for r in H[:4]], 1.2)
    ln(B(15), HOME, [(horn, 0, 0.24, -0.15), (choir, 0, 0.07, 0.15), (strings, 12, 0.08, 0.3)])
    H2 = [47, 47, 42, 42]
    pat(B(19), H2, 1.1); drm(B(19), 4, 1.1); voices(S, B(19), bar, [r - 12 for r in H2], 1.2)
    ln(B(19), up(HOME, 2), [(brass, 0, 0.24, -0.15), (choir, 0, 0.08, 0.15), (strings, 12, 0.09, 0.3)])
    if fight(): S.add(B(15), cymbal(0.1, 2), pan=0.3); S.add(B(19), cymbal(0.11, 2.5), pan=-0.3)
    # 23-28: back in A minor: the jig against the riff; the fanfare's first notes hammered; a roll back
    Dq = [45, 43, 45, 40, 45, 45]
    pat(B(23), Dq, 1.1); drm(B(23), 6, 1.1); voices(S, B(23), bar, [r - 12 for r in Dq], 1.2)
    ln(B(23), JIG, [(horn, 12, 0.18, -0.2), (strings, 12, 0.08, 0.25)])
    ln(B(23), SRIFF[:14], [(brass, -12, 0.18, 0.2), (menchoir, -12, 0.12, 0.1)], talk_vol=0)
    for k in (27, 28): call(S, B(k), e, HOME[:4], 1.1)
    roll_in(S, B(28) + 2 * b, 2, b)
    talk(S, B(1), b, PARL_TALK + PARL_TALK[:3])                      # seven exchanges of four bars: 28 bars
    tension(S, t0, b, BARS, 4, (81, 82))
    finish(S, 'Boss_Parl', t0, END, drive=5.2, gain=0.8, talk_gain=0.6)

# ------------------------------------------------------------------ the Daughter of the Wells
FE = [(83, 1), (79, .5), (76, .5), (79, 1), (83, 2), (84, 1), (83, .5), (81, .5), (79, 1), (78, 1), (79, 1), (76, 2)]
FE2 = [(84, 1), (83, .5), (81, .5), (79, 1), (78, 2), (83, 1), (81, .5), (79, .5), (78, 1), (75, 1), (76, 3)]
TOU1 = [(76, 1), (79, 1), (83, 1), (82, 1.5), (83, .5), (78, 1), (79, 1), (78, 1), (76, 1), (75, 3)]
TOU2 = [(76, 1), (83, 1), (88, 1), (86, 1.5), (84, .5), (83, 1), (81, 1), (79, 1), (78, 1), (76, 3)]
WRIFF = (0, 12, 7, 12, 1, 12)                                        # E E' B E' F E': the waltz, F (her mother's key) pressing
WACC = (1, 0, 1, 0, 1, 0)
DAUGHTER_TALK = [
    ([(76, 1), (79, 1), (83, 1), (84, 5)], [(53, 2), (52, 1), (50, 1), (52, 4)]),                # E G B C?     F E D E
    ([(83, 1), (79, 1), (76, 1), (79, 1), (78, 4)], [(52, 1), (53, 1), (52, 2), (47, 4)]),       # her lament   E F E B
    ([(76, 1), (79, 1), (83, 1), (82, 5)], [(53, 2), (53, 2), (52, 4)]),                         # Tou's minuet F F E
    ([(84, 1), (83, 1), (81, 1), (78, 1), (76, 4)], [(47, 2), (53, 2), (52, 4)]),                # C B A F# E   B F E
]

def daughter():
    np.random.seed(3103)
    b = 60 / 176; bar = 3 * b; INTRO = 2; BARS = 48
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0: drive(S, t, b, roots, WRIFF, WACC, vol)
    drm = lambda t, bars, vol=1.0: boss_drums(S, t, b, bars, beats=3, vol=vol, kicks=(0, 2), snares=(1, 2))
    def bells(t, ph, vol=0.05):
        seq(S, ph, b, t, lambda m, d: bell(m + 12, max(d * 0.5, 0.4), vol=T(vol)), pan=0.45)
    # the jingle (two bars of three): a hit, E and F together; the waltz alone; her lament's first notes
    jingle_hit(S, (40, 41, 52), (52, 53))
    pat(bar, [52], 0.9); call(S, bar, b, [(83, 1), (79, .5), (76, .5), (79, 1)], 0.8)
    # 1-16: her lament broad on strings and horns, over the waltz
    A = [52, 52, 60, 60, 59, 59, 52, 52, 57, 57, 59, 59, 59, 59, 52, 52]
    pat(B(1), A); drm(B(1), 16); voices(S, B(1), bar, [r - 12 for r in A])
    line(S, B(1), b, (FE + FE2 + FE + FE2), [(strings, 0, 0.12, 0.2), (horn, -12, 0.2, -0.15), (choir, -12, 0.05, 0.0)])
    tremble(S, B(9), b, 6, notes=(88, 89), vol=0.8)
    if fight(): S.add(B(9), cymbal(0.08, 2), pan=-0.3)
    # 17-24: Tou's minuet on low brass and men's voices, the bells chiming it back
    Bq = [52, 54, 60, 59, 52, 55, 62, 52]
    pat(B(17), Bq, 1.05); drm(B(17), 8, 1.05); voices(S, B(17), bar, [r - 12 for r in Bq], 1.1)
    line(S, B(17), b, TOU1 + TOU2, [(brass, -12, 0.22, -0.15), (menchoir, -12, 0.14, 0.15)])
    bells(B(18), TOU1)
    # 25-40: her lament a semitone up, in F minor, pulling against the well
    C = [r + 1 for r in A]
    pat(B(25), C, 1.1); drm(B(25), 16, 1.1); voices(S, B(25), bar, [r - 12 for r in C], 1.2)
    line(S, B(25), b, up((FE + FE2 + FE + FE2), 1), [(brass, 0, 0.2, -0.15), (strings, 12, 0.1, 0.2), (menchoir, -12, 0.1, 0.1)])
    if fight(): S.add(B(25), cymbal(0.11, 2.5), pan=0.3); S.add(B(33), cymbal(0.09, 2), pan=-0.3)
    # 41-48: back in E minor: E against F hammered; her lament's first notes called; a roll back
    Dq = [52, 53, 52, 53, 52, 53, 52, 52]
    pat(B(41), Dq, 1.15); drm(B(41), 8, 1.15); voices(S, B(41), bar, [r - 12 for r in Dq], 1.2)
    for k in (41, 43, 45): call(S, B(k), b, [(83, 1), (79, .5), (76, .5), (79, 1), (84, 2), (83, 1)], 1.0 + 0.05 * (k - 41))
    roll_in(S, B(48), 3, b)
    talk(S, B(1), b, DAUGHTER_TALK + DAUGHTER_TALK + DAUGHTER_TALK[:1])   # nine exchanges: 144 beats
    tension(S, t0, b, BARS, 3, (88, 89))
    finish(S, 'Boss_Daughter_Wells', t0, END, drive=5.2, gain=0.72, talk_gain=0.63)

# ------------------------------------------------------------------ the Lady of the Woods
LF1 = [(84, .5), (81, .5), (77, .5), (81, .5), (84, 1), (86, .5), (84, .5), (82, .5), (81, .5), (79, .5), (81, .5), (77, 2)]
LF2 = [(86, .5), (84, .5), (82, .5), (81, .5), (79, 1), (84, 1), (81, .5), (77, .5), (79, .5), (76, .5), (77, 2)]
THEME = LF1 + LF2 + LF1 + LF2                                        # 8 bars: her theme at full speed, twice
TEMPER = [({81: 80, 86: 85}.get(m, m), d) for m, d in THEME]         # her temper: F minor
SECOND = LF2 + LF1 + LF2 + LF1
SPROUT = [(77, .25), (80, .25), (84, .25), (89, 1.25)]
LRIFF = (0, 0, 12, 0, 0, 13, 12, 7)                                  # F F F' F F Gb' F' C: her stomp
LJRIFF = (0, 0, 12, 0, 0, 12, 7, 0)                                  # ... in F major
LACC = (1, 0, 1, 0, 1, 0, 1, 0)
LADY_TALK = [
    ([(77, 1), (80, 1), (84, 1), (85, 5)], [(49, 2), (48, 1), (46, 1), (41, 4)]),                # F Ab C Db?   Db C Bb F
    ([(84, 1), (80, 1), (77, 1), (80, 1), (84, 4)], [(41, 2), (48, 2), (41, 4)]),                # her theme    F C F
    ([(85, 1), (84, 1), (82, 1), (80, 1), (79, 4)], [(46, 2), (49, 1), (48, 1), (41, 4)]),       # Db C Bb Ab G Bb Db C F
    ([(77, 1), (81, 1), (84, 1), (89, 5)], [(48, 2), (46, 2), (41, 4)]),                         # the sprout, in the major: C Bb F
]

def lady():
    np.random.seed(3104)
    b = 60 / 168; bar = 4 * b; INTRO = 3; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0, riff=LRIFF: drive(S, t, b, roots, riff, LACC, vol)
    drm = lambda t, bars, vol=1.0: boss_drums(S, t, b, bars, vol=vol, kicks=(0, 1, 2, 2.5, 3), snares=(1, 3))
    def organ_chord(t, r, minor=True, dur=None, vol=1.0):            # her chord: organ and choir, root, fifth and third
        dur = dur or bar * 0.98
        for m in (r, r + 7, r + (3 if minor else 4) + 12): S.add(t, organ(m, dur, vol=T(0.03 * vol)), pan=-0.2)
    def tomsroll(t, bars, vol=1.0):                                  # the forest's toms, under the drums
        if TALK: return
        for k in range(bars):
            for j, kind, v in ((3, 'tom', 0.12), (6, 'tomhi', 0.12), (10, 'tomhi', 0.1), (14, 'tom', 0.12)):
                S.add(t + k * bar + j * b / 4, drum(kind, v * vol), pan=(-0.3 if kind == 'tom' else 0.3))
    # the jingle (three bars): a huge snort and her chord; the sprout in her temper; the stomp starting; a roll
    jingle_hit(S, (41, 48, 53), (53, 56))
    if fight(): snort(S, 0.05, 0.3); snort(S, 2 * bar + b, 0.18, 0.3)
    organ_chord(0, 53, dur=2 * bar)
    call(S, bar, b, SPROUT + [(None, .5)] + SPROUT, 1.0)
    pat(bar, [53, 53], 0.9); roll_in(S, 2 * bar + 2 * b, 2, b)
    # 1-8: Falmi's theme in her temper, broad, on horns, low brass and men's voices
    A = [53, 53, 58, 58, 61, 60, 53, 53]
    pat(B(1), A); drm(B(1), 8); tomsroll(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A])
    for k, r in enumerate(A): organ_chord(B(1 + k), r, minor=r in (53, 58))
    line(S, B(1), b, TEMPER, [(horn, 0, 0.24, -0.15), (brass, -12, 0.16, 0.15), (menchoir, -12, 0.1, 0.0)])
    if fight():
        for k in (2, 4, 6, 8): snort(S, B(k) + 3 * b, 0.1, (-0.5, 0.5)[k // 2 % 2])
    # 9-16: her ancient self: the theme in F major on full choir, organ and brass
    J = [53, 53, 58, 58, 60, 60, 53, 53]
    pat(B(9), J, 1.05, riff=LJRIFF); drm(B(9), 8, 1.05); tomsroll(B(9), 8); voices(S, B(9), bar, [r - 12 for r in J], 1.1)
    for k, r in enumerate(J): organ_chord(B(9 + k), r, minor=False, vol=1.3)
    line(S, B(9), b, THEME, [(brass, 0, 0.22, -0.15), (choir, 0, 0.08, 0.15), (strings, 12, 0.08, 0.3)])
    if fight(): S.add(B(9), cymbal(0.11, 2.5), pan=0.3)
    # 17-24: her temper again, the second half of the theme against it on the horns
    pat(B(17), A, 1.1); drm(B(17), 8, 1.1); tomsroll(B(17), 8, 1.1); voices(S, B(17), bar, [r - 12 for r in A], 1.2)
    for k, r in enumerate(A): organ_chord(B(17 + k), r, minor=r in (53, 58))
    line(S, B(17), b, TEMPER, [(strings, 12, 0.1, 0.2), (brass, 0, 0.18, -0.15)])
    line(S, B(17), b, [({81: 80, 86: 85}.get(m, m), d) for m, d in SECOND], [(horn, -12, 0.16, -0.35)], talk_vol=0)
    tremble(S, B(21), b, 4, notes=(84, 85))
    # 25-32: a step up into G minor: her temper climbing, the sprout stabbed at the end; a roll back
    G = [r + 2 for r in A]
    pat(B(25), G, 1.15); drm(B(25), 8, 1.15); tomsroll(B(25), 8, 1.15); voices(S, B(25), bar, [r - 12 for r in G], 1.2)
    for k, r in enumerate(G): organ_chord(B(25 + k), r, minor=r in (55, 60))
    line(S, B(25), b, up(TEMPER, 2)[:16], [(brass, 0, 0.22, -0.15), (strings, 12, 0.1, 0.2), (menchoir, -12, 0.1, 0.0)])
    for k, r in zip((29, 30, 31, 32), (0, 2, 4, 5)): call(S, B(k) + 2 * b, b, up(SPROUT, 2 + r), 1.1)
    if fight(): S.add(B(25), cymbal(0.12, 2.5), pan=-0.3); snort(S, B(32), 0.18)
    roll_in(S, B(32) + 2 * b, 2, b)
    talk(S, B(1), b, LADY_TALK + LADY_TALK)
    tension(S, t0, b, BARS, 4, (84, 85))
    finish(S, 'Boss_Lady_Woods', t0, END, drive=5.2, gain=0.7, talk_gain=0.66)

# ------------------------------------------------------------------ the Seafarers
G4, Ab4, Bb4, C5, Db5, Eb5, F5, G5, Ab5, Bb5, C6 = 67, 68, 70, 72, 73, 75, 77, 79, 80, 82, 84
FANFARE = [(C5, .5), (G4, .5), (C5, .5), (Db5, .5), (Eb5, 1), (C5, 1),
           (G5, 1.5), (F5, .5), (Eb5, .5), (Db5, .5), (C5, 1),
           (Bb4, .5), (C5, .5), (Db5, .5), (Eb5, .5), (F5, .5), (Eb5, .5), (Db5, 1),
           (C5, 2), (G4, 2)]                                         # the Seafarer fanfare (C phrygian): 4 bars
FCALL = FANFARE[:6]                                                  # C G C Db Eb C
RUNS = [(C6, .25), (Bb5, .25), (Ab5, .25), (G5, .25), (F5, .25), (Eb5, .25), (Db5, .25), (C5, .25)] * 2 + \
       [(Eb5, .5), (F5, .5), (G5, .5), (Ab5, .5), (G5, 1), (F5, .5), (Eb5, .5)] + \
       [(Db5, .25), (Eb5, .25), (F5, .25), (G5, .25), (Ab5, .25), (Bb5, .25), (C6, .25), (Db5 + 12, .25)] * 2 + \
       [(C6, 2), (G5, 2)]                                            # 4 bars
SFRIFF = (0, 0, 12, 0, 1, 0, 10, 0)                                  # C C C' C Db C Bb C: the drill
SFACC = (1, 0, 0, 0, 1, 0, 0, 0)
SEA_TALK = [
    ([(72, 1), (75, 1), (79, 1), (80, 5)], [(48, 2), (49, 2), (48, 4)]),                         # C Eb G Ab?   C Db C
    ([(79, 1), (77, 1), (75, 1), (73, 1), (72, 4)], [(49, 1), (48, 1), (46, 2), (48, 4)]),       # G F Eb Db C  Db C Bb C
    ([(72, 1), (67, 1), (72, 1), (75, 5)], [(43, 2), (48, 2), (48, 4)]),                         # the fanfare  G C C
    ([(80, 1), (79, 1), (75, 1), (73, 1), (72, 4)], [(49, 2), (49, 2), (48, 4)]),                # Ab G Eb Db C Db Db C
]

def seafarers():
    np.random.seed(3105)
    b = 60 / 156; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0: drive(S, t, b, roots, SFRIFF, SFACC, vol)
    def drill(t, bars, vol=1.0, kick=True):                          # the snare drilled in sixteenths; the kick marching
        for k in range(bars):
            at = t + k * bar
            for j in range(16):
                v = 0.3 if j in (4, 12) else (0.1 if j % 2 == 0 else 0.05)
                S.add(at + j * b / 4, drum('snare', v * vol * (0.25 if TALK else 1)), pan=0.15)
            if TALK: S.add(at, drum('kick', 0.12 * vol)); continue
            if kick:
                for j in (0, 1, 2, 3): S.add(at + j * b, drum('kick', (0.26 if j % 2 == 0 else 0.16) * vol))
            S.add(at, timpani(36, 0.16 * vol)); S.add(at, drum('taiko', 0.14 * vol), pan=-0.15)
            if k % 8 == 0: S.add(at, cymbal(0.08 * vol, 1.5), pan=0.3)
    # the jingle (two bars): a drilled snare roll; brass clusters, then the hit
    if fight():
        for i in range(16): S.add(i * b / 4, drum('snare', 0.06 + i * 0.018), pan=0.15)
        for tt, ivs in ((0, (0, 7)), (1, (0, 1)), (1.5, (0, 7, 12))):
            for iv in ivs: S.add((4 + tt * 2) * b, brass(60 + iv, b * 0.9 if tt < 1.5 else 2 * b, vol=0.14))
        S.add(7 * b, timpani(36, 0.4)); S.add(7 * b, cymbal(0.1), pan=-0.2)
    pat(bar + 2 * b, [48], 0.8)
    # 1-8: the drill and the pattern; the fanfare's first notes as cold calls
    A = [48, 48, 48, 48, 44, 44, 46, 46]
    pat(B(1), A); drill(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A])
    call(S, B(4), b, FCALL); call(S, B(8), b, FCALL, 1.1)
    # 9-16: the fanfare in full on low brass and men's voices
    Bq = [48, 44, 46, 48, 53, 49, 51, 43]
    pat(B(9), Bq, 1.05); drill(B(9), 8, 1.05); voices(S, B(9), bar, [r - 12 for r in Bq], 1.1)
    line(S, B(9), b, FANFARE + up(FANFARE, 5), [(brass, -12, 0.22, -0.15), (menchoir, -12, 0.14, 0.15), (horn, 0, 0.08, 0.3)])
    # 17-24: the drill alone, no kick; the fanfare's runs on a piccolo; building back
    C = [48, 48, 44, 44, 46, 46, 43, 43]
    pat(B(17), C, 0.9); drill(B(17), 8, 0.9, kick=False)
    seq(S, RUNS + RUNS, b, B(17), lambda m, d: flute(m + 12, d * 0.9, vol=T(0.08)), pan=0.35)
    tremble(S, B(21), b, 4, notes=(84, 85))
    roll_in(S, B(24) + 2 * b, 2, b)
    # 25-32: everything, a fourth up: the fanfare on brass and strings, Thenmy's D flat hammered at the end
    Dq = [53, 49, 51, 53, 53, 49, 51, 48]
    pat(B(25), Dq, 1.1); drill(B(25), 8, 1.1); voices(S, B(25), bar, [r - 12 for r in Dq], 1.2)
    line(S, B(25), b, up(FANFARE, 5) + FANFARE, [(brass, 0, 0.22, -0.15), (strings, 12, 0.09, 0.25), (menchoir, -12, 0.1, 0.0)])
    if fight(): S.add(B(25), cymbal(0.1, 2.5), pan=-0.3)
    talk(S, B(1), b, SEA_TALK + SEA_TALK)
    finish(S, 'Battle_Seafarers', t0, END, drive=5.2, gain=0.82, talk_gain=0.7)

# ------------------------------------------------------------------ Meneswa
_MT = [[(72, 2), (78, 1)], [(77, 1.5), (75, .5), (73, 1)], [(72, 1), (73, 1), (75, 1)], [(73, 3)],
       [(80, 2), (79, 1)], [(78, 1.5), (77, .5), (75, 1)], [(73, 1), (72, 1), (71, 1)], [(72, 3)]]   # her theme, 3/4
MTHEME = [n for bar_ in _MT for n in [(bar_[0][0], bar_[0][1] + 1)] + bar_[1:]]   # ... in 4/4: each bar's first note held
MRIFF2 = (0, 0, 6, 0, 0, 1, 0, 6)                                     # C C Gb C C Db C Gb
MACC2 = (1, 0, 1, 0, 1, 0, 1, 0)
MROOTS = [60, 61, 60, 61, 56, 54, 55, 60]                             # Cm Db Cm Db | Ab Gb G Cm
MCH = {60: (60, 63, 67), 61: (61, 65, 68), 56: (56, 60, 63), 54: (54, 58, 61), 55: (55, 59, 62)}
TRI = [(72, .5), (78, 1.5)]                                          # C up to G flat: her tritone
FIFTH = [(72, .5), (79, 1.5)]                                        # C up to G: Thenmy's noble fifth
MENESWA_TALK = [
    ([(72, 1), (75, 1), (79, 1), (80, 5)], [(48, 2), (54, 2), (48, 4)]),                         # C Eb G Ab?   C Gb C
    ([(79, 1), (77, 1), (75, 1), (73, 1), (72, 4)], [(49, 1), (48, 1), (54, 2), (53, 4)]),       # G F Eb Db C  Db C Gb F
    ([(72, 1), (79, 2), (77, 1), (76, 4)], [(54, 2), (53, 1), (51, 1), (49, 4)]),                # Thenmy's fifth: C G F E   Gb F Eb Db
    ([(75, 1), (77, 1), (79, 1), (84, 5)], [(49, 2), (47, 2), (48, 4)]),                         # Eb F G C?    Db B C
]

def meneswa():
    np.random.seed(3106)
    b = 60 / 172; bar = 4 * b; INTRO = 3; BARS = 36
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0: drive(S, t, b, [r - 12 for r in roots], MRIFF2, MACC2, vol)
    def drm(t, bars, vol=1.0, drill=False):                         # double-kick sixteenths; snare and organ on two and four
        boss_drums(S, t, b, bars, vol=vol, kicks=(0, 0.25, 1, 1.25, 2, 2.25, 3, 3.25), snares=(1, 3))
        if TALK: return
        for k in range(bars):
            if drill:
                for j in range(16): S.add(t + k * bar + j * b / 4, drum('snare', (0.1 if j % 2 == 0 else 0.05) * vol), pan=0.15)
    def chords(t, roots, vol=1.0):                                  # organ chords cracking on two and four
        for k, r in enumerate(roots):
            for j in (1, 3):
                for m in MCH[r]: S.add(t + k * bar + j * b, organ(m, b * 0.45, vol=T(0.035 * vol)), pan=(-0.3, 0.3)[j // 2])
    def toll(t, m=72, vol=0.06):                                    # a bell tolling
        S.add(t, bell(m, 2.0, vol=T(vol)), pan=-0.3); S.add(t, bell(m + 6, 1.6, vol=T(vol * 0.4)), pan=0.3)
    def fire(t, beats=4, vol=0.1):                                  # the forests burning: a roar swelling
        n = int(beats * b * SR); x = lowpass(np.random.uniform(-1, 1, n), 1200)
        tt = np.arange(n) / SR; crackle = (np.random.uniform(0, 1, n) > 0.997) * np.random.uniform(-1, 1, n) * 3
        S.add(t, (x * 2 + crackle) * np.sin(np.pi * tt / tt[-1]) ** 2 * vol * (0.4 if TALK else 1), pan=0.2)
    # the jingle (three bars): the bell tolling twice over an organ drone; the tritone slashed on the brass; a roll
    for k in range(2): toll(k * 1.5 * b, 60, 0.12)
    S.add(0, organ(36, 2 * bar, vol=T(0.08))); S.add(0, organ(42, 2 * bar, vol=T(0.05)))
    if fight():
        S.add(bar, drum('taiko', 0.6)); S.add(bar, timpani(36, 0.4)); S.add(bar, cymbal(0.09, 2.5), pan=0.2)
        for m in (48, 54, 60): S.add(bar, brass(m, 1.6, vol=0.12), pan=-0.1)
    call(S, bar, b, TRI + TRI, 1.1)
    pat(2 * bar, [60], 0.9); roll_in(S, 2 * bar + 2 * b, 2, b)
    # 1-8: her theme on organ and low brass, over the pattern
    pat(B(1), MROOTS); drm(B(1), 8); chords(B(1), MROOTS); voices(S, B(1), bar, [r - 24 for r in MROOTS])
    line(S, B(1), b, MTHEME, [(brass, 0, 0.22, -0.15), (organ, 0, 0.05, 0.15), (horn, -12, 0.1, 0.0)])
    for k in (1, 5): toll(B(k) + 0.5 * b)
    # 9-16: her army's drill: the Seafarer fanfare on low brass and men's voices over the drilled snare
    Bq = [60, 56, 58, 60, 65, 61, 63, 55]
    pat(B(9), Bq, 1.05); drm(B(9), 8, 1.05, drill=True); voices(S, B(9), bar, [r - 24 for r in Bq], 1.1)
    line(S, B(9), b, FANFARE + FANFARE, [(brass, -12, 0.22, -0.15), (menchoir, -12, 0.14, 0.15)])
    call(S, B(12) + 2 * b, b, TRI, 1.0); call(S, B(16) + 2 * b, b, TRI, 1.1)
    # 17-24: her theme high on the choir, strings shivering above, the bells on its tritones
    pat(B(17), MROOTS, 1.05); drm(B(17), 8, 1.05); chords(B(17), MROOTS, 1.2); voices(S, B(17), bar, [r - 24 for r in MROOTS], 1.2)
    line(S, B(17), b, MTHEME, [(choir, 0, 0.08, 0.0), (strings, 12, 0.08, 0.3), (brass, 0, 0.14, -0.2)])
    seq(S, [(m + 12 if m in (78, 71, 80) else None, d) for m, d in MTHEME], b, B(17), lambda m, d: bell(m, 1.2, vol=T(0.06)), pan=-0.4)
    tremble(S, B(21), b, 4, notes=(84, 85))
    if fight(): S.add(B(17), cymbal(0.1, 2), pan=0.3)
    # 25-32: unmasked: Thenmy's fifth called, her tritone answering; fire; her theme a step up in C-sharp minor
    U = [61, 61, 62, 62, 61, 61, 62, 61]
    pat(B(25), U, 1.1); drm(B(25), 8, 1.1); voices(S, B(25), bar, [r - 24 for r in U], 1.2)
    for k in (25, 26):
        call(S, B(k), b, FIFTH, 0.7, 12); call(S, B(k) + 2 * b, b, up(TRI, 1), 1.2)
    fire(B(26), 8, 0.1)
    U2 = [r + 1 for r in MROOTS[:6]]
    line(S, B(27), b, up(MTHEME, 1)[:16], [(brass, 0, 0.22, -0.15), (strings, 12, 0.1, 0.2), (menchoir, -12, 0.1, 0.0)])
    for k, r in enumerate(U2):                                       # her organ chords, a step up
        for j in (1, 3):
            for m in MCH[r - 1]: S.add(B(27 + k) + j * b, organ(m + 1, b * 0.45, vol=T(0.04)), pan=(-0.3, 0.3)[j // 2])
    fire(B(30), 8, 0.12)
    if fight(): S.add(B(25), cymbal(0.12, 2.5), pan=-0.3)
    # 33-36: back in C minor: the tritone hammered, the bell tolling; a roll back to the top
    Dq = [60, 60, 61, 60]
    pat(B(33), Dq, 1.15); drm(B(33), 4, 1.15); chords(B(33), Dq, 1.2); voices(S, B(33), bar, [r - 24 for r in Dq], 1.2)
    for k in (33, 34, 35): call(S, B(k), b, TRI + TRI, 1.1 + 0.05 * (k - 33)); toll(B(k))
    roll_in(S, B(36) + 2 * b, 2, b)
    talk(S, B(1), b, MENESWA_TALK + MENESWA_TALK + MENESWA_TALK[:1])   # nine exchanges: 36 bars
    tension(S, t0, b, BARS, 4, (84, 90))
    finish(S, 'Boss_Meneswa', t0, END, drive=5.2, gain=0.74, talk_gain=0.67)

ALL = dict(boar=boar, parl=parl, daughter=daughter, lady=lady, seafarers=seafarers, meneswa=meneswa)
if __name__ == '__main__':
    for name in (sys.argv[1:] or ALL): ALL[name]()
