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
# Boss_Meneswa (C minor at 172; the Princess, Act 5, her first phase): her own theme (Thenmy's noble fifth twisted into
#   a tritone, C up to G flat, falling through his dark D flat) taken out of its slow waltz: cold, controlled and
#   military. The pattern: C hammered with the tritone leaping out of it (C C G-flat C C D-flat C G-flat); the kick in
#   double sixteenths, organ chords cracking on two and four, bells tolling. Her theme broad on the full choir; her
#   army's drill, the Seafarer fanfare, over the drilled snare; her theme high on the choir with the bells; a drop with
#   her army's call answered by her tritone; her theme broad a step up in C-sharp minor; the tritone hammered.
#   Jingle: the bell tolling twice over an organ drone, and the tritone slashed on the brass.
# Boss_Meneswa_Unmasked (C minor at 184; her second phase, from the moment she tears off her helm): no build, she is
#   already burning: a crash and her tritone screamed on brass and choir. The pattern spits Thenmy's fifth after the
#   tritone (C C G-flat C D-flat G-flat C G), in threes. Her theme torn loose at full speed, fire roaring; then her
#   mothers' eyes, the Lady of the Mountains as the Dark Lady and the Red Lady: the dark eye (half time, cold rain
#   falling on bells and harp, her theme low on the men's choir) and the red eye (double time, her own army's fanfare
#   cut to tritones and screamed, Thenmy's fifth answered every time by her tritone, fire); a drop to fire, heartbeat
#   and rain; the biggest climax of all, her theme broad a whole step up in D minor with rain and fire together;
#   C against G flat hammered. Before it, troop 97 fades her first theme out under Embers (embers16.py), near-silence.
# Usage: python3 boss_dread16.py boar parl daughter lady seafarers meneswa unmasked   (TALK=1 for the Talk versions)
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

# ------------------------------------------------------------------ the epic kit: choir, anthem, build and explosion
def fold(m, lo):                                                     # m moved by octaves into lo .. lo+11
    while m >= lo + 12: m -= 12
    while m < lo: m += 12
    return m

def big_choir(S, t, bar, roots, qual=None, vol=1.0, b=None, chant=(0, 1.5, 2, 3)):
    """The great choir: the full choir holding each chord ("aah", root, third, fifth and octave), the men chanting the
    root in a hammered rhythm under it (give b for the chant). qual: a string of m (minor) and M (major), one per bar."""
    for k, r in enumerate(roots):
        at = t + k * bar; third = 4 if qual and qual[k] == 'M' else 3; c = fold(r, 55)
        for m, pan in ((c, -0.3), (c + third, 0.3), (c + 7, -0.1), (c + 12, 0.15)):
            S.add(at, choir(m, bar * 1.02, vol=0.042 * vol * (0.1 if TALK else 1)), pan=pan)
        if b and not TALK:
            for j in chant: S.add(at + j * b, menchoir(fold(r, 43), b * 0.45, vol=0.1 * vol, attack=0.015), pan=-0.05)

def anthem(S, t, b, notes, vol=1.0, talk_vol=0.03):
    """The heroic tune, sung out: the full choir with the men an octave below, horns and brass, strings soaring above."""
    line(S, t, b, notes, [(choir, 0, 0.13 * vol, 0.0), (horn, -12, 0.2 * vol, -0.2), (brass, 0, 0.15 * vol, 0.2),
                          (menchoir, -12, 0.15 * vol, 0.05), (strings, 12, 0.09 * vol, 0.3)], talk_vol)

def boom(S, t, r, vol=1.0):
    """The explosion: war drum, kick, timpani, two crashes, the whole brass section and the men's choir at once."""
    if not fight(): return
    S.add(t, drum('taiko', 0.6 * vol), pan=-0.1); S.add(t, drum('kick', 0.4 * vol)); S.add(t, timpani(fold(r, 36), 0.5 * vol))
    S.add(t, cymbal(0.14 * vol, 3.0), pan=0.25); S.add(t, cymbal(0.1 * vol, 2.5), pan=-0.25)
    c = fold(r, 43)
    for m in (c - 12, c, c + 7, c + 12): S.add(t, brass(m, 1.2, vol=0.1 * vol), pan=-0.1)
    for m in (c, c + 7, c + 12): S.add(t, menchoir(m, 1.4, vol=0.13 * vol, attack=0.02))

