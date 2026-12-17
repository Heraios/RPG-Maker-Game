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
#   the grind: low bass in sixteenths churning like mud, E rubbing on F, B flat (the Marsh tune's unease, a tritone
#       away) cutting in at the end of each bar; held low brass and a drone on top; rock drums with tom fills
#   the marsh call: the Marsh tune's first steps, E G A, onto the B flat, on cold brass
#   jingle: a hit with E and B flat on the men's choir; the grind alone; the call
#   1-8 the grind, the drums, the men's choir chanting the Marsh tune low   9-16 darker roots (C, D, B flat); the
#   brass take the tune's B flat phrase, high strings shaking between E and F   17-24 thinner (the kick and the grind,
#   the toms rolling, the tune's last phrase on the choir), building back   25-32 everything, the snare doubled, the
#   whole tune on brass and choir, the call
#   The talk: Yoon asks up the tune; the marsh answers low, sinking onto B flat and E.
#
# The grasslands (Grasslands is G at 80; this is at 160): Battle_Grasslands
#   the motor: straight eighths pounding on G (G G G G G G F F: the island's flat seventh), brass power chords
#       punching on every off-beat, a kick on every beat; dark roots under it (G, E flat, F, D)
#   the herders' call: the Island tune's first notes in the minor, G A B flat D, onto F, on high brass
#   jingle: a hit, G and F together; the motor alone; the call
#   1-8 the motor and the drums, the call   9-16 the Island tune's call and answer, in the minor, brass against
#   strings across the valley   17-24 the off-beat chords drop out: the motor, the kick and the log drums, a choir
#   swelling, building back   25-32 everything: the tune's call low on brass and men's voices, its answer high on
#   strings, the call across it
#   The talk: Yoon asks with the Island tune's own phrases; whatever it is answers low, leaning on F.
#
# The laurel forest (Laurel_Forest is F at 88; this is at 176): Battle_Laurel_Forest
#   the branches: low strings swaying through F minor in eighths (F C F A-flat G-flat F C A-flat: her temper, with a
#       dark flat second), the bass on every beat; tribal drums: toms rolling in sixteenths, kick on one and three
#   her call: Falmi's theme's first notes in the minor (C A-flat F A-flat C), on cold brass
#   jingle: a hit, F and G flat together; the branches alone; the call
#   1-8 the branches and the drums, the call   9-16 darker roots (D flat, B flat, C); her temper (Falmi's theme in the
#   minor) on low brass and men's voices, high strings shaking   17-24 only the toms and the branches; then the
#   Master of Deception's trick: everything jumps a tritone (to B) for two bars, bells playing her theme in the wrong
#   key, a giggle; snapped back, building   25-32 everything: her temper broad on low brass and men's voices
#   33-40 the theme high on strings and brass, the sprout (F A-flat C F) stabbed at the end
#   The talk: Yoon asks up her theme; she answers low, once in the wrong key.
#
# The highlands (Alpine_Forest is F at 66; this is at 132; also Idekeu and Chafakeu): Battle_Highlands
#   the gallop: the bass galloping on F (DUM da-da), the last beat of each bar pulled to the cold B natural (the
#       Lydian note of Alpine_Forest, a tritone away); open fifths held high on voices and strings, nothing warm
#   the wind's call: the Lady of the Wind's falling gust, moved into F, on cold brass
#   jingle: a hit, F and B together; the gallop alone; the call
#   1-8 the gallop and the drums, the call   9-16 the Lady of the Wind's motif on the men's choir and low brass, the
#   strings whipping round like wind   17-24 thinner: the gallop and the kick, the Shepherd's pipe high and cold, the
#   herds' bells; timpani building   25-32 everything: Falmi's theme as the alpine forest plays it, broad on brass
#   and high strings, the call at the end
#   The talk: Yoon asks up the bright Lydian scale; the answer comes low, on the wind's E flat.
#
# The shore (Beach is G at 84; this is at 168): Battle_Shore
#   the oars: the bass rocking between octaves in eighths, swelling through each bar like a wave and breaking on the
#       downbeat, G minor (the beach's G, darkened); low strings surging with it; the crew stamping and clapping on two
#       and four; a wave crashing every other bar
#   the conch call: Dama's conch call in G minor (G D G A B-flat), on cold brass
#   jingle: a wave crashing, a hit; the oars alone; the conch call
#   1-8 the oars and the drums, the conch call   9-16 Mansehare's rowing song (the Island tune in the minor) chanted
#   by the crew, answered on brass   17-24 thinner: the kick and the claps, the waves bigger, the waves' tune (from
#   Beach) low on strings, building back   25-32 everything: the waves' tune high on brass and strings, the crew
#   under it, the conch call stacked in octaves
#   The talk: Yoon asks up the waves' tune; the answer comes low, like the sea.
#
# The sea cliffs (Sea_Cliffs is G and E dorian at 84; this is at 168): Battle_Sea_Cliffs
#   the drop: a two-bar pattern in E minor, accented 3-3-3-3-2-2, each group falling from the octave (dizzy, like
#       looking down); the kick on its accents, the high toms falling with it; waves booming far below every other
#       bar; gusts swelling into the downbeats
#   the rope call: the rope teams' call, high (E F-sharp G B), on cold brass
#   jingle: the Lady's falling gust slashed out, a gust swelling; the drop alone; the rope call
#   1-8 the drop and the drums, the rope call   9-16 the Lady of the Wind's gust on the men's choir and low brass, the
#   strings whipping round   17-24 the rope teams calling high on brass, answered from below by voices, the drums
#   thinner, building back   25-32 everything: the Lady's high cold arc and her sigh on strings and brass
#   The talk: Yoon asks up the wind's scale; the answer comes low, from the bottom of the cliff.
#
# The volcanic desert (Volcanic_Desert is A, the Lady of the Sun's scale, at 56; this is at 112): Battle_Volcanic_Desert
#   the stomp: a heavy off-beat riff in sixteenths (A . . A . . Bb . A . A C# . . Bb .), the kick doubling every hit,
#       the snare landing like a hammer on three; chains clanking on the off-beats; her B flat biting the A
#   her call: the Lady of the Sun's rise (A E A B-flat C-sharp), on cold brass
#   jingle: a hit, a chain dragged; the stomp alone; her call
#   1-8 the stomp, the drums and the chains, her call   9-16 darker roots (G minor, D minor); Tou's minuet rising from
#   under the sand on low strings and men's voices, the heat shimmering high   17-24 the stomp and the chains alone,
#   her glare on a high flute, building back   25-32 everything: the Lady of the Sun's whole theme on low brass and
#   men's voices, then on strings
#   The talk: Yoon asks up her harsh scale; the answer comes low, biting on B flat.
#
# The snowy peak (Snowy_Peak is E dorian at 60; this is at 120): Battle_Snowy_Peak
#   the blizzard: the bass in flat, relentless sixteenths, high strings hissing like snow; the kick on every beat and
#       the snare on every off-beat; glass bells like ice
#   her call: the Lady of the Wind's falling gust, slashed out quickly, on cold brass
#   jingle: the ice cracking, a hit; the blizzard alone; her call
#   1-8 the blizzard and the drums, her call   9-16 the Lady of the Wind's theme on the men's choir and horns
#   17-24 the ice cracks: only the kick and the blizzard, Yoon's theme frozen on the bells, gusts; building back
#   25-32 everything: her high cold arc and her sigh on strings and brass
#   The talk: Yoon asks up her E dorian; the answer comes low, on the bright C sharp.
#
# The crater lake (Crater_Lake is G at 66; this is at 132; the Red Bowl's holy ground): Battle_Crater_Lake
#   the procession: stern chords struck on every beat (men's voices and low brass in bare fifths) over a pedal in
#       eighths, E minor under the lake's G; the bowl's wooden knock on every beat, timpani on one and three
#   the bowl's call: the save jingle's three notes (B A G), on cold brass
#   jingle: the knock, a hit, the bowl ringing; the procession alone; the call
#   1-8 the procession and the drums, the call   9-16 the three notes' reflection (E F-sharp G) rising on brass, the
#   Island tune upside down on strings and bells   17-24 the chords stop: the pedal, the knock and the bowl ringing,
#   the answer sung slowly up high; building back   25-32 everything: the answer and its reflection sung against each
#   other, the three notes struck at the end
#   The talk: Yoon asks with the answer's notes; the answer comes back reflected, low.
# Usage: python3 battle_dread16.py country tubes marsh grass laurel highlands shore cliffs desert peak lake   (TALK=1 and/or FIERCE=1 for the other versions)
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

def rock(S, t, b, bars, vol=1.0, snare=True, fills=True, double=False):
    """Rock drums: kick on one and three (and the and of two), snare on two and four, shaker in sixteenths, a tom
    fill every fourth bar. While talking: the shaker and a soft kick on one and three."""
    bar = 4 * b
    for k in range(bars):
        at = t + k * bar
        for j in range(16): S.add(at + j * b / 4, drum('shaker', (0.1 if j % 2 else 0.05) * vol * (0.6 if TALK else 1)), pan=0.35)
        if TALK:
            S.add(at, drum('kick', 0.12 * vol)); S.add(at + 2 * b, drum('kick', 0.08 * vol)); continue
        for j in ((0, 1.5, 2, 3.5) if not FIERCE else (0, 0.75, 1.5, 2, 2.75, 3.5)): S.add(at + j * b, drum('kick', 0.24 * vol))
        if snare:
            for j in (1, 3): S.add(at + j * b, drum('snare', 0.36 * vol), pan=0.12)
            if double or FIERCE:
                for j in (1.75, 3.25): S.add(at + j * b, drum('snare', 0.12 * vol), pan=0.12)
        if k % 2 == 0: S.add(at, drum('taiko', 0.18 * vol), pan=-0.15)
        if fills and k % 4 == 3:
            for i, kind in enumerate(('tomhi', 'tomhi', 'tom', 'tom', 'tomhi', 'tom', 'tom', 'tom')):
                S.add(at + 2 * b + i * b / 4, drum(kind, (0.18 + 0.02 * i) * vol), pan=(-0.3, 0.3)[i % 2])

