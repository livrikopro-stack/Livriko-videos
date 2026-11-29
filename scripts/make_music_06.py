# Musique de la vidéo 06 (QR code) : « Marimba entraînant en sol majeur », générée par code, libre de droits.
# 100 BPM, accords Sol - Ré - Mi mineur - Do, marimba + nappe douce + petit kick et charleston. 30 s.
# Usage : python3 -I scripts/make_music_06.py sortie.wav
import numpy as np, wave, sys
sr = 44100; dur = 30.0; n = int(sr * dur)
t = np.arange(n) / sr
BPM = 100; beat = 60 / BPM
sig = np.zeros(n)


def add(buf, i0, x):
    i1 = min(n, i0 + len(x));
    if i0 < n: buf[i0:i1] += x[: i1 - i0]


def marimba(f, length=0.7, amp=0.4):
    tt = np.arange(int(length * sr)) / sr
    env = np.minimum(1, tt / 0.004) * np.exp(-7 * tt)
    return amp * env * (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 4 * f * tt) * np.exp(-20 * tt))


def kick(amp=0.6):
    tt = np.arange(int(0.25 * sr)) / sr
    f = 110 * np.exp(-18 * tt) + 45
    return amp * np.exp(-14 * tt) * np.sin(2 * np.pi * np.cumsum(f) / sr)


def hat(amp=0.06):
    tt = np.arange(int(0.05 * sr)) / sr
    return amp * np.exp(-90 * tt) * np.random.default_rng(3).standard_normal(len(tt))


hz = lambda m: 440 * 2 ** ((m - 69) / 12)
# accords (notes MIDI) : Sol, Ré, Mi m, Do — 4 temps chacun
CH = [[55, 59, 62], [50, 54, 57], [52, 55, 59], [48, 52, 55]]
MEL = [[74, 71, 67, 71, 74, 76, 74, 71], [69, 66, 62, 66, 69, 71, 69, 66],
       [71, 67, 64, 67, 71, 74, 71, 67], [72, 67, 64, 67, 72, 76, 74, 72]]
bar = 4 * beat
nbars = int(dur / bar) + 1
for b in range(nbars):
    c = b % 4; s = b * bar
    # nappe
    i0 = int(s * sr); L = int(bar * sr); tt = np.arange(L) / sr
    env = np.minimum(1, tt / 0.3) * np.minimum(1, (bar - tt) / 0.3)
    pad = sum(np.sin(2 * np.pi * hz(m) * tt) + 0.5 * np.sin(2 * np.pi * hz(m) * 1.003 * tt) for m in CH[c])
    add(sig, i0, 0.05 * env * pad)
    # basse
    add(sig, i0, 0.25 * marimba(hz(CH[c][0] - 12), 1.2, 1.0))
    add(sig, int((s + 2 * beat) * sr), 0.2 * marimba(hz(CH[c][0] - 12), 1.2, 1.0))
    # mélodie marimba en croches (la 1re mesure plus légère)
    for j, m in enumerate(MEL[c]):
        add(sig, int((s + j * beat / 2) * sr), marimba(hz(m), 0.6, 0.30 if b else 0.2))
    # rythme
    for k in range(4):
        add(sig, int((s + k * beat) * sr), kick(0.45 if k in (0, 2) else 0.25))
        add(sig, int((s + k * beat + beat / 2) * sr), hat())
fade = np.minimum(1, t / 0.4) * np.minimum(1, (dur - t) / 1.5)
sig *= fade
sig = sig / np.max(np.abs(sig)) * 0.6
pcm = (sig * 32767).astype(np.int16)
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.column_stack([pcm, pcm]).flatten().tobytes())