def swell(S, t, b, beats, r, vol=1.0):
    """The last stretch of a build: snare and timpani rolling louder and louder, a cymbal swelling up, high strings
    trembling and climbing a semitone every beat, the choir swelling, all crashing into whatever comes next."""
    n = int(beats * 4)
    for j in range(n):
        f = j / (n - 1); at = t + j * b / 4
        if fight(): S.add(at, drum('snare', (0.04 + 0.34 * f) * vol), pan=0.12)
        if j % 2 == 0: S.add(at, timpani(fold(r, 36), (0.06 + 0.24 * f) * vol * (0.12 if TALK else 1)))
        S.add(at, stab(fold(r, 74) + j // 4, b / 4 * 0.9, vol=(0.012 + 0.04 * f) * vol * (0.3 if TALK else 1)), pan=(-0.4, 0.4)[j % 2])
    if fight():
        m = int(beats * b * SR); x = np.random.uniform(-1, 1, m); x = x - np.convolve(x, np.ones(4) / 4, 'same')
        S.add(t, x * np.linspace(0, 1, m) ** 3 * 0.13 * vol, pan=0.2)
    c = fold(r, 55)
    for k, m in enumerate((c, c + 7, c + 12, c + 15)):
        S.add(t + k * beats * b / 5, choir(m, beats * b * (1 - k / 5), vol=(0.03 + 0.012 * k) * vol * (0.2 if TALK else 1)), pan=(-0.3, 0.3)[k % 2])

def dark_drums(S, t, b, bars, beats=4, vol=1.0):
    """Ominous: a heartbeat kick and the war drum, low toms muttering on the offbeats."""
    for k in range(bars):
        at = t + k * beats * b
        S.add(at, drum('kick', T(0.2 * vol)))
        if TALK: continue
        S.add(at, drum('taiko', 0.24 * vol), pan=-0.15); S.add(at + (beats // 2) * b, drum('taiko', 0.14 * vol), pan=0.15)
        for j in range(1, beats * 2, 2): S.add(at + j * b / 2, drum('tom', 0.07 * vol), pan=0.3)

def rise(S, t, b, roots, beats, pat, vol=1.0, swell_beats=None):
    """The build: it starts low and ominous (the pattern quiet, timpani, war drums, low voices humming), the drums
    joining in the second half, louder bar by bar, then a swell crashing into the next section (put a boom() there)."""
    n = len(roots); bar = beats * b; sw = swell_beats or beats * (2 if n >= 4 else 1)
    for k, r in enumerate(roots):
        f = k / max(n - 1, 1); at = t + k * bar
        pat(at, [r], 0.5 + 0.45 * f)
        S.add(at, timpani(fold(r, 36), 0.3 * vol * (0.2 if TALK else 1)))
        if k < n / 2: dark_drums(S, at, b, 1, beats, vol * (0.8 + 0.4 * f))
        elif not TALK:
            for j in range(beats):
                S.add(at + j * b, drum('kick', (0.14 + 0.12 * f) * vol)); S.add(at + j * b, drum('taiko', (0.1 + 0.1 * f) * vol), pan=-0.15)
        else: S.add(at, drum('kick', 0.12 * vol))
        c = fold(r, 43)
        for m in (c, c + 7): S.add(at, menchoir(m, bar, vol=(0.06 + 0.07 * f) * vol * (0.25 if TALK else 1)), pan=0.1)
    swell(S, t + n * bar - sw * b, b, sw, roots[-1], vol)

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
    b = 60 / 176; bar = 4 * b; J0 = 3; INTRO = J0 + 8; BARS = 40
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    def roar(t, vol=0.3):
        if TALK: vol *= 0.4
        for m in (38, 39, 45): S.add(t, brass(m + 12, 1.6 * b, vol=vol * 0.5))
        n = int(1.3 * SR); x = np.random.uniform(-1, 1, n); x = np.convolve(x, np.ones(30) / 30, 'same'); tt = np.arange(n) / SR
        S.add(t, x * np.exp(-tt / 0.45) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 24 * tt))) * vol * 3)
    pat = lambda t, roots, vol=1.0, riff=BRIFF: drive(S, t, b, roots, riff, BACC, vol)
    drm = lambda t, bars, vol=1.0: boss_drums(S, t, b, bars, vol=vol, kicks=(0, 0.5, 1, 2, 2.5, 3))
    # the jingle (three bars): a hit and the roar; Pada's horn call blown in full; the stomp starting
    jingle_hit(S, (38, 39, 50), (50, 51)); roar(0.1, 0.3)
    line(S, bar, b, PCALL + PCALL, [(horn, -12, 0.3, -0.2), (brass, 0, 0.22, 0.2)], talk_vol=0)
    pat(bar, [50, 50], 0.7)
    # the build (eight bars): the stomp low and ominous, the boar snorting in the dark, Pada's call far off; swelling
    R0 = J0 * bar
    rise(S, R0, b, [50, 50, 51, 50, 50, 50, 51, 50], 4, pat)
    roar(R0, 0.14); roar(R0 + 4 * bar, 0.18)
    call(S, R0 + 2 * bar + 2 * b, b, PCALL, 0.6); call(S, R0 + 5 * bar + 2 * b, b, PCALL, 0.8)
    talk(S, R0, b, BOAR_TALK[2:])
    # 1-8: the explosion: Pada's hunt sung out broad by the full choir and brass, the choir chanting under it
    boom(S, B(1), 50)
    A = [50, 50, 43, 43, 46, 46, 45, 45]
    pat(B(1), A, 1.05); drm(B(1), 8, 1.05); big_choir(S, B(1), bar, A, 'mmmmMMMM', b=b)
    anthem(S, B(1), b, broad(HUNT[:14]))
    # 9-16: the boar: its motif low on brass and men's voices; high strings shaking; roars
    Bq = [50, 50, 51, 50, 50, 50, 51, 45]
    pat(B(9), Bq, 1.05); drm(B(9), 8, 1.05); voices(S, B(9), bar, [r - 12 for r in Bq], 1.2)
    big_choir(S, B(9), bar, Bq, 'mmMmmmMM', 0.7)
    line(S, B(9), b, BOARM + BOARM, [(brass, 12, 0.22, -0.1), (menchoir, 0, 0.18, 0.15), (horn, 12, 0.1, 0.3)])
    tremble(S, B(9), b, 8, notes=(86, 87))
    for k in (9, 13): roar(B(k), 0.24)
    roar(B(16) + 2 * b, 0.2)
    # 17-24: Pada's tune at full speed high on strings and choir; his horn call answering every other bar
    A2 = [50, 43, 46, 45, 50, 45, 43, 50]
    pat(B(17), A2, 1.05); drm(B(17), 8, 1.05); big_choir(S, B(17), bar, A2, 'mmMMmMmm', 0.9, b=b)
    line(S, B(17), b, HUNT, [(strings, 12, 0.1, 0.2), (brass, 0, 0.18, -0.15), (choir, 0, 0.08, 0.0)])
    for k in (18, 20, 22, 24): call(S, B(k) + 2 * b, b, [(m, d / 2) for m, d in PCALL], 0.8)
    # 25-28: the drop: the stomp alone in the dark again, building
    rise(S, B(25), b, [50, 50, 51, 51], 4, pat)
    roar(B(25), 0.2); call(S, B(26) + 2 * b, b, up(PCALL, 2), 0.8)
    # 29-36: the climax: Pada rises: his tune broad in E major, choir, brass, bells, everything
    boom(S, B(29), 52, 1.1)
    J = [52, 52, 45, 45, 49, 49, 47, 47]
    pat(B(29), J, 1.15, riff=JRIFF); drm(B(29), 8, 1.15); big_choir(S, B(29), bar, J, 'MMMMmmMM', 1.2, b=b)
    anthem(S, B(29), b, broad(up(PADA[:14], 2)), 1.1)
    seq(S, [(m + 12 if m else None, d) for m, d in broad(up(PADA[:14], 2))], b, B(29), lambda m, d: bell(m, 1.0, vol=T(0.05)), pan=-0.4)
    if fight(): S.add(B(33), cymbal(0.12, 2.5), pan=0.3)
    # 37-40: the boar against the horn call in E minor; a roar; the swell back to the top
    Dq = [52, 52, 53, 52]
    pat(B(37), Dq, 1.15); drm(B(37), 3, 1.15); voices(S, B(37), bar, [r - 12 for r in Dq], 1.2)
    line(S, B(37), b, up(BOARM, 2), [(brass, 12, 0.22, -0.1), (menchoir, 0, 0.16, 0.15)])
    for k in (37, 38): call(S, B(k) + 2 * b, b, up(PCALL, 2), 1.0)
    roar(B(37), 0.26); swell(S, B(40), b, 4, 50)
    talk(S, B(1), b, BOAR_TALK + BOAR_TALK + BOAR_TALK[:2])          # ten exchanges: 40 bars
    tension(S, t0, b, BARS, 4, (86, 87))
    finish(S, 'Boss_Great_Boar', t0, END, drive=7.0, gain=0.72, talk_gain=0.77)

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
    e = 60 / 112 / 3; b = 3 * e; bar = 4 * b; J0 = 2; INTRO = J0 + 4; BARS = 32   # 12/8: b is a dotted quarter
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
    def whistle(t, vol=0.1): seq(S, [(93, 1), (96, 1), (100, 1)], e, t, lambda m, d: flute(m, d * 0.9, vol=T(vol)), pan=0.45)
    # the jingle (two bars): a hit; his whistle answered by the Seafarer fanfare's chord; the gallop starting
    jingle_hit(S, (45, 52, 57), (57, 64))
    if fight():
        whistle(0, 0.16)
        for m in (57, 64, 69): S.add(2 * b, brass(m, 2 * b, vol=0.1), pan=-0.1)
    pat(bar, [45], 0.7)
    # the build (four bars): the gallop low in the dark, his whistle far off, swelling
    R0 = J0 * bar
    rise(S, R0, b, [45, 45, 46, 45], 4, pat)
    whistle(R0 + 1 * bar + 2 * b, 0.07); whistle(R0 + 2 * bar + 2 * b, 0.09)
    talk(S, R0, b, PARL_TALK[3:])
    # 1-4: the explosion: his homesick fanfare sung out by the full choir and brass
    boom(S, B(1), 45)
    H = [45, 41, 48, 40]
    pat(B(1), H, 1.05); drm(B(1), 4, 1.05); big_choir(S, B(1), bar, H, 'mMMM', b=b, chant=(0, 1, 2, 3))
    line(S, B(1), 1, eighths(HOME), [(choir, 0, 0.13, 0.0), (horn, -12, 0.2, -0.2), (brass, 0, 0.15, 0.2),
                                      (menchoir, -12, 0.15, 0.05), (strings, 12, 0.09, 0.3)], 0.03)
    # 5-12: his jig on horns and strings, twice, the choir chanting
    A = [45, 43, 45, 40, 45, 43, 40, 45]
    pat(B(5), A); drm(B(5), 8); voices(S, B(5), bar, [r - 12 for r in A])
    big_choir(S, B(5), bar, A, 'mMmMmMMm', 0.7, b=b, chant=(0, 1, 2, 3))
    ln(B(5), JIG, [(horn, 0, 0.24, -0.15), (strings, 12, 0.07, 0.25)])
    ln(B(9), JIG, [(brass, 0, 0.22, -0.15), (strings, 12, 0.09, 0.25), (flute, 12, 0.05, 0.4)])
    # 13-18: the Seafarer riff, his old drill, on low brass and men's voices; his whistle darting above
    Bq = [45, 46, 45, 45, 46, 45]
    pat(B(13), Bq, 1.05); drm(B(13), 6, 1.05); voices(S, B(13), bar, [r - 12 for r in Bq], 1.2)
    big_choir(S, B(13), bar, Bq, 'mMmmMm', 0.7)
    ln(B(13), SRIFF + SRIFF, [(brass, -12, 0.22, -0.1), (menchoir, -12, 0.18, 0.15)])
    if fight():
        for k in (14, 16, 18): whistle(B(k) + 2 * b)
    # 19-22: the drop: the gallop in the dark again, building
    rise(S, B(19), b, [45, 45, 46, 47], 4, pat)
    call(S, B(20), e, HOME[:4], 0.8); call(S, B(21), e, up(HOME[:4], 2), 0.9)
    # 23-30: the climax: the fanfare a step up in B minor, broad and huge; then the jig with the whole choir behind it
    boom(S, B(23), 47, 1.1)
    H2 = [r + 2 for r in H]
    pat(B(23), H2, 1.15); drm(B(23), 4, 1.15); big_choir(S, B(23), bar, H2, 'mMMM', 1.2, b=b, chant=(0, 1, 2, 3))
    line(S, B(23), 1, eighths(up(HOME, 2)), [(choir, 0, 0.14, 0.0), (horn, -12, 0.22, -0.2), (brass, 0, 0.16, 0.2),
                                             (menchoir, -12, 0.16, 0.05), (strings, 12, 0.1, 0.3)], 0.03)
    seq(S, [(m + 12 if m else None, d) for m, d in eighths(up(HOME, 2))], 1, B(23), lambda m, d: bell(m, 1.0, vol=T(0.05)), pan=-0.4)
    J = [47, 45, 47, 42]
    pat(B(27), J, 1.15); drm(B(27), 4, 1.15); big_choir(S, B(27), bar, J, 'mMmm', 1.1, b=b, chant=(0, 1, 2, 3))
    ln(B(27), up(JIG, 2), [(brass, 0, 0.22, -0.15), (horn, 12, 0.14, 0.2), (strings, 12, 0.1, 0.25)])
    # 31-32: back in A minor: the fanfare's first notes hammered; the swell back to the top
    Dq = [45, 45]
    pat(B(31), Dq, 1.15); drm(B(31), 1, 1.15); voices(S, B(31), bar, [r - 12 for r in Dq], 1.2)
    call(S, B(31), e, HOME[:4], 1.1)
    swell(S, B(32), b, 4, 45)
    talk(S, B(1), b, PARL_TALK + PARL_TALK)                           # eight exchanges of four bars: 32 bars
    tension(S, t0, b, BARS, 4, (81, 82))
    finish(S, 'Boss_Parl', t0, END, drive=7.0, gain=0.8, talk_gain=0.64)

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
    b = 60 / 176; bar = 3 * b; J0 = 2; INTRO = J0 + 8; BARS = 48
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0: drive(S, t, b, roots, WRIFF, WACC, vol)
    drm = lambda t, bars, vol=1.0: boss_drums(S, t, b, bars, beats=3, vol=vol, kicks=(0, 2), snares=(1, 2))
    CH = (0, 1, 2, 2.5)                                              # the men's chant, in three
    def bells(t, ph, vol=0.05):
        seq(S, ph, b, t, lambda m, d: bell(m + 12, max(d * 0.5, 0.4), vol=T(vol)), pan=0.45)
    # the jingle (two bars of three): a hit, E and F together; the waltz alone; her lament's first notes
    jingle_hit(S, (40, 41, 52), (52, 53))
    pat(bar, [52], 0.7); call(S, bar, b, [(83, 1), (79, .5), (76, .5), (79, 1)], 0.8)
    # the build (eight bars): the waltz low in the dark, the well's bells, F pressing on E, swelling
    R0 = J0 * bar
    rise(S, R0, b, [52, 52, 53, 52, 52, 53, 52, 53], 3, pat)
    bells(R0 + bar, [(83, 1), (79, .5), (76, .5), (79, 1)], 0.04); bells(R0 + 4 * bar, [(84, 1), (83, .5), (81, .5), (79, 1)], 0.05)
    talk(S, R0, b, DAUGHTER_TALK[3:])
    # 1-16: the explosion: her lament sung out broad by the full choir and brass
    boom(S, B(1), 52)
    A = [52] * 4 + [60] * 4 + [59] * 4 + [52] * 4
    pat(B(1), A, 1.05); drm(B(1), 16, 1.05); big_choir(S, B(1), bar, A, 'mmmmMMMMMMMMmmmm', b=b, chant=CH)
    anthem(S, B(1), b, broad(FE + FE2))
    if fight(): S.add(B(9), cymbal(0.1, 2), pan=-0.3)
    # 17-24: Tou's minuet on low brass and men's voices, the bells chiming it back
    Bq = [52, 54, 60, 59, 52, 55, 62, 52]
    pat(B(17), Bq, 1.05); drm(B(17), 8, 1.05); voices(S, B(17), bar, [r - 12 for r in Bq], 1.2)
    big_choir(S, B(17), bar, Bq, 'mMMMmMMm', 0.7)
    line(S, B(17), b, TOU1 + TOU2, [(brass, -12, 0.22, -0.15), (menchoir, -12, 0.16, 0.15)])
    bells(B(18), TOU1)
    # 25-28: the drop: the waltz in the dark again, F rising against E, building
    rise(S, B(25), b, [52, 53, 52, 53], 3, pat)
    # 29-44: the climax: her lament a semitone up, in F minor, broad and huge, bells ringing it
    boom(S, B(29), 53, 1.1)
    C = [r + 1 for r in A]
    pat(B(29), C, 1.15); drm(B(29), 16, 1.15); big_choir(S, B(29), bar, C, 'mmmmMMMMMMMMmmmm', 1.2, b=b, chant=CH)
    anthem(S, B(29), b, up(broad(FE + FE2), 1), 1.1)
    bells(B(29), up(broad(FE + FE2), 1), 0.045)
    if fight(): S.add(B(37), cymbal(0.12, 2.5), pan=0.3)
    # 45-48: back in E minor: E against F hammered; her lament's first notes called; the swell back to the top
    Dq = [52, 53, 52, 53]
    pat(B(45), Dq, 1.15); drm(B(45), 2, 1.15); voices(S, B(45), bar, [r - 12 for r in Dq], 1.2)
    call(S, B(45), b, [(83, 1), (79, .5), (76, .5), (79, 1), (84, 2), (83, 1)], 1.1)
    swell(S, B(47), b, 6, 52)
    talk(S, B(1), b, DAUGHTER_TALK + DAUGHTER_TALK + DAUGHTER_TALK[:1])   # nine exchanges: 144 beats
    tension(S, t0, b, BARS, 3, (88, 89))
    finish(S, 'Boss_Daughter_Wells', t0, END, drive=7.0, gain=0.81, talk_gain=0.66)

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
    b = 60 / 168; bar = 4 * b; J0 = 3; INTRO = J0 + 8; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0, riff=LRIFF: drive(S, t, b, roots, riff, LACC, vol)
    drm = lambda t, bars, vol=1.0: boss_drums(S, t, b, bars, vol=vol, kicks=(0, 1, 2, 2.5, 3), snares=(1, 3))
    tm = lambda ph: [({81: 80, 86: 85}.get(m, m), d) for m, d in ph]  # her temper: F minor
    BROAD = broad(LF1 + LF2)                                         # her theme, broad: 8 bars
    def organ_chord(t, r, minor=True, dur=None, vol=1.0):            # her chord: organ and choir, root, fifth and third
        dur = dur or bar * 0.98
        for m in (r, r + 7, r + (3 if minor else 4) + 12): S.add(t, organ(m, dur, vol=T(0.03 * vol)), pan=-0.2)
    def tomsroll(t, bars, vol=1.0):                                  # the forest's toms, under the drums
        if TALK: return
        for k in range(bars):
            for j, kind, v in ((3, 'tom', 0.12), (6, 'tomhi', 0.12), (10, 'tomhi', 0.1), (14, 'tom', 0.12)):
                S.add(t + k * bar + j * b / 4, drum(kind, v * vol), pan=(-0.3 if kind == 'tom' else 0.3))
    # the jingle (three bars): a huge snort and her chord; the sprout in her temper; the stomp starting
    jingle_hit(S, (41, 48, 53), (53, 56))
    if fight(): snort(S, 0.05, 0.3)
    organ_chord(0, 53, dur=2 * bar)
    call(S, bar, b, SPROUT + [(None, .5)] + SPROUT, 1.0)
    pat(bar, [53, 53], 0.7)
    # the build (eight bars): her stomp low in the dark, her organ chord, snorts in the trees, swelling
    R0 = J0 * bar
    rise(S, R0, b, [53, 53, 54, 53, 53, 53, 54, 53], 4, pat)
    for k in (0, 4): organ_chord(R0 + k * bar, 53, dur=4 * bar * 0.98, vol=0.8)
    if fight(): snort(S, R0 + 2 * bar, 0.14, -0.5); snort(S, R0 + 5 * bar + 2 * b, 0.18, 0.5)
    call(S, R0 + 6 * bar, b, SPROUT, 0.8)
    talk(S, R0, b, LADY_TALK[2:])
    # 1-8: the explosion: Falmi's theme in her temper, sung out broad by the full choir, organ and brass
    boom(S, B(1), 53)
    A = [53, 53, 58, 58, 61, 60, 53, 53]
    pat(B(1), A, 1.05); drm(B(1), 8, 1.05); tomsroll(B(1), 8); big_choir(S, B(1), bar, A, 'mmmmMMmm', b=b)
    for k, r in enumerate(A): organ_chord(B(1 + k), r, minor=r in (53, 58))
    anthem(S, B(1), b, tm(BROAD))
    # 9-16: her temper at full speed on horns and men's voices, the organ cracking, snorts
    A2 = [53, 58, 61, 53, 53, 58, 60, 53]
    pat(B(9), A2, 1.05); drm(B(9), 8, 1.05); tomsroll(B(9), 8); voices(S, B(9), bar, [r - 12 for r in A2], 1.2)
    big_choir(S, B(9), bar, A2, 'mmMmmmMm', 0.7, b=b)
    for k, r in enumerate(A2): organ_chord(B(9 + k), r, minor=r in (53, 58))
    line(S, B(9), b, tm(THEME), [(horn, 0, 0.24, -0.15), (brass, -12, 0.16, 0.15), (menchoir, -12, 0.12, 0.0)])
    if fight():
        for k in (10, 12, 14, 16): snort(S, B(k) + 3 * b, 0.1, (-0.5, 0.5)[k // 2 % 2])
    # 17-20: the drop: the stomp in the dark again, the sprout climbing, building
    rise(S, B(17), b, [53, 53, 54, 55], 4, pat)
    for k, r in zip((18, 19), (0, 2)): call(S, B(k) + 2 * b, b, up(SPROUT, r), 0.9)
    # 21-28: the climax: her ancient self: the theme broad in G major on full choir, organ, brass and bells
    boom(S, B(21), 55, 1.1)
    J = [55, 55, 60, 60, 62, 62, 55, 55]
    pat(B(21), J, 1.15, riff=LJRIFF); drm(B(21), 8, 1.15); tomsroll(B(21), 8, 1.15); big_choir(S, B(21), bar, J, 'MMMMMMMM', 1.2, b=b)
    for k, r in enumerate(J): organ_chord(B(21 + k), r, minor=False, vol=1.3)
    anthem(S, B(21), b, up(BROAD, 2), 1.1)
    seq(S, [(m + 12 if m else None, d) for m, d in up(BROAD, 2)], b, B(21), lambda m, d: bell(m, 1.0, vol=T(0.05)), pan=-0.4)
    if fight(): S.add(B(25), cymbal(0.12, 2.5), pan=-0.3)
    # 29-32: G minor: her temper hammered, the sprout stabbed; a snort; the swell back to the top
    G = [55, 55, 56, 55]
    pat(B(29), G, 1.15); drm(B(29), 3, 1.15); tomsroll(B(29), 3, 1.15); voices(S, B(29), bar, [r - 12 for r in G], 1.2)
    for k, r in enumerate(G): organ_chord(B(29 + k), r, minor=True)
    for k, r in zip((29, 30, 31), (2, 4, 5)): call(S, B(k) + 2 * b, b, up(SPROUT, r), 1.1)
    if fight(): snort(S, B(32), 0.18)
    swell(S, B(32), b, 4, 53)
    talk(S, B(1), b, LADY_TALK + LADY_TALK)
    tension(S, t0, b, BARS, 4, (84, 85))
    finish(S, 'Boss_Lady_Woods', t0, END, drive=7.0, gain=0.88, talk_gain=0.71)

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
    b = 60 / 156; bar = 4 * b; J0 = 2; INTRO = J0 + 4; BARS = 32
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
                for j in range(8): S.add(at + j * b / 2, drum('kick', (0.26 if j % 4 == 0 else 0.15) * vol))
            S.add(at, timpani(36, 0.16 * vol)); S.add(at, drum('taiko', 0.14 * vol), pan=-0.15)
            if k % 4 == 0: S.add(at, cymbal(0.08 * vol, 1.5), pan=0.3)
    # the jingle (two bars): a drilled snare roll; brass clusters, then the hit
    if fight():
        for i in range(16): S.add(i * b / 4, drum('snare', 0.06 + i * 0.018), pan=0.15)
        for tt, ivs in ((0, (0, 7)), (1, (0, 1)), (1.5, (0, 7, 12))):
            for iv in ivs: S.add((4 + tt * 2) * b, brass(60 + iv, b * 0.9 if tt < 1.5 else 2 * b, vol=0.14))
        S.add(7 * b, timpani(36, 0.4)); S.add(7 * b, cymbal(0.1), pan=-0.2)
    pat(bar + 2 * b, [48], 0.7)
    # the build (four bars): the drill pattern low in the dark, a cold call, swelling
    R0 = J0 * bar
    rise(S, R0, b, [48, 48, 49, 48], 4, pat)
    call(S, R0 + bar, b, FCALL, 0.7)
    talk(S, R0, b, SEA_TALK[3:])
    # 1-8: the explosion: the Seafarer fanfare sung out broad by the full choir and brass over the drill
    boom(S, B(1), 48)
    A = [48, 48, 44, 44, 46, 46, 48, 48]
    pat(B(1), A, 1.05); drill(B(1), 8, 1.05); big_choir(S, B(1), bar, A, 'mmMMMMmm', b=b)
    anthem(S, B(1), b, broad(FANFARE))
    # 9-16: the drill and the pattern; the fanfare's runs on a piccolo; its first notes as cold calls
    C = [48, 48, 44, 44, 46, 46, 43, 43]
    pat(B(9), C); drill(B(9), 8); voices(S, B(9), bar, [r - 12 for r in C], 1.1)
    big_choir(S, B(9), bar, C, 'mmMMMMMM', 0.6)
    seq(S, RUNS + RUNS, b, B(9), lambda m, d: flute(m + 12, d * 0.9, vol=T(0.08)), pan=0.35)
    call(S, B(12), b, FCALL); call(S, B(16), b, FCALL, 1.1)
    # 17-20: the drop: the drill alone in the dark, building
    rise(S, B(17), b, [48, 48, 49, 51], 4, pat)
    call(S, B(18), b, up(FCALL, 5), 0.9)
    # 21-28: the climax: the fanfare a fourth up, broad and huge, bells ringing it
    boom(S, B(21), 53, 1.1)
    D = [r + 5 for r in A]
    pat(B(21), D, 1.15); drill(B(21), 8, 1.15); big_choir(S, B(21), bar, D, 'mmMMMMmm', 1.2, b=b)
    anthem(S, B(21), b, up(broad(FANFARE), 5), 1.1)
    seq(S, [(m + 12 if m else None, d) for m, d in up(broad(FANFARE), 5)], b, B(21), lambda m, d: bell(m, 1.0, vol=T(0.05)), pan=-0.4)
    # 29-32: back in C: the fanfare at full speed on low brass and men's voices, hammered; the swell back to the top
    Dq = [48, 44, 46, 48]
    pat(B(29), Dq, 1.15); drill(B(29), 3, 1.15); voices(S, B(29), bar, [r - 12 for r in Dq], 1.2)
    line(S, B(29), b, FANFARE[:17], [(brass, -12, 0.22, -0.15), (menchoir, -12, 0.16, 0.15)])
    swell(S, B(32), b, 4, 48)
    talk(S, B(1), b, SEA_TALK + SEA_TALK)
    finish(S, 'Battle_Seafarers', t0, END, drive=7.0, gain=0.98, talk_gain=0.7)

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
    b = 60 / 172; bar = 4 * b; J0 = 3; INTRO = J0 + 8; BARS = 40
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0: drive(S, t, b, [r - 12 for r in roots], MRIFF2, MACC2, vol)
    def drm(t, bars, vol=1.0, drill=False):                         # double-kick sixteenths; snare and organ on two and four
        boss_drums(S, t, b, bars, vol=vol, kicks=(0, 0.25, 1, 1.25, 2, 2.25, 3, 3.25), snares=(1, 3))
        if TALK: return
        for k in range(bars):
            if drill:
                for j in range(16): S.add(t + k * bar + j * b / 4, drum('snare', (0.1 if j % 2 == 0 else 0.05) * vol), pan=0.15)
    def chords(t, roots, vol=1.0, shift=0):                         # organ chords cracking on two and four
        for k, r in enumerate(roots):
            for j in (1, 3):
                for m in MCH[r]: S.add(t + k * bar + j * b, organ(m + shift, b * 0.45, vol=T(0.035 * vol)), pan=(-0.3, 0.3)[j // 2])
    def toll(t, m=72, vol=0.06):                                    # a bell tolling
        S.add(t, bell(m, 2.0, vol=T(vol)), pan=-0.3); S.add(t, bell(m + 6, 1.6, vol=T(vol * 0.4)), pan=0.3)
    def fire(t, beats=4, vol=0.1):                                  # the forests burning: a roar swelling
        n = int(beats * b * SR); x = lowpass(np.random.uniform(-1, 1, n), 1200)
        tt = np.arange(n) / SR; crackle = (np.random.uniform(0, 1, n) > 0.997) * np.random.uniform(-1, 1, n) * 3
        S.add(t, (x * 2 + crackle) * np.sin(np.pi * tt / tt[-1]) ** 2 * vol * (0.4 if TALK else 1), pan=0.2)
    HALF = broad(MTHEME[:9])                                          # the first half of her theme, broad: 8 bars
    # the jingle (three bars): the bell tolling twice over an organ drone; the tritone slashed on the brass
    for k in range(2): toll(k * 1.5 * b, 60, 0.12)
    S.add(0, organ(36, 2 * bar, vol=T(0.08))); S.add(0, organ(42, 2 * bar, vol=T(0.05)))
    if fight():
        S.add(bar, drum('taiko', 0.6)); S.add(bar, timpani(36, 0.4)); S.add(bar, cymbal(0.09, 2.5), pan=0.2)
        for m in (48, 54, 60): S.add(bar, brass(m, 1.6, vol=0.12), pan=-0.1)
    call(S, bar, b, TRI + TRI, 1.1)
    pat(2 * bar, [60], 0.7)
    # the build (eight bars): her pattern low in the dark, the organ drone, the bell tolling, her army's call; swelling
    R0 = J0 * bar
    rise(S, R0, b, [60, 60, 61, 60, 60, 60, 61, 60], 4, pat)
    S.add(R0, organ(36, 8 * bar, vol=T(0.05))); S.add(R0, organ(42, 8 * bar, vol=T(0.03)))
    for k in (0, 2, 4, 6): toll(R0 + k * bar, 60, 0.07)
    call(S, R0 + 3 * bar, b, TRI, 0.7); call(S, R0 + 5 * bar, b, FCALL, 0.7)
    talk(S, R0, b, MENESWA_TALK[2:])
    # 1-8: the explosion: her theme sung out broad by the full choir, organ and brass
    boom(S, B(1), 60)
    A = [60, 60, 61, 61, 60, 60, 61, 61]
    pat(B(1), A, 1.05); drm(B(1), 8, 1.05); chords(B(1), A); big_choir(S, B(1), bar, A, 'mmMMmmMM', b=b)
    anthem(S, B(1), b, HALF)
    for k in (1, 5): toll(B(k) + 0.5 * b)
    # 9-16: her army's drill: the Seafarer fanfare on low brass and men's voices over the drilled snare
    Bq = [60, 56, 58, 60, 65, 61, 63, 55]
    pat(B(9), Bq, 1.05); drm(B(9), 8, 1.05, drill=True); voices(S, B(9), bar, [r - 24 for r in Bq], 1.2)
    big_choir(S, B(9), bar, Bq, 'mMMmmMMM', 0.7)
    line(S, B(9), b, FANFARE + FANFARE, [(brass, -12, 0.22, -0.15), (menchoir, -12, 0.16, 0.15)])
    call(S, B(12) + 2 * b, b, TRI, 1.0); call(S, B(16) + 2 * b, b, TRI, 1.1)
    # 17-24: her theme at full speed high on the choir, strings shivering above, the bells on its tritones
    pat(B(17), MROOTS, 1.05); drm(B(17), 8, 1.05); chords(B(17), MROOTS, 1.2); big_choir(S, B(17), bar, MROOTS, 'mMmMMMMm', 0.8, b=b)
    line(S, B(17), b, MTHEME, [(choir, 0, 0.1, 0.0), (strings, 12, 0.08, 0.3), (brass, 0, 0.14, -0.2)])
    seq(S, [(m + 12 if m in (78, 71, 80) else None, d) for m, d in MTHEME], b, B(17), lambda m, d: bell(m, 1.2, vol=T(0.06)), pan=-0.4)
    tremble(S, B(21), b, 4, notes=(84, 85))
    # 25-28: the drop: her army's fanfare called in the dark, her tritone answering; the bells; building
    rise(S, B(25), b, [60, 60, 61, 61], 4, pat)
    for k in (25, 26):
        call(S, B(k), b, FCALL, 0.7); call(S, B(k) + 2 * b, b, up(TRI, 1), 1.0); toll(B(k), 61, 0.06)
    # 29-36: the climax: her theme a step up in C-sharp minor, broad and huge; the bells
    boom(S, B(29), 61, 1.1)
    U = [61, 61, 62, 62, 61, 61, 62, 62]
    pat(B(29), U, 1.15); drm(B(29), 8, 1.15); chords(B(29), A, 1.2, shift=1); big_choir(S, B(29), bar, U, 'mmMMmmMM', 1.2, b=b)
    anthem(S, B(29), b, up(HALF, 1), 1.1)
    for k in (29, 31, 33, 35): toll(B(k), 73, 0.07)
    # 37-40: back in C minor: the tritone hammered, the bell tolling; the swell back to the top
    Dq = [60, 60, 61, 60]
    pat(B(37), Dq, 1.15); drm(B(37), 3, 1.15); chords(B(37), Dq, 1.2); voices(S, B(37), bar, [r - 24 for r in Dq], 1.2)
    for k in (37, 38, 39): call(S, B(k), b, TRI + TRI, 1.1 + 0.05 * (k - 37)); toll(B(k))
    swell(S, B(40), b, 4, 60)
    talk(S, B(1), b, MENESWA_TALK + MENESWA_TALK + MENESWA_TALK[:2])   # ten exchanges: 40 bars
    tension(S, t0, b, BARS, 4, (84, 90))
    finish(S, 'Boss_Meneswa', t0, END, drive=7.0, gain=0.88, talk_gain=0.74)

# ------------------------------------------------------------------ Meneswa unmasked (her second phase)
MRIFF3 = (0, 0, 6, 0, 1, 6, 0, 7)                                    # C C Gb C Db Gb C G: the tritone, then Thenmy's fifth spat out
MACC3 = (1, 0, 0, 1, 0, 0, 1, 0)                                     # in threes: 3-3-2
DFAN = [({67: 66, 79: 78}.get(m, m), d) for m, d in FANFARE]          # the Seafarer fanfare, its fifths cut to tritones
RAIN = [87, 84, 80, 79, 75, 72, 68, 67]                              # the Dark Lady's eye: rain falling
UNMASKED_TALK = [
    ([(72, 1), (78, 1), (79, 1), (84, 5)], [(54, 1), (48, 1), (54, 2), (48, 4)]),                # C Gb G C?    Gb C Gb C
    ([(84, 1), (79, 1), (75, 1), (72, 1), (79, 4)], [(49, 2), (48, 1), (54, 1), (53, 4)]),       # Thenmy's fifth  Db C Gb F
    ([(75, 1), (77, 1), (79, 1), (80, 5)], [(54, 2), (54, 2), (48, 4)]),                         # Eb F G Ab?   Gb Gb C
    ([(80, 1), (79, 1), (75, 1), (72, 1), (72, 4)], [(48, 1), (54, 1), (48, 2), (47, 4)]),       # Ab G Eb C C  C Gb C B
]

def meneswa2():
    np.random.seed(3107)
    b = 60 / 184; bar = 4 * b; INTRO = 2; BARS = 40
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    pat = lambda t, roots, vol=1.0: drive(S, t, b, [r - 12 for r in roots], MRIFF3, MACC3, vol)
    def drm(t, bars, vol=1.0, drill=False, half=False):
        vol *= 0.78                                                  # the drums a touch under the rest: this one is all voices
        if half: boss_drums(S, t, b, bars, vol=vol, kicks=(0, 2.5), snares=(2,))
        else: boss_drums(S, t, b, bars, vol=vol, kicks=(0, 0.25, 1, 1.25, 2, 2.25, 3, 3.25), snares=(1, 3))
        if TALK or not drill: return
        for k in range(bars):
            for j in range(16): S.add(t + k * bar + j * b / 4, drum('snare', (0.1 if j % 2 == 0 else 0.05) * vol), pan=0.15)
    def chords(t, roots, vol=1.0, shift=0):                         # organ chords cracking on two and four
        for k, r in enumerate(roots):
            for j in (1, 3):
                for m in MCH[r]: S.add(t + k * bar + j * b, organ(m + shift, b * 0.45, vol=T(0.035 * vol)), pan=(-0.3, 0.3)[j // 2])
    def fire(t, beats=4, vol=0.1):                                  # the forests burning: a roar swelling
        n = int(beats * b * SR); x = lowpass(np.random.uniform(-1, 1, n), 1400)
        tt = np.arange(n) / SR; crackle = (np.random.uniform(0, 1, n) > 0.996) * np.random.uniform(-1, 1, n) * 3
        S.add(t, (x * 2 + crackle) * np.sin(np.pi * tt / tt[-1]) ** 2 * vol * (0.3 if TALK else 1), pan=0.2)
    def rain(t, bars, vol=1.0, shift=0):                            # the Dark Lady's eye: cold drops falling, bell and harp
        for j in range(bars * 16):
            m = RAIN[j % 8] + shift; at = t + j * b / 4
            S.add(at, (bell if j % 2 == 0 else harp)(m, 0.5, vol=T(0.035 * vol)), pan=(-0.45, 0.45)[(j // 2) % 2])
    def scream(t, notes=TRI, vol=1.0):                              # her tritone screamed: brass and choir up high
        if not fight(): return
        seq(S, notes, b, t, lambda m, d: brass(m + 12, d * 0.95, vol=0.16 * vol), pan=-0.15)
        seq(S, notes, b, t, lambda m, d: choir(m + 12, d * 0.95 + 0.3, vol=0.1 * vol), pan=0.15)
    # the opening (two bars): no build, she is already burning: a crash, her tritone screamed, the fire roaring up
    boom(S, 0, 60, 1.2); scream(0.02, TRI + TRI)
    fire(bar * 0.5, 6, 0.14); pat(bar, [60], 0.9); roll_in(S, bar + 2 * b, 2, b)
    # 1-8: her theme torn loose: at full speed on brass and choir over the burning pattern, organ cracking, fire
    boom(S, B(1), 60)
    pat(B(1), MROOTS, 1.05); drm(B(1), 8, 1.05); chords(B(1), MROOTS, 1.2); big_choir(S, B(1), bar, MROOTS, 'mMmMMMMm', b=b, chant=(0, 0.75, 1.5, 2, 3))
    line(S, B(1), b, MTHEME, [(brass, 0, 0.22, -0.15), (choir, 0, 0.1, 0.0), (menchoir, -12, 0.14, 0.1), (strings, 12, 0.08, 0.3)])
    fire(B(3), 8, 0.08); fire(B(7), 8, 0.1)
    # 9-16: the dark eye (the Dark Lady, her mother as rain): the drums dropping to half time, cold rain falling,
    #   her theme low on the men's choir and low brass, the high choir cold and still
    Bq = [60, 60, 56, 56, 61, 61, 55, 55]
    pat(B(9), Bq, 0.95); drm(B(9), 8, 0.95, half=True); rain(B(9), 8)
    big_choir(S, B(9), bar, Bq, 'mmMMMMMM', 0.9)
    line(S, B(9), b, MTHEME, [(menchoir, -12, 0.2, 0.1), (brass, -12, 0.16, -0.15), (strings, 0, 0.06, 0.3)])
    # 17-24: the red eye (the Red Lady, her mother as fire): double time, the fanfare of her own army cut to tritones
    #   and screamed on the brass over the drilled snare, Thenmy's fifth answered every time by her tritone, fire
    C = [60, 56, 58, 60, 65, 61, 63, 55]
    pat(B(17), C, 1.1); drm(B(17), 8, 1.1, drill=True); voices(S, B(17), bar, [r - 24 for r in C], 1.2)
    big_choir(S, B(17), bar, C, 'mMMmmMMM', 0.8, b=b, chant=(0, 0.75, 1.5, 2, 3))
    line(S, B(17), b, DFAN + DFAN, [(brass, 0, 0.22, -0.15), (menchoir, -12, 0.16, 0.15), (horn, -12, 0.12, 0.3)])
    for k in (20, 24): call(S, B(k) + 2 * b, b, FIFTH, 0.7, 12); scream(B(k) + 3 * b, [(72, .25), (78, .75)], 0.9)
    fire(B(17), 16, 0.1); fire(B(21), 16, 0.12)
    # 25-28: the drop: only the fire, her heartbeat and the rain; her tritone on the choir alone; building
    rise(S, B(25), b, [60, 60, 61, 62], 4, pat)
    rain(B(25), 2, 0.7); fire(B(25), 16, 0.12)
    if not TALK: seq(S, [(72, 2), (78, 6)], b, B(25), lambda m, d: choir(m, d, vol=0.1), pan=0.0)
    # 29-36: the climax, the biggest of all: her theme broad a whole step up in D minor on the full choir, brass and
    #   bells, rain and fire together, her tritone screamed at the end of every phrase
    boom(S, B(29), 62, 1.2)
    U = [62, 62, 63, 63, 62, 62, 63, 63]
    pat(B(29), U, 1.2); drm(B(29), 8, 1.2); chords(B(29), [60, 60, 61, 61, 60, 60, 61, 61], 1.3, shift=2)
    big_choir(S, B(29), bar, U, 'mmMMmmMM', 1.3, b=b, chant=(0, 0.75, 1.5, 2, 3))
    anthem(S, B(29), b, up(broad(MTHEME[:9]), 2), 1.2)
    seq(S, [(m + 12 if m else None, d) for m, d in up(broad(MTHEME[:9]), 2)], b, B(29), lambda m, d: bell(m, 1.0, vol=T(0.05)), pan=-0.4)
    rain(B(29), 8, 0.6, 2); fire(B(31), 12, 0.1); fire(B(35), 8, 0.12)
    for k in (32, 36): scream(B(k) + 2 * b, [(74, .5), (80, 1.5)])
    if fight(): S.add(B(33), cymbal(0.13, 2.5), pan=0.3)
    # 37-40: C against G flat, hammered: her chord and the tritone's, the fire; the swell back to the top
    Dq = [60, 54, 60, 54]
    pat(B(37), Dq, 1.2); drm(B(37), 3, 1.2); voices(S, B(37), bar, [r - 24 for r in Dq], 1.3)
    big_choir(S, B(37), bar, Dq, 'mmmm', 1.1, b=b, chant=(0, 0.75, 1.5, 2, 3))
    for k in (37, 38, 39): scream(B(k), TRI + TRI, 1.0 + 0.05 * (k - 37))
    fire(B(37), 12, 0.12); swell(S, B(40), b, 4, 60)
    talk(S, B(1), b, UNMASKED_TALK * 2 + UNMASKED_TALK[:2])          # ten exchanges: 40 bars
    tension(S, t0, b, BARS, 4, (84, 90))
    finish(S, 'Boss_Meneswa_Unmasked', t0, END, drive=7.0, gain=0.95, talk_gain=0.65)

ALL = dict(boar=boar, parl=parl, daughter=daughter, lady=lady, seafarers=seafarers, meneswa=meneswa, unmasked=meneswa2)
if __name__ == '__main__':
    for name in (sys.argv[1:] or ALL): ALL[name]()