GRIND = (0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 6, 1, 0)            # sixteenths: E E F E ... E Bb F E

def marsh():
    np.random.seed(2503)
    b = 60 / 140; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    def grind(t, roots, vol=1.0, brass_too=True):                   # the churning bass, held low brass and a drone
        bv = 0.75 if TALK else 1.0
        for k, r in enumerate(roots):
            at = t + k * bar
            for i, iv in enumerate(GRIND):
                a = 1.0 if i % 4 == 0 else 0.6
                S.add(at + i * b / 4, pluckbass(r - 12 + iv, b / 4 * 0.85, vol=0.085 * vol * a * bv))
                if FIERCE and i % 2 == 0: S.add(at + i * b / 4, stab(r + 12 + iv, b / 4 * 0.7, vol=0.04 * vol * a), pan=(-0.3, 0.3)[i % 4 == 0])
            S.add(at, strings(r, bar * 0.99, vol=0.03 * vol * (0.6 if TALK else 1)), pan=-0.2)
            S.add(at, strings(r + 12, bar * 0.99, vol=0.03 * vol * (0.6 if TALK else 1)), pan=0.2)
            if brass_too and not TALK:
                S.add(at, brass(r, bar * 0.9, vol=0.08 * vol), pan=-0.1); S.add(at, brass(r + 7, bar * 0.9, vol=0.05 * vol), pan=0.1)
                S.add(at + 3.5 * b, stab(r + 6 + 12, b * 0.4, vol=0.07 * vol), pan=0.25)       # the B flat, stabbed
    chant = lambda t, notes, vol=1.0: line(S, t, b, notes, [(menchoir, -12, 0.2 * vol, -0.1), (menchoir, 0, 0.08 * vol, 0.2)], talk_vol=0)
    # the jingle (two bars): a hit, E and B flat on the choir; the grind alone; the call
    if fight():
        S.add(0, drum('taiko', 0.6)); S.add(0, timpani(40, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        for m in (40, 46): S.add(0, brass(m, 1.4, vol=0.12), pan=-0.1)
        for m in (52, 58): S.add(0, menchoir(m, 2.0, vol=0.07))
        for j in range(16): S.add(bar + 2 * b + j * b / 8, drum('snare', 0.04 + 0.3 * (j / 15) ** 1.5), pan=0.12)
    grind(bar, [52], 0.9, brass_too=False)
    call(S, bar, b, MCALL, 0.9)
    # 1-8: the grind and the drums; the men's choir chants the tune low; the call
    A = [52, 52, 52, 52, 48, 48, 52, 52]
    grind(B(1), A); rock(S, B(1), b, 8); voices(S, B(1), bar, [r - 12 for r in A], 0.8)
    chant(B(1), M1); call(S, B(4) + 2 * b, b, MCALL); call(S, B(8) + 2 * b, b, MCALL, 1.1)
    # 9-16: darker roots; the brass take the B flat phrase; high strings shaking between E and F
    Bq = [52, 52, 48, 48, 50, 50, 46, 46]
    grind(B(9), Bq); rock(S, B(9), b, 8); voices(S, B(9), bar, [r - 12 for r in Bq], 1.0)
    line(S, B(9), b, M2, [(brass, 0, 0.18, -0.15), (horn, -12, 0.12, 0.2)])
    line(S, B(13), b, M2, [(brass, 12, 0.14, -0.15), (strings, 12, 0.07, 0.25)])
    tremble(S, B(13), b, 4, notes=(88, 89))
    if fight(): S.add(B(9), cymbal(0.08, 2), pan=-0.3); S.add(B(13), cymbal(0.08, 2), pan=0.3)
    # 17-24: thinner: the kick and the grind, the toms rolling, the tune's last phrase on the choir; building back
    C = [52, 52, 50, 50, 48, 48, 46, 47]
    grind(B(17), C, 0.9, brass_too=False); rock(S, B(17), b, 4, 0.8, snare=False); rock(S, B(21), b, 4, 0.9, snare=False)
    if fight():
        for k in range(4, 8):
            for j in range(8): S.add(B(17 + k) + j * b / 2, drum('tom' if j % 2 else 'tomhi', 0.08 + 0.03 * k), pan=(-0.3, 0.3)[j % 2])
        for j in range(16): S.add(B(24) + j * b / 4, drum('snare', 0.06 + 0.3 * j / 15), pan=0.12)
    chant(B(17), [(62, 1), (64, 1), (67, 1), (69, 1), (71, 1.5), (69, .5), (67, 2)] + [(64, 1), (62, 1), (59, 1), (62, 1), (64, 4)], 1.1)
    chant(B(21), [(62, 1), (64, 1), (67, 1), (69, 1), (71, 1.5), (69, .5), (67, 2)] + [(64, 1), (62, 1), (59, 1), (62, 1), (64, 4)], 1.2)
    # 25-32: everything, the snare doubled: the whole tune on brass and choir; the call
    Dq = [52, 48, 52, 48, 50, 52, 46, 52]
    grind(B(25), Dq, 1.1); rock(S, B(25), b, 8, 1.1, double=True); voices(S, B(25), bar, [r - 12 for r in Dq], 1.2)
    line(S, B(25), b, M1 + M2, [(brass, 0, 0.2, -0.15), (menchoir, -12, 0.14, 0.15), (strings, 12, 0.06, 0.3)])
    if fight(): S.add(B(25), cymbal(0.1, 2.5), pan=0.3)
    call(S, B(29) + 2 * b, b, MCALL, 1.1); call(S, B(31), b, MCALL, 1.2)
    talk(S, B(1), b, MARSH_TALK + MARSH_TALK)
    finish(S, 'Battle_Salt_Marsh', t0, END, drive=4.6, gain=0.8, talk_gain=0.65, fierce_gain=1.04)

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

GCALL_M = [(67, .5), (69, .5), (70, .5), (74, .5), (77, 2)]           # G A Bb D ... F: the call in the minor
minor_g = lambda ph: [(70 if m == 71 else 82 if m == 83 else 75 if m == 76 else m, d) for m, d in ph]   # B, E to B flat, E flat

def grass():
    np.random.seed(2504)
    b = 60 / 160; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    MOTOR = (0, 0, 0, 0, 0, 0, -2, -2)                              # G G G G G G F F
    def motor(t, roots, vol=1.0, punch=True):
        e = b / 2; bv = 0.75 if TALK else 1.0
        for k, r in enumerate(roots):
            at = t + k * bar
            for i, iv in enumerate(MOTOR):
                a = 1.0 if i % 2 == 0 else 0.7
                S.add(at + i * e, pluckbass(r - 12 + iv, e * 0.8, vol=0.09 * vol * a * bv))
                if i % 2 == 0 and not TALK: S.add(at + i * e, stab(r + iv, e * 0.5, vol=0.05 * vol), pan=-0.25)
                if punch and i % 2 == 1:                                # the off-beat power chords
                    v = 0.1 * vol * (0.35 if TALK else 1)
                    for m, p in ((r + 12, -0.2), (r + 19, 0.2)): S.add(at + i * e, stab(m, e * 0.55, vol=v), pan=p)
                    if not TALK: S.add(at + i * e, brass(r + 12, e * 0.5, vol=0.07 * vol), pan=0.1)
                    if FIERCE and not TALK: S.add(at + i * e, stab(r + 24, e * 0.5, vol=0.05 * vol), pan=0.35)
    def drive4(t, bars, vol=1.0, snare=True):                       # a kick on every beat, snare on two and four
        for k in range(bars):
            at = t + k * bar
            for j in range(8): S.add(at + j * b / 2, drum('shaker', (0.1 if j % 2 else 0.06) * vol * (0.6 if TALK else 1)), pan=0.35)
            if TALK:
                S.add(at, drum('kick', 0.12 * vol)); S.add(at + 2 * b, drum('kick', 0.08 * vol)); continue
            for j in range(4): S.add(at + j * b, drum('kick', 0.24 * vol))
            if FIERCE:
                for j in (1.5, 3.5): S.add(at + j * b, drum('kick', 0.16 * vol))
            if snare:
                for j in (1, 3): S.add(at + j * b, drum('snare', 0.36 * vol), pan=0.12)
            if k % 2 == 0: S.add(at, drum('taiko', (0.22 if FIERCE else 0.16) * vol), pan=-0.15)
            if k % 4 == 3:
                for i in range(8): S.add(at + 2 * b + i * b / 4, drum('tomhi' if i < 4 else 'tom', (0.16 + 0.02 * i) * vol), pan=(-0.3, 0.3)[i % 2])
    def logs(t, bars, vol=1.0):                                     # the island's own drums, 3-3-2
        for k in range(bars):
            for j, kind in ((0, 'tom'), (1.5, 'log'), (3, 'tomhi')): S.add(t + k * bar + j * b, drum(kind, 0.2 * vol * (0.6 if TALK else 1)), pan=0.35)
    # the jingle (two bars): a hit, G and F together; the motor alone; the call
    if fight():
        S.add(0, drum('taiko', 0.6)); S.add(0, timpani(43, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        for m in (43, 41, 55): S.add(0, brass(m, 1.4, vol=0.12), pan=-0.1)
        for m in (55, 53): S.add(0, menchoir(m, 2.0, vol=0.07))
        for j in range(16): S.add(bar + 2 * b + j * b / 8, drum('snare', 0.04 + 0.3 * (j / 15) ** 1.5), pan=0.12)
    motor(bar, [55], 0.9, punch=False)
    call(S, bar, b, GCALL_M, 0.9)
    # 1-8: the motor and the drums; the call
    A = [55, 55, 55, 55, 51, 51, 53, 53]
    motor(B(1), A); drive4(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A])
    call(S, B(4) + b, b, GCALL_M); call(S, B(8) + b, b, GCALL_M, 1.1)
    # 9-16: the Island tune's call and answer in the minor, brass against strings across the valley
    Bq = [55, 55, 51, 51, 53, 53, 50, 50]
    motor(B(9), Bq); drive4(B(9), 8); voices(S, B(9), bar, [r - 12 for r in Bq], 1.1)
    for k, (ph, side) in enumerate(((CALL1, -1), (ANS1, 1), (CALL2, -1), (ANS2, 1))):
        if side < 0: line(S, B(9 + 2 * k), b, minor_g(ph), [(brass, 0, 0.2, -0.4), (horn, -12, 0.12, -0.3)], talk_vol=0)
        else: line(S, B(9 + 2 * k), b, minor_g(ph), [(strings, 12, 0.1, 0.4), (choir, 0, 0.06, 0.3)], talk_vol=0.03)
    if fight(): S.add(B(9), cymbal(0.08, 2), pan=-0.3); S.add(B(13), cymbal(0.08, 2), pan=0.3)
    # 17-24: the off-beat chords drop out: the motor, the kick and the log drums, a choir swelling; building back
    C = [55, 55, 51, 51, 53, 53, 50, 50]
    motor(B(17), C, 0.9, punch=False); drive4(B(17), 4, 0.8, snare=False); drive4(B(21), 4, 0.9, snare=False); logs(B(17), 8)
    for k in (17, 19, 21, 23):
        for m in (55, 62): S.add(B(k), menchoir(m + (k - 17) // 2, 2 * bar * 0.98, vol=0.05 + 0.01 * (k - 17) / 2), pan=0.1)
    if fight():
        for j in range(16): S.add(B(24) + j * b / 4, drum('snare', 0.06 + 0.3 * j / 15), pan=0.12)
    call(S, B(20) + b, b, GCALL_M, 0.8, 12)
    # 25-32: everything: the call low on brass and men's voices, the answer high on strings; the call across it
    Dq = [55, 53, 55, 51, 55, 53, 50, 55]
    motor(B(25), Dq, 1.1); drive4(B(25), 8, 1.1); voices(S, B(25), bar, [r - 12 for r in Dq], 1.2)
    line(S, B(25), b, minor_g(CALL1 + ANS2), [(brass, 0, 0.2, -0.15), (menchoir, -12, 0.14, 0.15)])
    line(S, B(29), b, minor_g(CALL2 + ANS2), [(strings, 12, 0.09, 0.2), (brass, 12, 0.08, -0.2)])
    if fight(): S.add(B(25), cymbal(0.1, 2.5), pan=0.3)
    call(S, B(28) + b, b, GCALL_M, 1.0); call(S, B(32) + b, b, GCALL_M, 1.2)
    talk(S, B(1), b, GRASS_TALK + GRASS_TALK)
    finish(S, 'Battle_Grasslands', t0, END, drive=4.6, gain=0.8, talk_gain=0.76, fierce_gain=1.04)

# ------------------------------------------------------------------ the laurel forest
LRIFF = (0, 7, 12, 15, 13, 12, 7, 3)                                # F C F' Ab' Gb' F' C Ab: the branches swaying
LF1 = [(84, .5), (80, .5), (77, .5), (80, .5), (84, 1), (85, .5), (84, .5), (82, .5), (80, .5), (79, .5), (80, .5), (77, 2)]
LF2 = [(85, .5), (84, .5), (82, .5), (80, .5), (79, 1), (84, 1), (80, .5), (77, .5), (79, .5), (76, .5), (77, 2)]
LCALL = [(84, .5), (80, .5), (77, .5), (80, .5), (84, 2)]           # C Ab F Ab C: her theme's first notes, in the minor
LAUREL_TALK = [
    ([(77, 1), (80, 1), (84, 1), (85, 5)], [(49, 1.5), (48, .5), (46, 2), (48, 4)]),             # F Ab C Db?   Db C Bb C
    ([(84, 1), (80, 1), (77, 1), (80, 1), (79, 4)], [(48, 1), (49, 1), (48, 2), (53, 4)]),       # C Ab F Ab G   C Db C F
    ([(85, 1), (84, 1), (82, 1), (80, 1), (79, 4)], [(47, 2), (48, 2), (53, 4)]),                # Db C Bb Ab G  B (the trick) C F
    ([(77, 1), (79, 1), (80, 1), (84, 1), (83, 4)], [(49, 2), (48, 2), (53, 4)]),                # F G Ab C B?   Db C F
]

def laurel():
    np.random.seed(2505)
    b = 60 / 176; bar = 4 * b; INTRO = 2; BARS = 40
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    broad = lambda ph: [(m, d * 2) for m, d in ph]
    def branches(t, roots, vol=1.0):                                # strings swaying in eighths; the bass on every beat
        e = b / 2; bv, sv = (0.75, 0.5) if TALK else (1.0, 1.0)
        for k, r in enumerate(roots):
            at = t + k * bar
            for i, iv in enumerate(LRIFF):
                a = 1.0 if i % 2 == 0 else 0.7
                S.add(at + i * e, stab(r + iv, e * 0.85, vol=0.085 * vol * a * sv), pan=-0.5 + i / 8)
                if FIERCE: S.add(at + i * e, stab(r + iv + 12, e * 0.6, vol=0.04 * vol * a * sv), pan=0.5 - i / 8)
            for j in range(4): S.add(at + j * b, pluckbass(r - 12, b * 0.8, vol=0.085 * vol * bv * (1 if j % 2 == 0 else 0.8)))
            S.add(at + 3.5 * b, pluckbass(r - 12 + 1, b * 0.4, vol=0.07 * vol * bv))            # the flat second, pushing
    def toms(t, bars, vol=1.0, kick=True):                          # tribal: toms rolling in sixteenths
        for k in range(bars):
            at = t + k * bar
            for j in range(16): S.add(at + j * b / 4, drum('shaker', (0.09 if j % 2 else 0.05) * vol * (0.6 if TALK else 1)), pan=0.35)
            if TALK:
                S.add(at, drum('tom', 0.12 * vol), pan=-0.2); S.add(at + 2 * b, drum('tom', 0.08 * vol), pan=-0.2); continue
            for j, kind, v in ((0, 'tom', 0.26), (3, 'tom', 0.18), (6, 'tomhi', 0.2), (8, 'tom', 0.24), (10, 'tomhi', 0.16), (11, 'tom', 0.18), (14, 'tomhi', 0.2), (15, 'tomhi', 0.14)):
                S.add(at + j * b / 4, drum(kind, v * vol), pan=(-0.3 if kind == 'tom' else 0.3))
            if kick:
                for j in ((0, 2) if not FIERCE else (0, 1, 2, 3)): S.add(at + j * b, drum('kick', 0.24 * vol))
                for j in (1, 3): S.add(at + j * b, drum('snare', 0.3 * vol), pan=0.12)
                if FIERCE:
                    for j in (1.75, 3.75): S.add(at + j * b, drum('snare', 0.1 * vol), pan=0.12)
            if k % 2 == 0: S.add(at, drum('taiko', (0.22 if FIERCE else 0.16) * vol), pan=-0.15)
    # the jingle (two bars): a hit, F and G flat; the branches alone; the call
    if fight():
        S.add(0, drum('taiko', 0.6)); S.add(0, timpani(41, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        for m in (41, 42, 53): S.add(0, brass(m, 1.4, vol=0.12), pan=-0.1)
        for m in (53, 54): S.add(0, menchoir(m, 2.0, vol=0.07))
        for j in range(16): S.add(bar + 2 * b + j * b / 8, drum('snare', 0.04 + 0.3 * (j / 15) ** 1.5), pan=0.12)
    branches(bar, [53], 0.9)
    call(S, bar, b, LCALL, 0.9)
    # 1-8: the branches and the drums; the call
    A = [53, 53, 53, 53, 53, 53, 49, 49]
    branches(B(1), A); toms(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A])
    call(S, B(4), b, LCALL); call(S, B(8), b, LCALL, 1.1)
    # 9-16: darker roots; her temper on low brass and men's voices; high strings shaking
    Bq = [53, 53, 49, 49, 46, 46, 48, 48]
    branches(B(9), Bq); toms(B(9), 8); voices(S, B(9), bar, [r - 12 for r in Bq], 1.1)
    line(S, B(9), b, LF1 + LF2, [(brass, -12, 0.2, -0.15), (menchoir, -24, 0.14, 0.15)])
    line(S, B(13), b, LF1 + LF2, [(horn, -12, 0.14, 0.25)], talk_vol=0)
    tremble(S, B(13), b, 4, notes=(84, 85))
    if fight(): S.add(B(9), cymbal(0.08, 2), pan=-0.3)
    # 17-24: only the toms and the branches; the Master of Deception's trick (a tritone away); snapped back
    branches(B(17), [53, 53], 0.85); toms(B(17), 2, 0.8, kick=False)
    branches(B(19), [47, 47], 0.85); toms(B(19), 2, 0.7, kick=False)
    seq(S, LF1[:7], b, B(19), lambda m, d: bell(m + 6, max(d * 0.5, 0.4), vol=0.06 * (0.7 if TALK else 1)), pan=0.45)
    for i in range(8): S.add(B(20) + 2.5 * b + i * 0.06, flute(93 - (i % 2) * 2 - i // 3, 0.08, vol=0.08), pan=0.5)   # a giggle
    if fight(): S.add(B(21), drum('taiko', 0.5)); S.add(B(21), cymbal(0.07, 1.5), pan=-0.3)
    branches(B(21), [53, 53, 49, 48], 0.95); toms(B(21), 4, 0.9, kick=False)
    if fight():
        for j in range(16): S.add(B(24) + j * b / 4, drum('snare', 0.06 + 0.3 * j / 15), pan=0.12)
    call(S, B(22), b, LCALL, 0.8, 12)
    # 25-32: everything: her temper broad on low brass and men's voices
    Dq = [53, 53, 49, 49, 46, 48, 53, 53]
    branches(B(25), Dq, 1.1); toms(B(25), 8, 1.1); voices(S, B(25), bar, [r - 12 for r in Dq], 1.2)
    line(S, B(25), b, broad(LF1 + LF2)[:12], [(brass, -12, 0.22, -0.15), (menchoir, -24, 0.14, 0.15)])
    if fight(): S.add(B(25), cymbal(0.1, 2.5), pan=0.3)
    # 33-40: the theme high on strings and brass; the sprout (F Ab C F) stabbed at the end
    Eq = [53, 53, 49, 49, 46, 46, 48, 48]
    branches(B(33), Eq, 1.1); toms(B(33), 8, 1.15); voices(S, B(33), bar, [r - 12 for r in Eq], 1.2)
    line(S, B(33), b, LF1 + LF2, [(strings, 12, 0.09, 0.2), (brass, 0, 0.16, -0.2)])
    line(S, B(37), b, LF1 + LF2, [(strings, 12, 0.1, 0.2), (brass, 0, 0.18, -0.2), (choir, 0, 0.06, 0.0)])
    if fight(): S.add(B(37), cymbal(0.1, 2), pan=-0.3)
    for k in (39, 40): call(S, B(k) + 2 * b, b, [(77, .25), (80, .25), (84, .25), (89, 1.25)], 1.1)
    T = LAUREL_TALK
    talk(S, B(1), b, T + T + T[:2])                                   # ten exchanges: 160 beats, the whole loop
    finish(S, 'Battle_Laurel_Forest', t0, END, drive=4.6, gain=0.71, talk_gain=0.73, fierce_gain=1.04)

# ------------------------------------------------------------------ the highlands
HF1 = [(84, .5), (81, .5), (77, .5), (81, .5), (84, 1), (86, .5), (84, .5), (83, .5), (81, .5), (79, .5), (81, .5), (77, 2)]
HF2 = [(86, .5), (84, .5), (83, .5), (81, .5), (79, 1), (84, 1), (81, .5), (77, .5), (79, .5), (76, .5), (77, 2)]
GUST = [(77, 2), (84, 1), (82, 1), (80, 2), (79, 1), (77, 1), (75, 4)]   # the Lady of the Wind's gust, in F: F C Bb Ab G F Eb
RISE = [(72, 1), (75, 1), (77, 2), (80, 1), (79, 1), (82, 2), (84, 4)]   # ... and it rises: C Eb F Ab G Bb C
HCALL = [(77, 1), (84, .5), (82, .5), (80, .5), (79, .5), (77, 1)]      # the gust, quick
HIGH_TALK = [
    ([(77, 1), (84, 1), (83, 1), (81, 5)], [(53, 2), (51, 1), (48, 1), (53, 4)]),                # F C B A?     F Eb C F
    ([(81, 1), (83, 1), (84, 1), (88, 1), (89, 4)], [(47, 2), (48, 2), (53, 4)]),                # A B C E F    B C F
    ([(89, 1), (84, 1), (83, 1), (79, 1), (77, 4)], [(53, 1), (51, 1), (48, 2), (46, 4)]),       # F C B G F    F Eb C Bb
    ([(77, 1), (79, 1), (81, 2), (83, 4)], [(48, 2), (51, 2), (53, 4)]),                         # F G A B?     C Eb F
]

def highlands():
    np.random.seed(2506)
    b = 60 / 132; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    broad = lambda ph: [(m, d * 2) for m, d in ph]
    def gallop(t, roots, vol=1.0):                                  # DUM da-da on every beat; the last beat pulled to B
        bv, sv = (0.75, 0.5) if TALK else (1.0, 1.0)
        for k, r in enumerate(roots):
            at = t + k * bar
            for j in range(4):
                m = r + 6 if j == 3 else r
                for o, d, a in ((0, 0.5, 1.0), (0.5, 0.25, 0.65), (0.75, 0.25, 0.65)):
                    S.add(at + (j + o) * b, pluckbass(m - 12, d * b * 0.85, vol=0.1 * vol * a * bv))
                    S.add(at + (j + o) * b, stab(m, d * b * 0.8, vol=0.07 * vol * a * sv), pan=-0.2)
                    if FIERCE: S.add(at + (j + o) * b, stab(m + 12, d * b * 0.6, vol=0.035 * vol * a * sv), pan=0.3)
            for m in (r + 19, r + 24):                                # open fifths held high and cold
                S.add(at, strings(m, bar * 0.99, vol=0.025 * vol * (0.6 if TALK else 1)), pan=(-0.3, 0.3)[m % 2])
    def gdrums(t, bars, vol=1.0, snare=True):                       # the kick on the gallop, snare on two and four
        for k in range(bars):
            at = t + k * bar
            for j in range(8): S.add(at + j * b / 2, drum('shaker', (0.1 if j % 2 else 0.06) * vol * (0.6 if TALK else 1)), pan=0.35)
            if TALK:
                S.add(at, drum('kick', 0.12 * vol)); S.add(at + 2 * b, drum('kick', 0.08 * vol)); continue
            for j in ((0, 2) if not FIERCE else (0, 1, 2, 3)):
                for o, v in ((0, 0.26), (0.5, 0.14), (0.75, 0.14)): S.add(at + (j + o) * b, drum('kick', v * vol))
            if snare:
                for j in (1, 3): S.add(at + j * b, drum('snare', 0.36 * vol), pan=0.12)
            if k % 2 == 0: S.add(at, drum('taiko', (0.22 if FIERCE else 0.16) * vol), pan=-0.15)
            if k % 4 == 3: S.add(at + 2 * b, timpani(41, 0.15 * vol))
    def whip(t, bars, root, vol=0.035):                             # the wind: strings racing up and down
        run = (0, 2, 3, 5, 7, 8, 10, 12, 14, 12, 10, 8, 7, 5, 3, 2)
        for i in range(bars * 16): S.add(t + i * b / 4, stab(root + 12 + run[i % 16], b / 4 * 0.9, vol=vol * (0.6 if TALK else 1) * (1 if i % 4 == 0 else 0.6)), pan=(-0.5 + i % 16 / 16))
    # the jingle (two bars): a hit, F and B together; the gallop alone; the call
    if fight():
        S.add(0, drum('taiko', 0.6)); S.add(0, timpani(41, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        for m in (41, 47, 53): S.add(0, brass(m, 1.4, vol=0.12), pan=-0.1)
        for m in (53, 59): S.add(0, menchoir(m, 2.0, vol=0.07))
        S.add(0.5, bell(95, 1.5, vol=0.06), pan=0.4)
        for j in range(16): S.add(bar + 2 * b + j * b / 8, drum('snare', 0.04 + 0.3 * (j / 15) ** 1.5), pan=0.12)
    gallop(bar, [53], 0.9)
    call(S, bar, b, HCALL, 0.9)
    # 1-8: the gallop and the drums; the call
    A = [53, 53, 53, 53, 51, 51, 53, 53]
    gallop(B(1), A); gdrums(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A])
    call(S, B(4), b, HCALL); call(S, B(8), b, HCALL, 1.1)
    # 9-16: the Lady of the Wind on the men's choir and low brass; the strings whipping round
    Bq = [53, 51, 51, 56, 51, 48, 46, 46]
    gallop(B(9), Bq); gdrums(B(9), 8); voices(S, B(9), bar, [r - 12 for r in Bq], 1.1)
    line(S, B(9), b, GUST + RISE, [(menchoir, -12, 0.2, 0.0), (brass, -12, 0.16, -0.2)])
    whip(B(9), 8, 53)
    if fight(): S.add(B(9), cymbal(0.08, 2), pan=-0.3); S.add(B(13), cymbal(0.08, 2), pan=0.3)
    # 17-24: thinner: the gallop and the kick; the Shepherd's pipe high and cold; the herds' bells; timpani building
    C = [53, 53, 51, 51, 53, 53, 48, 48]
    gallop(B(17), C, 0.9); gdrums(B(17), 8, 0.85, snare=False)
    for k in (17, 21): seq(S, HF1, b, B(k), lambda m, d: flute(m + 12, d * 0.85, vol=0.07 * (0.7 if TALK else 1)), pan=0.45)
    for k in range(8):
        for j in (0, 2): S.add(B(17 + k) + j * b + 0.5 * b, bell((89, 91, 93, 96)[(k * 2 + j) % 4], 0.4, vol=0.03), pan=(-0.6, 0.6)[j // 2])
    if fight():
        for i in range(32): S.add(B(23) + i * b / 4, timpani(41, 0.04 + 0.006 * i))
        for j in range(16): S.add(B(24) + j * b / 4, drum('snare', 0.06 + 0.3 * j / 15), pan=0.12)
    call(S, B(20), b, HCALL, 0.8, 12)
    # 25-32: everything: Falmi's theme as the alpine forest plays it, broad on brass and high strings; the call
    Dq = [53, 53, 55, 53, 55, 48, 48, 53]
    gallop(B(25), Dq, 1.1); gdrums(B(25), 8, 1.1); voices(S, B(25), bar, [r - 12 for r in Dq], 1.2)
    line(S, B(25), b, broad(HF1 + HF2), [(brass, 0, 0.18, -0.15), (strings, 12, 0.08, 0.2), (menchoir, -12, 0.1, 0.1)])
    whip(B(29), 3, 53, 0.03)
    if fight(): S.add(B(25), cymbal(0.1, 2.5), pan=0.3)
    call(S, B(32) + b, b, HCALL, 1.2)
    talk(S, B(1), b, HIGH_TALK + HIGH_TALK)
    finish(S, 'Battle_Highlands', t0, END, drive=4.6, gain=0.75, talk_gain=0.7, fierce_gain=1.1)

# ------------------------------------------------------------------ the shore
SCALL = [(67, .5), (62, .5), (67, .75), (69, .25), (70, 2)]          # Dama's conch call in G minor: G D G A Bb
gmin = lambda ph: [({71: 70, 76: 75, 83: 82, 64: 63}.get(m, m), d) for m, d in ph]
SW1 = gmin([(74, 1), (76, .5), (74, .5), (71, 2), (67, 2), (None, 2)])  # the waves' tune (as in Beach), in the minor
SW2 = gmin([(71, 1), (74, 1), (79, 2), (76, 1), (74, 1), (None, 2)])
SW3 = gmin([(79, 1.5), (81, .5), (79, 1), (76, 1), (74, 2), (None, 2)])
SW4 = gmin([(76, 1), (74, 1), (71, 1), (69, 1), (67, 2), (None, 2)])
ROW1 = gmin([(67, 1), (69, .5), (71, .5), (74, 1), (74, 1), (76, 1), (74, 1), (74, 2)])   # the rowing song (Island tune)
ROWA = gmin([(71, 1), (69, 1), (67, 1), (69, 1), (71, 1.5), (69, .5), (67, 2)])
ROW2 = gmin([(74, 1), (76, 1), (79, 1), (76, 1), (74, 1), (71, 1), (69, 2)])
ROWB = [(67, 1), (65, 1), (62, 1), (65, 1), (67, 1.5), (69, .5), (67, 2)]
SHORE_TALK = [
    ([(74, 1), (75, 1), (74, 1), (70, 5)], [(55, 2), (50, 2), (55, 4)]),                         # D Eb D Bb?   G D G
    ([(70, 1), (74, 1), (79, 2), (75, 4)], [(51, 1), (50, 1), (46, 2), (50, 4)]),                # Bb D G Eb    Eb D Bb D
    ([(79, 1), (81, 1), (79, 1), (75, 1), (74, 4)], [(55, 2), (53, 1), (51, 1), (50, 4)]),       # G A G Eb D   G F Eb D
    ([(75, 1), (74, 1), (70, 1), (69, 1), (67, 4)], [(50, 2), (51, 2), (55, 4)]),                # Eb D Bb A G  D Eb G
]

def shore():
    np.random.seed(2507)
    b = 60 / 168; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    def oars(t, roots, vol=1.0):                                    # octaves rocking, swelling through the bar
        e = b / 2; bv, sv = (0.75, 0.5) if TALK else (1.0, 1.0)
        for k, r in enumerate(roots):
            at = t + k * bar
            for i in range(8):
                m = r + (12 if i % 2 else 0) + (10 if i == 6 else 0) - (2 if i == 7 else 0)
                sw = 0.55 + 0.45 * i / 7
                S.add(at + i * e, pluckbass(m - 12, e * 0.85, vol=0.1 * vol * sw * bv))
                S.add(at + i * e, stab(m, e * 0.6, vol=0.05 * vol * sw * sv), pan=(-0.25, 0.25)[i % 2])
                if FIERCE: S.add(at + i * e, stab(m + 12, e * 0.5, vol=0.035 * vol * sw * sv), pan=(0.3, -0.3)[i % 2])
            x = strings(r, bar * 0.98, vol=0.06 * vol * (0.6 if TALK else 1))        # the surge: low strings swelling
            if isinstance(x, np.ndarray): x = x * np.linspace(0.2, 1, len(x)) ** 2
            S.add(at, x, pan=-0.15)
            if not TALK: S.add(at, brass(r - 12, b * 0.5, vol=0.09 * vol), pan=0.1)   # the downbeat: the wave breaking
    def wave(t, vol=0.1):                                           # noise swelling into the next downbeat
        n = int(2 * b * SR); x = np.random.uniform(-1, 1, n); x = x - np.convolve(x, np.ones(4) / 4, 'same')
        S.add(t, x * np.linspace(0, 1, n) ** 3 * vol * (0.5 if TALK else 1), pan=0.25)
    def crew(t, bars, vol=1.0, snare=True):                         # kick on one and three; stamps and claps on two and four
        for k in range(bars):
            at = t + k * bar
            for j in range(8): S.add(at + j * b / 2, drum('shaker', (0.09 if j % 2 else 0.05) * vol * (0.6 if TALK else 1)), pan=0.35)
            if TALK:
                S.add(at, drum('kick', 0.12 * vol)); S.add(at + 2 * b, drum('kick', 0.08 * vol)); continue
            for j in ((0, 2, 2.5) if not FIERCE else (0, 0.5, 2, 2.5, 3.5)): S.add(at + j * b, drum('kick', 0.24 * vol))
            for j in (1, 3):
                S.add(at + j * b, drum('clap', 0.3 * vol), pan=-0.1)
                if snare: S.add(at + j * b, drum('snare', 0.28 * vol), pan=0.12)
            S.add(at, drum('taiko', (0.2 if FIERCE else 0.14) * vol), pan=-0.15)
            if k % 2 == 1: wave(at + 2 * b)
            if k % 8 == 7:
                for i in range(8): S.add(at + 2 * b + i * b / 4, drum('tom', (0.16 + 0.02 * i) * vol), pan=(-0.3, 0.3)[i % 2])
    # the jingle (two bars): a wave crashing, a hit; the oars alone; the conch call
    if fight():
        wave(0, 0.08); S.add(0, drum('taiko', 0.6)); S.add(0, timpani(43, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        for m in (43, 46, 55): S.add(0, brass(m, 1.4, vol=0.12), pan=-0.1)
        for m in (55, 62): S.add(0, menchoir(m, 2.0, vol=0.07))
        for j in range(16): S.add(bar + 2 * b + j * b / 8, drum('snare', 0.04 + 0.3 * (j / 15) ** 1.5), pan=0.12)
    oars(bar, [55], 0.9)
    call(S, bar, b, SCALL, 0.9)
    # 1-8: the oars and the drums; the conch call
    A = [55, 55, 55, 55, 51, 51, 53, 53]
    oars(B(1), A); crew(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A])
    call(S, B(4), b, SCALL); call(S, B(8), b, SCALL, 1.1)
    # 9-16: the rowing song chanted by the crew, answered on brass
    Bq = [55, 55, 51, 51, 53, 53, 50, 50]
    oars(B(9), Bq); crew(B(9), 8); voices(S, B(9), bar, [r - 12 for r in Bq], 1.1)
    for k, (ph, crew_) in enumerate(((ROW1, True), (ROWA, False), (ROW2, True), (ROWB, False))):
        if crew_: line(S, B(9 + 2 * k), b, ph, [(menchoir, -12, 0.2, 0.3), (menchoir, 0, 0.08, 0.4)], talk_vol=0)
        else: line(S, B(9 + 2 * k), b, ph, [(brass, 0, 0.18, -0.3), (horn, -12, 0.1, -0.2)], talk_vol=0.03)
    if fight(): S.add(B(9), cymbal(0.08, 2), pan=-0.3); S.add(B(13), cymbal(0.08, 2), pan=0.3)
    # 17-24: thinner: the kick and the claps, the waves bigger, the waves' tune low on strings; building back
    C = [55, 55, 51, 51, 53, 53, 50, 50]
    oars(B(17), C, 0.85); crew(B(17), 8, 0.85, snare=False)
    for k in range(17, 25, 2): wave(B(k) + 2 * b, 0.14)
    line(S, B(17), b, SW1 + SW2 + SW3 + SW4, [(strings, -12, 0.1, -0.2), (horn, -12, 0.08, 0.2)], talk_vol=0.03)
    if fight():
        for j in range(16): S.add(B(24) + j * b / 4, drum('snare', 0.06 + 0.3 * j / 15), pan=0.12)
    # 25-32: everything: the waves' tune high on brass and strings; the crew under it; the conch call in octaves
    Dq = [55, 51, 55, 53, 55, 51, 50, 55]
    oars(B(25), Dq, 1.1); crew(B(25), 8, 1.1); voices(S, B(25), bar, [r - 12 for r in Dq], 1.2)
    line(S, B(25), b, SW1 + SW2 + SW3, [(brass, 12, 0.16, -0.15), (strings, 12, 0.08, 0.2), (menchoir, -12, 0.1, 0.1)])
    if fight(): S.add(B(25), cymbal(0.1, 2.5), pan=0.3)
    call(S, B(31), b, SCALL, 1.1); call(S, B(31), b, SCALL, 0.8, 12); call(S, B(32) + b, b, SCALL, 1.2, 12)
    talk(S, B(1), b, SHORE_TALK + SHORE_TALK)
    finish(S, 'Battle_Shore', t0, END, drive=4.6, gain=0.87, talk_gain=0.72, fierce_gain=1.06)

# ------------------------------------------------------------------ the sea cliffs
CRIFF = (0, 12, 10, 0, 12, 7, 0, 12, 5, 0, 10, 3, 0, 7, 0, 2)       # falling from the octave, group by group
CACC = (1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0)             # 3-3-3-3-2-2, across two bars
RCALL = [(76, .5), (78, .5), (79, .5), (83, 2)]                       # E F# G B: the rope teams' call
SLASH = [(76, .5), (83, .5), (81, .5), (79, .5), (78, .5), (76, 1.5)]
CW1 = [(76, 2), (83, 1), (81, 1), (79, 2), (78, 1), (76, 1), (74, 4)]     # the Lady of the Wind's gust (E dorian)
CW2 = [(71, 1), (74, 1), (76, 2), (79, 1), (78, 1), (81, 2), (83, 4)]
CW3 = [(88, 2), (85, 1), (83, 1), (81, 3), (79, 1), (78, 2), (76, 2)]     # her high cold arc
CW4 = [(74, 1), (76, 1), (78, 2), (76, 4)]
ROPE1 = [(76, 1), (78, .5), (79, .5), (83, 1), (83, 1), (85, 1), (83, 1), (83, 2)]   # the Island tune's call in E dorian
ROPEA = [(79, 1), (78, 1), (76, 1), (78, 1), (79, 1.5), (78, .5), (76, 2)]
CLIFF_TALK = [
    ([(76, 1), (78, 1), (79, 1), (83, 5)], [(52, 2), (47, 2), (52, 4)]),                         # E F# G B?   E B E
    ([(83, 1), (81, 1), (79, 1), (78, 1), (76, 4)], [(50, 1), (52, 1), (47, 2), (48, 4)]),       # B A G F# E   D E B C
    ([(79, 1), (81, 1), (83, 1), (85, 1), (88, 4)], [(52, 2), (50, 1), (48, 1), (47, 4)]),       # G A B C# E   E D C B
    ([(88, 1), (85, 1), (83, 1), (81, 1), (79, 4)], [(48, 2), (47, 2), (52, 4)]),                # E C# B A G   C B E
]

def cliffs():
    np.random.seed(2508)
    b = 60 / 168; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    def drop(t, roots, vol=1.0):                                    # each root covers two bars
        pattern(S, t, b, roots, CRIFF, CACC, vol)
    def gust(t, beats=2, vol=0.1):                                  # a gust swelling into the next downbeat
        n = int(beats * b * SR); x = np.random.uniform(-1, 1, n); x = x - np.convolve(x, np.ones(6) / 6, 'same')
        S.add(t, x * np.linspace(0, 1, n) ** 2.5 * vol * (0.5 if TALK else 1), pan=-0.3)
    def cdrums(t, bars, vol=1.0, snare=True):                       # kick and falling high toms on the accents; snare 2 and 4
        for k in range(bars):
            at = t + k * bar
            for j in range(16): S.add(at + j * b / 4, drum('shaker', (0.09 if j % 2 else 0.05) * vol * (0.6 if TALK else 1)), pan=0.35)
            if k % 2 == 0: S.add(at, timpani(40, 0.18 * vol * (0.6 if TALK else 1))); S.add(at, drum('taiko', 0.2 * vol * (0.6 if TALK else 1)), pan=-0.2)
            if TALK: S.add(at, drum('kick', 0.1 * vol)); continue
            half = (k % 2) * 8
            for i in range(8):
                if CACC[half + i]:
                    S.add(at + i * b / 2, drum('kick', 0.24 * vol))
                    S.add(at + i * b / 2, drum('tomhi', 0.1 * vol), pan=0.3)
                elif FIERCE and i % 2 == 1: S.add(at + i * b / 2, drum('kick', 0.12 * vol))
            if snare:
                for j in (1, 3): S.add(at + j * b, drum('snare', 0.36 * vol), pan=0.12)
                if FIERCE: S.add(at + 3.75 * b, drum('snare', 0.12 * vol), pan=0.12)
            if k % 4 == 3: gust(at + 2 * b)
    def whip(t, bars, root, vol=0.035):
        run = (0, 2, 3, 5, 7, 9, 10, 12, 14, 12, 10, 9, 7, 5, 3, 2)
        for i in range(bars * 16): S.add(t + i * b / 4, stab(root + 12 + run[i % 16], b / 4 * 0.9, vol=vol * (0.6 if TALK else 1) * (1 if i % 4 == 0 else 0.6)), pan=(-0.5 + i % 16 / 16))
    # the jingle (two bars): the falling gust slashed on brass; a gust swelling; the drop alone; the rope call
    if fight():
        S.add(0, drum('taiko', 0.6)); S.add(0, timpani(40, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        seq(S, SLASH, b, 0, lambda m, d: brass(m, d * 0.9, vol=0.2), pan=-0.1)
        seq(S, SLASH, b, 0, lambda m, d: horn(m - 12, d * 0.9, vol=0.12), pan=0.2)
        gust(2 * b, 4, 0.1)
    pattern(S, bar, b, [52], CRIFF[8:], CACC[8:], 0.9)
    call(S, bar + b, b, RCALL, 0.8)
    # 1-8: the drop and the drums; the rope call
    A = [52, 52, 52, 50]
    drop(B(1), A); cdrums(B(1), 8); voices(S, B(1), 2 * bar, [r - 12 for r in A])
    call(S, B(4), b, RCALL); call(S, B(8), b, RCALL, 1.1)
    # 9-16: the Lady of the Wind's gust on the men's choir and low brass; the strings whipping round
    Bq = [52, 48, 50, 47]
    drop(B(9), Bq); cdrums(B(9), 8); voices(S, B(9), 2 * bar, [r - 12 for r in Bq], 1.1)
    line(S, B(9), b, CW1 + CW2, [(menchoir, -12, 0.2, 0.0), (brass, -12, 0.16, -0.2)])
    whip(B(9), 8, 52)
    if fight(): S.add(B(9), cymbal(0.08, 2), pan=-0.3); S.add(B(13), cymbal(0.08, 2), pan=0.3)
    # 17-24: the rope teams calling high, answered from below; thinner, building back
    C = [52, 52, 48, 50]
    drop(B(17), C, 0.85); cdrums(B(17), 8, 0.85, snare=False)
    for k in (17, 21):
        line(S, B(k), b, ROPE1, [(brass, 0, 0.16, -0.4), (stab, 12, 0.05, -0.5)], talk_vol=0)
        line(S, B(k + 2), b, ROPEA, [(menchoir, -12, 0.2, 0.4), (horn, -24, 0.08, 0.3)], talk_vol=0.03)
    if fight():
        for j in range(16): S.add(B(24) + j * b / 4, drum('snare', 0.06 + 0.3 * j / 15), pan=0.12)
    # 25-32: everything: the Lady's high cold arc and her sigh on strings and brass
    Dq = [52, 48, 50, 52]
    drop(B(25), Dq, 1.1); cdrums(B(25), 8, 1.1); voices(S, B(25), 2 * bar, [r - 12 for r in Dq], 1.2)
    line(S, B(25), b, CW3 + CW4, [(strings, 0, 0.1, 0.2), (brass, 0, 0.16, -0.2), (menchoir, -24, 0.1, 0.0)])
    whip(B(29), 2, 52, 0.03)
    if fight(): S.add(B(25), cymbal(0.1, 2.5), pan=0.3)
    call(S, B(31) + 2 * b, b, RCALL, 1.1); call(S, B(32) + b, b, RCALL, 1.2, 12)
    talk(S, B(1), b, CLIFF_TALK + CLIFF_TALK)
    finish(S, 'Battle_Sea_Cliffs', t0, END, drive=4.6, gain=0.78, talk_gain=0.75, fierce_gain=1.0)

# ------------------------------------------------------------------ the volcanic desert
from desert16 import chain as dchain
DRIFF = ((0, 0, 1.0), (3, 0, 0.7), (6, 1, 0.85), (8, 0, 1.0), (10, 0, 0.7), (11, 4, 0.85), (14, 1, 0.8))   # (16th, step, weight)
DCALL = [(69, .5), (76, .5), (81, 1), (82, .5), (85, 1.5)]          # A E A Bb C#: her rise
SUN1 = [(57, 1.5), (64, .5), (69, 2), (70, 1), (73, 1), (74, 2)]
SUN2 = [(76, 1.5), (77, .5), (76, 1), (73, 1), (70, 1), (69, 1), (64, 2)]
SUN3 = [(69, 1), (73, 1), (76, 1), (79, 3), (77, 1), (76, 1)]
SUN4 = [(77, 1), (76, 1), (74, 1), (73, 1), (70, 1), (69, 1), (57, 2)]
TOU1 = [(76, 1), (79, 1), (83, 1), (82, 1.5), (83, .5), (78, 1), (79, 1), (78, 1), (76, 1), (75, 3)]
TOU2 = [(76, 1), (83, 1), (88, 1), (86, 1.5), (84, .5), (83, 1), (81, 1), (79, 1), (78, 1), (76, 3)]
DESERT_TALK = [
    ([(69, 1), (70, 1), (73, 1), (76, 5)], [(46, 2), (45, 1), (43, 1), (45, 4)]),                # A Bb C# E?   Bb A G A
    ([(76, 1), (77, 1), (76, 1), (73, 1), (70, 4)], [(45, 1), (46, 1), (45, 2), (40, 4)]),       # E F E C# Bb  A Bb A E
    ([(69, 1), (73, 1), (76, 1), (79, 5)], [(50, 2), (49, 1), (46, 1), (45, 4)]),                # A C# E G?    D C# Bb A
    ([(77, 1), (76, 1), (74, 1), (73, 1), (69, 4)], [(46, 2), (46, 2), (45, 4)]),                # F E D C# A   Bb Bb A
]

def desert():
    np.random.seed(2509)
    b = 60 / 112; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    s16 = b / 4
    def stomp(t, roots, vol=1.0):
        bv, sv = (0.75, 0.5) if TALK else (1.0, 1.0)
        for k, r in enumerate(roots):
            at = t + k * bar
            for n, (pos, iv, w) in enumerate(DRIFF):
                nxt = DRIFF[n + 1][0] if n + 1 < len(DRIFF) else 16
                d = (nxt - pos) * s16 * 0.85
                S.add(at + pos * s16, pluckbass(r - 12 + iv, d, vol=0.085 * vol * w * bv))
                S.add(at + pos * s16, stab(r + iv, min(d, b * 0.6), vol=0.08 * vol * w * sv), pan=-0.2)
                if not TALK: S.add(at + pos * s16, brass(r + iv - 12, min(d, b * 0.5), vol=0.035 * vol * w), pan=0.15)
                if FIERCE: S.add(at + pos * s16, stab(r + iv + 12, min(d, b * 0.5), vol=0.04 * vol * w * sv), pan=0.3)
    def heat(t, bars, r=57, vol=0.022):                             # the shimmer: her B flat glinting over A, high
        fig = (0, 1, 4, 7, 12, 7, 4, 1, 0, 1, 4, 7, 13, 12, 7, 4)
        for i in range(bars * 16): S.add(t + i * s16, stab(r + 24 + fig[i % 16], s16 * 0.9, vol=vol * (0.6 if TALK else 1)), pan=(-0.45, 0.45)[i % 2])
    def ddrums(t, bars, vol=1.0, snare=True, chains=True):
        for k in range(bars):
            at = t + k * bar
            for j in range(16): S.add(at + j * s16, drum('shaker', (0.08 if j % 2 else 0.05) * vol * (0.6 if TALK else 1)), pan=0.35)
            if chains:
                for j in (1.5, 3.5): dchain(S, at + j * b, 0.045 * vol * (0.6 if TALK else 1), links=2)
            if TALK: S.add(at, drum('kick', 0.12 * vol)); continue
            for pos, iv, w in DRIFF: S.add(at + pos * s16, drum('kick', 0.24 * vol * w))
            if FIERCE:
                for pos in (1, 4, 12): S.add(at + pos * s16, drum('kick', 0.12 * vol))
            if snare:
                S.add(at + 2 * b, drum('snare', 0.42 * vol), pan=0.12); S.add(at + 2 * b, drum('clap', 0.2 * vol), pan=-0.1)
                S.add(at + 3.75 * b, drum('snare', 0.1 * vol), pan=0.12)
                if FIERCE: S.add(at + 1 * b, drum('snare', 0.16 * vol), pan=0.12); S.add(at + 3 * b, drum('snare', 0.2 * vol), pan=0.12)
            S.add(at, drum('taiko', (0.22 if FIERCE else 0.16) * vol), pan=-0.15)
    # the jingle (two bars): a hit, a chain dragged; the stomp alone; her call
    if fight():
        S.add(0, drum('taiko', 0.6)); S.add(0, timpani(45, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        for m in (45, 46, 57): S.add(0, brass(m, 1.6, vol=0.12), pan=-0.1)
        for m in (57, 58): S.add(0, menchoir(m, 2.0, vol=0.07))
        dchain(S, 2 * b, 0.08, links=6)
    stomp(bar, [57], 0.9)
    call(S, bar + b, b, DCALL, 0.85)
    # 1-8: the stomp, the drums and the chains; her call
    A = [57, 57, 57, 57, 57, 57, 58, 58]
    stomp(B(1), A); ddrums(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A])
    call(S, B(4) + b, b, DCALL); call(S, B(8) + b, b, DCALL, 1.1)
    # 9-16: darker roots; Tou's minuet from under the sand; the heat shimmering
    Bq = [57, 57, 58, 58, 55, 55, 50, 50]
    stomp(B(9), Bq); ddrums(B(9), 8); voices(S, B(9), bar, [r - 12 for r in Bq], 1.1)
    line(S, B(9), b, TOU1 + TOU2, [(strings, -12, 0.12, 0.2), (menchoir, -24, 0.14, -0.1)])
    heat(B(13), 4)
    if fight(): S.add(B(9), cymbal(0.08, 2), pan=-0.3); S.add(B(13), cymbal(0.08, 2), pan=0.3)
    # 17-24: the stomp and the chains alone; her glare on a high flute; building back
    C = [57, 57, 57, 57, 58, 58, 57, 57]
    stomp(B(17), C, 0.85); ddrums(B(17), 8, 0.8, snare=False)
    for k in range(17, 25, 2): dchain(S, B(k) + 3 * b, 0.07, links=5)
    heat(B(17), 8, vol=0.018)
    seq(S, SUN3 + SUN4, b, B(18), lambda m, d: flute(m + 12, d * 0.85, vol=0.08 * (0.7 if TALK else 1)), pan=0.45)
    if fight():
        for j in range(16): S.add(B(24) + j * s16, drum('snare', 0.06 + 0.3 * j / 15), pan=0.12)
    # 25-32: everything: the Lady of the Sun's whole theme low, then on strings
    Dq = [57, 58, 57, 57, 57, 55, 50, 57]
    stomp(B(25), Dq, 1.1); ddrums(B(25), 8, 1.1); voices(S, B(25), bar, [r - 12 for r in Dq], 1.2)
    line(S, B(25), b, SUN1 + SUN2, [(brass, 0, 0.2, -0.15), (menchoir, -12, 0.14, 0.15)])
    line(S, B(29), b, SUN3 + SUN4, [(strings, 12, 0.09, 0.2), (brass, 0, 0.18, -0.15)])
    if fight(): S.add(B(25), cymbal(0.1, 2.5), pan=0.3)
    talk(S, B(1), b, DESERT_TALK + DESERT_TALK)
    finish(S, 'Battle_Volcanic_Desert', t0, END, drive=4.6, gain=0.95, talk_gain=0.62, fierce_gain=0.98)

# ------------------------------------------------------------------ the snowy peak
from yoon import A as YA
PCALL = [(76, .5), (83, .5), (81, .5), (79, .5), (78, .5), (76, .5), (74, 1)]   # her falling gust, slashed
PW1 = [(76, 2), (83, 1), (81, 1), (79, 2), (78, 1), (76, 1), (74, 4)]
PW2 = [(71, 1), (74, 1), (76, 2), (79, 1), (78, 1), (81, 2), (83, 4)]
PW3 = [(88, 2), (85, 1), (83, 1), (81, 3), (79, 1), (78, 2), (76, 2)]
PW4 = [(74, 1), (76, 1), (78, 2), (76, 4), (None, 4)]
PEAK_TALK = [
    ([(76, 1), (83, 1), (81, 1), (79, 5)], [(52, 2), (50, 1), (47, 1), (52, 4)]),                # E B A G?    E D B E
    ([(71, 1), (74, 1), (76, 2), (79, 4)], [(50, 2), (49, 2), (47, 4)]),                         # B D E G     D C# B
    ([(88, 1), (85, 1), (83, 1), (81, 5)], [(47, 2), (50, 2), (52, 4)]),                         # E C# B A    B D E
    ([(74, 1), (76, 1), (78, 2), (76, 4)], [(52, 1), (50, 1), (47, 2), (52, 4)]),                # D E F# E    E D B E
]

def peak():
    np.random.seed(2510)
    b = 60 / 120; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    s16 = b / 4
    def blizzard(t, roots, vol=1.0):                                # flat, relentless sixteenths; snow hissing high
        bv, sv = (0.75, 0.5) if TALK else (1.0, 1.0)
        for k, r in enumerate(roots):
            at = t + k * bar
            for i in range(16):
                a = 1.0 if i % 4 == 0 else 0.75
                S.add(at + i * s16, pluckbass(r - 12, s16 * 0.85, vol=0.095 * vol * a * bv))
                if i % 2 == 0: S.add(at + i * s16, stab(r + (0, 7)[i // 2 % 2], s16 * 1.6, vol=0.06 * vol * a * sv), pan=-0.2)
                S.add(at + i * s16, stab(r + 24 + (0, 7, 12, 7)[i % 4], s16 * 0.8, vol=0.018 * vol * (0.6 if TALK else 1)), pan=(-0.5, 0.5)[i % 2])
                if FIERCE and i % 2 == 1: S.add(at + i * s16, stab(r + 12, s16 * 0.8, vol=0.04 * vol * sv), pan=0.3)
    def crack(t, vol=0.15):                                         # ice cracking: a sharp split and a low groan
        n = int(0.08 * SR); S.add(t, np.random.uniform(-1, 1, n) * np.exp(-np.arange(n) / SR / 0.01) * vol * 2, pan=-0.2)
        m = int(1.0 * SR); tt = np.arange(m) / SR
        x = np.sin(2 * np.pi * np.cumsum(150 + 50 * tt) / SR) * (np.sin(2 * np.pi * 11 * tt) > 0.3) * np.exp(-tt / 0.4)
        S.add(t + 0.05, lowpass(x, 800) * vol, pan=0.2)
    def gust(t, beats=2, vol=0.1):
        n = int(beats * b * SR); x = np.random.uniform(-1, 1, n); x = x - np.convolve(x, np.ones(6) / 6, 'same')
        S.add(t, x * np.linspace(0, 1, n) ** 2.5 * vol * (0.5 if TALK else 1), pan=-0.3)
    def ice(t, bars, vol=0.04):                                     # glass bells on the off-beats
        for k in range(bars):
            for j in (0.5, 2.5): S.add(t + k * bar + j * b, bell((88, 83, 86, 81)[(k * 2 + int(j)) % 4], 0.6, vol=vol), pan=(-0.5, 0.5)[int(j) % 2])
    def pdrums(t, bars, vol=1.0, snare=True):                       # kick on every beat, snare on every off-beat
        for k in range(bars):
            at = t + k * bar
            for j in range(16): S.add(at + j * s16, drum('shaker', (0.08 if j % 2 else 0.05) * vol * (0.6 if TALK else 1)), pan=0.35)
            if TALK: S.add(at, drum('kick', 0.12 * vol)); S.add(at + 2 * b, drum('kick', 0.08 * vol)); continue
            for j in range(4): S.add(at + j * b, drum('kick', 0.24 * vol))
            if FIERCE:
                for j in range(4): S.add(at + (j + 0.75) * b, drum('kick', 0.12 * vol))
            if snare:
                for j in range(4): S.add(at + (j + 0.5) * b, drum('snare', (0.3 if j % 2 else 0.22) * vol), pan=0.12)
            if k % 2 == 0: S.add(at, drum('taiko', (0.22 if FIERCE else 0.16) * vol), pan=-0.15)
            if k % 4 == 3: gust(at + 2 * b)
    # the jingle (two bars): the ice cracking, a hit; the blizzard alone; her call
    if fight():
        crack(0); S.add(0, drum('taiko', 0.6)); S.add(0, timpani(40, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        for m in (40, 47, 52): S.add(0, brass(m, 1.4, vol=0.12), pan=-0.1)
        for m in (52, 59): S.add(0, menchoir(m, 2.0, vol=0.07))
        gust(b, 3, 0.1)
    blizzard(bar, [52], 0.9)
    call(S, bar, b, PCALL, 0.9)
    # 1-8: the blizzard and the drums; her call
    A = [52, 52, 52, 52, 50, 50, 52, 52]
    blizzard(B(1), A); pdrums(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A]); ice(B(1), 8)
    call(S, B(4), b, PCALL); call(S, B(8), b, PCALL, 1.1)
    # 9-16: the Lady of the Wind's theme on the men's choir and horns
    Bq = [52, 50, 50, 55, 50, 47, 57, 57]
    blizzard(B(9), Bq); pdrums(B(9), 8); voices(S, B(9), bar, [r - 12 for r in Bq], 1.1)
    line(S, B(9), b, PW1 + PW2 + [(81, 4), (79, 4)], [(menchoir, -12, 0.2, 0.0), (horn, -12, 0.14, -0.2)])
    if fight(): S.add(B(9), cymbal(0.08, 2), pan=-0.3); S.add(B(13), cymbal(0.08, 2), pan=0.3)
    # 17-24: the ice cracks: only the kick and the blizzard; Yoon's theme frozen on the bells; gusts; building back
    C = [52, 52, 52, 52, 48, 48, 50, 50]
    if fight(): crack(B(17), 0.18)
    blizzard(B(17), C, 0.85); pdrums(B(17), 8, 0.8, snare=False)
    seq(S, YA, b, B(18), lambda m, d: bell(m + 12, max(d * 0.6, 0.5), vol=0.07 * (0.7 if TALK else 1)), pan=0.4)
    for k in (18, 20, 22): gust(B(k) + 2 * b, 2, 0.12)
    if fight():
        for j in range(16): S.add(B(24) + j * s16, drum('snare', 0.06 + 0.3 * j / 15), pan=0.12)
    # 25-32: everything: her high cold arc and her sigh on strings and brass
    Dq = [57, 57, 52, 50, 52, 52, 50, 52]
    blizzard(B(25), Dq, 1.1); pdrums(B(25), 8, 1.1); voices(S, B(25), bar, [r - 12 for r in Dq], 1.2); ice(B(25), 8, 0.035)
    line(S, B(25), b, PW3 + PW4, [(strings, 0, 0.1, 0.2), (brass, 0, 0.16, -0.2), (menchoir, -24, 0.1, 0.0)])
    if fight(): S.add(B(25), cymbal(0.1, 2.5), pan=0.3)
    call(S, B(31) + 2 * b, b, PCALL[:4] + [(78, 2)], 1.1); call(S, B(32) + 2 * b, b, PCALL[:4] + [(76, 2)], 1.2, 12)
    talk(S, B(1), b, PEAK_TALK + PEAK_TALK)
    finish(S, 'Battle_Snowy_Peak', t0, END, drive=4.6, gain=0.92, talk_gain=0.62, fierce_gain=0.97)

# ------------------------------------------------------------------ the crater lake
from snow_line16 import mirror, bowl as ring_bowl
from snow_line16 import BOWL, REFLECT
ISL1 = [(67, 1), (69, .5), (71, .5), (74, 1), (74, 1), (76, 1), (74, 1), (74, 2)]
ISLA = [(71, 1), (69, 1), (67, 1), (69, 1), (71, 1.5), (69, .5), (67, 2)]
KCALL = [(83, 1), (81, 1), (79, 2)]                                  # B A G: the save jingle's three notes
LAKE_TALK = [
    ([(83, 1), (81, 1), (79, 1), (76, 5)], [(52, 2), (54, 1), (55, 1), (52, 4)]),                # B A G E?    E F# G E
    ([(76, 1), (78, 1), (79, 1), (83, 5)], [(55, 2), (54, 2), (52, 4)]),                         # E F# G B    G F# E
    ([(79, 1), (81, 1), (83, 1), (86, 1), (84, 4)], [(48, 2), (50, 2), (52, 4)]),                # G A B D C   C D E
    ([(83, 1), (81, 1), (79, 2), (76, 4)], [(52, 1), (50, 1), (48, 2), (52, 4)]),                # B A G E     E D C E
]

def lake():
    np.random.seed(2511)
    b = 60 / 132; bar = 4 * b; INTRO = 2; BARS = 32
    S = Stereo((INTRO + BARS) * bar); END = (INTRO + BARS) * bar; t0 = INTRO * bar
    B = lambda n: t0 + (n - 1) * bar
    broad = lambda ph: [(m, d * 2) for m, d in ph]
    def procession(t, roots, vol=1.0, chords=True):                 # stern chords on every beat over a pedal in eighths
        bv = 0.75 if TALK else 1.0
        for k, r in enumerate(roots):
            at = t + k * bar
            for i in range(8): S.add(at + i * b / 2, pluckbass(r - 12, b / 2 * 0.85, vol=0.09 * vol * bv * (1 if i % 2 == 0 else 0.7)))
            if not chords: continue
            for j in range(4):
                a = 1.0 if j == 0 else 0.75
                for m in (r, r + 7): S.add(at + j * b, menchoir(m, b * 0.8, vol=0.06 * vol * a * (0.5 if TALK else 1), attack=0.02), pan=0.1)
                if not TALK:
                    for m in (r - 12, r - 5): S.add(at + j * b, brass(m, b * 0.55, vol=0.07 * vol * a), pan=-0.15)
                    S.add(at + j * b, stab(r + 12, b * 0.4, vol=0.06 * vol * a), pan=0.25)
                    if FIERCE: S.add(at + j * b, stab(r + 19, b * 0.35, vol=0.045 * vol * a), pan=-0.3)
    def ldrums(t, bars, vol=1.0, snare=True):                       # the bowl's knock on every beat; timpani on one and three
        for k in range(bars):
            at = t + k * bar
            for j in range(8): S.add(at + j * b / 2, drum('shaker', (0.08 if j % 2 else 0.05) * vol * (0.6 if TALK else 1)), pan=0.35)
            for j in range(4): S.add(at + j * b, drum('log', (0.3 if j == 0 else 0.2) * vol * (0.5 if TALK else 1)), pan=-0.2)
            if TALK: S.add(at, drum('kick', 0.1 * vol)); continue
            for j in (0, 2): S.add(at + j * b, timpani(40, 0.16 * vol)); S.add(at + j * b, drum('kick', 0.24 * vol))
            S.add(at + 2.5 * b, drum('kick', 0.16 * vol))
            if FIERCE:
                for j in (1, 3): S.add(at + j * b, drum('kick', 0.18 * vol))
            if snare:
                for j in (1, 3): S.add(at + j * b, drum('snare', 0.34 * vol), pan=0.12)
            if k % 4 == 3:
                for i in range(12): S.add(at + 2 * b + i * b / 6, drum('snare', 0.06 + 0.02 * i), pan=0.12)
            if k % 2 == 0: S.add(at, drum('taiko', (0.22 if FIERCE else 0.16) * vol), pan=-0.15)
    # the jingle (two bars): the knock, a hit, the bowl ringing; the procession alone; the call
    if fight():
        S.add(0, drum('log', 0.5)); S.add(0, drum('taiko', 0.6)); S.add(0, timpani(40, 0.4)); S.add(0, cymbal(0.08, 2.5), pan=0.2)
        for m in (40, 47, 52): S.add(0, brass(m, 1.4, vol=0.12), pan=-0.1)
        ring_bowl(S, 0.2, 43, 0.06, 4)
    procession(bar, [52], 0.9)
    call(S, bar, b, KCALL, 0.9)
    # 1-8: the procession and the drums; the call
    A = [52, 52, 52, 52, 48, 48, 50, 50]
    procession(B(1), A); ldrums(B(1), 8); voices(S, B(1), bar, [r - 12 for r in A], 0.8)
    call(S, B(4), b, KCALL); call(S, B(8), b, KCALL, 1.1)
    # 9-16: the reflection rising on brass; the Island tune upside down on strings and bells
    Bq = [52, 50, 55, 50, 52, 57, 50, 55]
    procession(B(9), Bq); ldrums(B(9), 8); voices(S, B(9), bar, [r - 12 for r in Bq])
    line(S, B(9), b, broad(REFLECT) + broad(REFLECT), [(brass, 0, 0.18, -0.15), (horn, -12, 0.12, 0.1)])
    line(S, B(9), b, mirror(ISL1 + ISLA) + mirror(ISL1 + ISLA), [(strings, 12, 0.07, 0.3), (bell, 12, 0.03, 0.45)], talk_vol=0.025)
    if fight(): S.add(B(9), cymbal(0.08, 2), pan=-0.3); S.add(B(13), cymbal(0.08, 2), pan=0.3)
    # 17-24: the chords stop: the pedal, the knock and the bowl ringing; the answer sung slowly, high; building back
    C = [52, 52, 48, 48, 50, 50, 52, 52]
    procession(B(17), C, 0.9, chords=False); ldrums(B(17), 8, 0.8, snare=False)
    ring_bowl(S, B(17), 43, 0.05, 6); ring_bowl(S, B(21), 40, 0.05, 6)
    seq(S, broad(BOWL), b, B(17), lambda m, d: choir(m + 12, d * 0.95, vol=0.07 * (0.6 if TALK else 1)), pan=-0.2)
    if fight():
        for j in range(16): S.add(B(24) + j * b / 4, drum('snare', 0.06 + 0.3 * j / 15), pan=0.12)
    # 25-32: everything: the answer and its reflection sung against each other; the three notes at the end
    Dq = [52, 50, 55, 50, 52, 57, 48, 50]
    procession(B(25), Dq, 1.1); ldrums(B(25), 8, 1.1); voices(S, B(25), bar, [r - 12 for r in Dq], 1.1)
    line(S, B(25), b, broad(BOWL)[:7] + [(79, 2)], [(choir, 12, 0.08, -0.35), (strings, 12, 0.07, -0.25), (brass, 0, 0.14, -0.1)])
    line(S, B(25), b, broad(REFLECT)[:7] + [(67, 2)], [(menchoir, -12, 0.16, 0.35), (brass, -12, 0.12, 0.25)], talk_vol=0)
    if fight(): S.add(B(25), cymbal(0.1, 2.5), pan=0.3)
    for k in (29, 30, 31): call(S, B(k), b, KCALL, 1.0 + 0.1 * (k - 29), 12 if k == 31 else 0)
    talk(S, B(1), b, LAKE_TALK + LAKE_TALK)
    finish(S, 'Battle_Crater_Lake', t0, END, drive=4.6, gain=0.88, talk_gain=0.62, fierce_gain=0.98)

ALL = dict(country=country, tubes=tubes, marsh=marsh, grass=grass, laurel=laurel, highlands=highlands, shore=shore, cliffs=cliffs, desert=desert, peak=peak, lake=lake)
if __name__ == '__main__':
    for name in (sys.argv[1:] or ALL): ALL[name]()
