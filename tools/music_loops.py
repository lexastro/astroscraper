"""Cut the soundtrack's FL Studio exports into seamless loops for music-test.html.

usage: python tools/music_loops.py SRC_DIR [OUT_DIR=music] [--analyse]
Needs numpy + soundfile (librosa too for --analyse).

What the exports look like (checked 2026-12-17): every track is 100 BPM (2.4 s a bar), 64 bars long
(153.6 s), and is the same 32 bars played twice. The second pass already carries the reverb tail
of the first pass's ending into its first bar, so bars 33-64 are a seamless 32-bar loop.
Each loop is written with one extra bar of wrap on each side (bar 32 before, bar 1 after), so an
MP3 decoder's padding can't put a click at the loop point: the page loops PAD..PAD+32 bars.
The WAVs have an odd-sized INFO chunk that libsndfile rejects, so the PCM is read directly."""
import sys, os, re, glob, io
import numpy as np
import soundfile as sf

BAR, SR = 2.4, 44100
BS = int(BAR * SR)


def load(path):
    d = open(path, 'rb').read()
    p = d.index(b'data') + 8
    n = (len(d) - p) // 4 * 4
    return np.frombuffer(d[p:p + n], dtype='<i2').reshape(-1, 2).astype('float32') / 32768


def slug(path):
    """'Neon_Shadows__exploring_LightCombat.WAV' -> 'neon-shadows' (the user's role labels dropped)."""
    tags = {'exploring', 'lightcombat', 'combat', 'core', 'prep', 'loadouts', 'settlement'}
    words = [w for w in re.split(r'_+', os.path.splitext(os.path.basename(path))[0]) if w.lower() not in tags]
    return '-'.join(w.lower() for w in words)


def analyse(a):
    import librosa
    N = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
    MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
    MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
    y = librosa.resample(a.mean(1), orig_sr=SR, target_sr=22050)
    tempo = float(np.atleast_1d(librosa.beat.beat_track(y=y, sr=22050)[0])[0])
    h = librosa.effects.harmonic(y, margin=4)
    c = librosa.feature.chroma_cqt(y=h, sr=22050).mean(1)
    key = max((np.corrcoef(np.roll(P, k), c)[0, 1], N[k] + ('' if P is MAJ else 'm')) for P in (MAJ, MIN) for k in range(12))
    return f'{tempo:.0f} BPM, key {key[1]} ({key[0]:.2f})'


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    src, out = args[0], args[1] if len(args) > 1 else 'music'
    os.makedirs(out, exist_ok=True)
    for path in sorted(p for p in glob.glob(os.path.join(src, '*')) if p.lower().endswith('.wav')):
        a = load(path)
        if len(a) < 64 * BS:
            print('skipped (shorter than 64 bars):', path)
            continue
        A, L = a[:32 * BS], a[32 * BS:64 * BS]
        rest = slice(8 * BS, 32 * BS)  # the first 8 bars differ (no reverb tail yet), the rest should match
        diff = 10 * np.log10(((A[rest] - L[rest]) ** 2).mean() / ((L[rest] ** 2).mean() + 1e-12) + 1e-12)
        loop = np.concatenate([L[-BS:], L, L[:BS]])
        buf = io.BytesIO()
        sf.write(buf, loop, SR, format='MP3', bitrate_mode='VARIABLE', compression_level=0.4)
        fn = os.path.join(out, slug(path) + '.mp3')
        open(fn, 'wb').write(buf.getvalue())
        note = analyse(L) if '--analyse' in sys.argv else ''
        print(f'{fn:34} {len(buf.getvalue()) / 1e6:4.2f} MB  halves differ {diff:6.1f} dB {"(not a repeat!)" if diff > -60 else ""} {note}')


if __name__ == '__main__':
    main()
