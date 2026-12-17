# The battle style after Strange Journey: dread and a driving pattern. Shared parts for battle_dread16.py.
# A short, relentless figure in the low strings and bass, tight military drums, cold voices, and the area's leitmotifs
# as fragments of menace. Fewer parts at once, so each is heard. 16-bit.
#
# Every area's battle music comes in four versions, all the same length and laid out the same, so the game can switch
# between them at the exact spot (see SI_BattleMusic):
#   Battle_X           the fight
#   Battle_X_Talk      TALK=1: the band holding its breath while the party talks: the drums and brass drop out, the
#                      pattern carries on quietly underneath (still tense), and a conversation plays over it: the
#                      party's side on Yoon's soft, wordless voice (as in First Words), the enemy answering low on a
#                      muted horn
#   Miniboss_X         FIERCE=1: fiercer: the drums busier, the pattern doubled an octave up, the calls doubled; and
#                      synth16.save_stereo saves it a semitone higher and that much faster
#   Miniboss_X_Talk    TALK=1 FIERCE=1
# Usage: TALK=1 FIERCE=1 python3 battle_dread16.py country
import os
import numpy as np
from synth16 import *
TALK = os.environ.get('TALK') == '1'
FIERCE = os.environ.get('FIERCE') == '1'
R = None

def finish(S, name, t0, end, drive=4.6, gain=1.0, talk_drive=2.8, talk_gain=0.78, fierce_gain=1.0):
    if TALK: name += '_Talk'; drive, gain = talk_drive, talk_gain
    if FIERCE and not TALK: gain *= fierce_gain                               # to level the miniboss version with the fight
    L, Rr = snes_master(S.L, S.R, echo=0.18, fb=0.22, reverb=0.2)
    L, Rr, loop = finish_loop(L, Rr, t0, end)
    save_stereo(L, Rr, name + '16.ogg', loop=loop, preview=name + '16_preview.ogg', drive=drive, gain=gain)
    print(name + '16 intro %.1fs loop %.1fs' % (loop[0] / SR, loop[1] / SR))

def fight(*parts):
    """Only in the fight (not while talking): for hits, crashes, rolls and the like. Returns True when they play."""
    return not TALK

def pattern(S, t, b, roots, riff, acc, vol=1.0, strings_too=True, octave=0):
    """The driving figure: a bar of eighths per root (riff: steps above the root; acc: 1 where it's accented), in the
    bass and low strings."""
    e = b / 2; bv, sv = (0.75, 0.5) if TALK else (1.0, 1.0)
    for k, r in enumerate(roots):
        for i, iv in enumerate(riff):
            if iv is None: continue
            at = t + (k * len(riff) + i) * e; a = 1.0 if acc[i] else 0.62
            S.add(at, pluckbass(r + iv - 12 + octave, e * 0.8, vol=0.1 * vol * a * bv))
            if strings_too:
                S.add(at, stab(r + iv + 12 + octave, e * 0.7, vol=0.11 * vol * a * sv), pan=(-0.3, 0.3)[i % 2])
                if FIERCE: S.add(at, stab(r + iv + 24 + octave, e * 0.6, vol=0.05 * vol * a * sv), pan=(0.3, -0.3)[i % 2])

def drums(S, t, b, bars, acc, vol=1.0, full=True, build=False):
    """Tight and military: the kick on the pattern's accents, a dry snare on two and four, the shaker ticking in 16ths.
    While talking: only the shaker and a soft kick on each bar."""
    e = b / 2; steps = len(acc)
    for k in range(bars):
        at = t + k * steps * e
        for j in range(steps * 2): S.add(at + j * e / 2, drum('shaker', (0.1 if j % 2 else 0.05) * vol * (0.6 if TALK else 1)), pan=0.35)
        if TALK:
            S.add(at, drum('kick', 0.12 * vol)); continue
        for i in range(steps):
            if acc[i]: S.add(at + i * e, drum('kick', 0.22 * vol))
            elif FIERCE and i % 2 == 0: S.add(at + i * e, drum('kick', 0.14 * vol))
        if full:
            for i in range(2, steps, 4): S.add(at + i * e, drum('snare', 0.34 * vol), pan=0.12)
            S.add(at + (steps - 0.5) * e, drum('snare', 0.1 * vol), pan=0.12)
            if FIERCE:
                for j in range(1, steps * 2, 2): S.add(at + j * e / 2, drum('snare', 0.06 * vol), pan=0.12)
        if full and k % (2 if FIERCE else 4) == 0: S.add(at, drum('taiko', (0.22 if FIERCE else 0.16) * vol), pan=-0.15)
        if build:                                                    # the snare creeping back in, 16ths swelling
            for j in range(steps * 2): S.add(at + j * e / 2, drum('snare', (0.02 + 0.16 * (k * steps * 2 + j) / (bars * steps * 2)) * vol), pan=0.12)

