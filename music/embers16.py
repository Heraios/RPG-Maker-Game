# Embers (a background sound, audio/bgs/Embers.ogg): near-silence. A slow heartbeat, embers ticking and the fire
# breathing low, a faint organ drone on C and G flat (Meneswa's tritone). For the moment Meneswa tears off her helm:
# troop 97 fades her music out under it, then her second phase (Boss_Meneswa_Unmasked) bursts in.
# Usage: python3 embers16.py   (then: python3 install.py --bgs Embers)
import sys; sys.path.insert(0, '.')
import numpy as np
from synth16 import *
np.random.seed(4401)
SEC = 16.0; n = int(SEC * SR); tt = np.arange(n) / SR
S = Stereo(SEC + 2)
for k in range(int(SEC / 1.6)):                                      # a heartbeat, slow and heavy: lub-dub every 1.6 s
    t = k * 1.6; S.add(t, drum('kick', 0.32)); S.add(t + 0.28, drum('kick', 0.2))
X = np.fft.rfft(np.random.uniform(-1, 1, n)); X[np.fft.rfftfreq(n, 1 / SR) > 500] = 0
breath = np.fft.irfft(X, n) * 3.5                                 # low noise that loops seamlessly
breath = breath * (0.55 + 0.45 * np.sin(2 * np.pi * tt / 4.0)) * 0.9   # the fire breathing
S.add(0, breath, pan=0.15)
ticks = (np.random.uniform(0, 1, n) > 0.9993) * np.random.uniform(-1, 1, n)    # embers ticking
S.add(0, np.convolve(ticks, np.exp(-np.arange(200) / 30), 'same') * 0.5, pan=-0.2)
S.add(0, organ(36, SEC, vol=0.05)); S.add(0, organ(42, SEC, vol=0.035)) # the tritone, barely there
L, R, loop = finish_loop(S.L, S.R, 0, SEC)
save_stereo(L, R, 'Embers16.ogg', loop=loop, gain=0.45, drive=1.5)
print('Embers16 loop %.1fs' % (loop[1] / SR))