def voices(S, t, bar, roots, vol=1.0):
    """Cold sustained voices: the men's choir on root and fifth only (no third, nothing warm)."""
    for k, r in enumerate(roots):
        for m in (r + 12, r + 19): S.add(t + k * bar, menchoir(m, bar * 0.99, vol=0.06 * vol * (0.6 if TALK else 1)), pan=0.1)

def call(S, t, b, notes, vol=1.0, octave=0):
    """A leitmotif fragment as a cold brass call (silent while talking: the talk takes its place)."""
    if TALK: return
    v = vol * (1.15 if FIERCE else 1)
    seq(S, notes, b, t, lambda m, d: brass(m + octave, d * 0.92, vol=0.24 * v), pan=-0.2)
    seq(S, notes, b, t, lambda m, d: horn(m - 12 + octave, d * 0.92, vol=0.14 * v), pan=0.25)
    if FIERCE: seq(S, notes, b, t, lambda m, d: brass(m + 12 + octave, d * 0.85, vol=0.1 * v), pan=0.35)

def line(S, t, b, notes, layers, talk_vol=0.04):
    """A melody on several instruments (layers: (instrument, octave shift, vol, pan)). While talking it shrinks to a
    faint line on the strings, so the shape of the music stays the same; talk_vol 0 drops it."""
    if TALK:
        if talk_vol: seq(S, notes, b, t, lambda m, d: strings(m + layers[0][1], d * 0.95, vol=talk_vol))
        return
    for inst, sh, vol, pan in layers:
        seq(S, notes, b, t, (lambda i, s, v: lambda m, d: i(m + s, d * 0.95, vol=v))(inst, sh, vol), pan=pan)

def tremble(S, t, b, bars, notes=(81, 82), vol=1.0):                 # high strings shaking between two notes
    for j in range(bars * 16): S.add(t + j * b / 4, stab(notes[j % 2], b / 4 * 0.9, vol=0.028 * vol * (0.7 if TALK else 1)), pan=(-0.4, 0.4)[j % 2])

# ------------------------------------------------------------------ the talk (only in the Talk version)
def yoon_voice(m, dur, vol=0.3):                                   # Yoon's soft "ooh", sliding in a little (as in First_Words)
    probe = choir(m, 0.01)
    if not isinstance(probe, np.ndarray): return choir(m, dur, vol=vol)
    n = int(dur * SR); tt = np.arange(n) / SR
    f = hz(m) * 2 ** ((-0.4 * np.exp(-tt / 0.1) + 0.1 * np.sin(2 * np.pi * 4.7 * tt)) / 12)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph) + lowpass(np.random.uniform(-1, 1, n), 1500) * 0.1
    return x * adsr(n, a=0.08, d=0.1, s=0.85, r=0.4) * vol

def muted(m, dur, vol=0.2):                                        # the enemy's side: a low horn, muted and wary
    x = horn(m, dur, vol=vol)
    return lowpass(x, 900) * 1.6 if isinstance(x, np.ndarray) else x

def talk(S, t, b, exchanges, ask_vol=0.11, reply_vol=0.13):
    """The conversation: (ask, reply) pairs, each two bars; the party asks on Yoon's voice, the enemy replies low."""
    if not TALK: return
    for ask, reply in exchanges:
        t = seq(S, ask, b, t, lambda m, d: yoon_voice(m, d * 0.95, ask_vol), pan=-0.25)
        t = seq(S, reply, b, t, lambda m, d: muted(m, d * 0.95, reply_vol), pan=0.3)
    return t
