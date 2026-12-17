"""Vidéo « Comptes à l'étranger » — voix off (synthèse vocale, voix masculine) : une prise par réplique, puis assemblage avec les pauses.

Moteur principal : ElevenLabs (eleven_multilingual_v2, voix du compte), avec le texte précédent / suivant
pour garder une intonation continue d'une réplique à l'autre. Repli hors ligne : Piper.
usage : python3 tts.py --voice francois_louis|guillaume|kael|nicolas|pierre|tom|gilles [--force]
Sorties : build/voice/Sxx.wav, build/media/voice_proc.wav (timeline complète), build/lines.json (début/fin de chaque réplique)
"""
import json, os, subprocess, sys, wave, numpy as np
from script import LINES
HERE = os.path.dirname(os.path.abspath(__file__))
TTS = os.environ.get('LLC_TTS', '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/tts')
VOICES = {'pierre': ('fr_FR-upmc-medium.onnx', ['--speaker', '1'], 1.10),
          'tom': ('fr_FR-tom-medium.onnx', [], 1.10),
          'gilles': ('fr_FR-gilles-low.onnx', [], 1.06)}
ELEVEN = {'francois_louis': 'UBXZKOKbt62aLQHhc1Jm', 'guillaume': 'ohItIVrXTBI80RrUECOD',
          'kael': 'yG4Uc56cLYQyZFnWaYv2', 'nicolas': 'AmMsHJaCw4BtwV3KoUXF'}
EL_SETTINGS = dict(stability=0.55, similarity_boost=0.75, style=0.1, use_speaker_boost=True)
SR = 48000
COLD = 3            # les 3 premières répliques forment l'ouverture, avant le carton titre
TITLE_DUR = 3.2     # carton titre (musique seule)
END_DUR = 9.0       # écran de fin
PAUSE = 0.42        # entre deux répliques
PAUSE_CHAP = 1.15   # autour d'un changement de chapitre
LEAD = 0.6          # silence au tout début

# prononciation (appliquée aussi à ElevenLabs) : le texte affiché et les sous-titres restent ceux du script
SAY = [("Service-public.fr", "Service-public point F R"), ("1649 A", "seize cent quarante-neuf A"), ("8UU", "huit U U"),
       ("3916", "trente-neuf seize"), ("1 500 euros", "mille cinq cents euros"), ("10 000 euros", "dix mille euros"),
       ("50 000 euros", "cinquante mille euros"), ("80 %", "quatre-vingts pour cent"), ("FATCA", "Fat-ka"), ("DAC 2", "DAC deux"),
       ("IBAN", "ibane"), ("par FR", "par F R"), ("LTD", "L T D"), ("LLC", "elle-elle-cé"),
       ("Fynovates", "Fino-véïtse")]

def say(t):
    for a, b in SAY: t = t.replace(a, b)
    t = t.replace('« ', '').replace(' »', '')
    return t[:1].upper() + t[1:]

def eleven(text, tmp, voice, prev, nxt):
    """La clé API est ajoutée par le proxy réseau de l'environnement (jamais dans le code)."""
    import urllib.request
    body = dict(text=say(text), model_id='eleven_multilingual_v2', voice_settings=EL_SETTINGS,
                previous_text=say(prev) if prev else None, next_text=say(nxt) if nxt else None)
    req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{ELEVEN[voice]}?output_format=mp3_44100_192',
                                 data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'xi-api-key': 'proxy-injected'})
    mp3 = tmp.replace('.wav', '.mp3')
    open(mp3, 'wb').write(urllib.request.urlopen(req, timeout=120).read())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp3, tmp], check=True); os.remove(mp3)

def synth(text, out, voice, prev='', nxt=''):
    tmp = out + '.raw.wav'
    if voice in ELEVEN:
        eleven(text, tmp, voice, prev, nxt)
    else:
        model, extra, ls = VOICES[voice]
        subprocess.run([sys.executable, '-m', 'piper', '-m', os.path.join(TTS, model), *extra, '--length-scale', str(ls),
                        '--sentence-silence', '0.32', '-f', tmp], input=say(text).encode(), check=True, capture_output=True)
    if voice in ELEVEN:     # voix déjà propre : simple nettoyage des silences de début / fin
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af',
                        'highpass=f=60,silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse',
                        '-ar', str(SR), '-ac', '1', out], check=True)
        os.remove(tmp); return
    # voix « douce » : passe-haut, chaleur dans les bas-médiums, aigus adoucis, compression légère, petite pièce
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af',
                    'highpass=f=70,equalizer=f=240:t=q:w=1.0:g=1.8,equalizer=f=6500:t=q:w=1.2:g=-2.2,'
                    'acompressor=threshold=-20dB:ratio=2.4:attack=10:release=160:makeup=2dB,aecho=0.8:0.4:20:0.06,'
                    'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse',
                    '-ar', str(SR), '-ac', '1', out], check=True)
    os.remove(tmp)

def read(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768

def main():
    voice = sys.argv[sys.argv.index('--voice') + 1] if '--voice' in sys.argv else os.environ.get('LLC_VOICE', 'francois_louis')
    vd = os.path.join(HERE, 'build', 'voice', voice); os.makedirs(vd, exist_ok=True)
    os.makedirs(os.path.join(HERE, 'build', 'media'), exist_ok=True)
    for i, (lid, ch, txt) in enumerate(LINES):
        p = os.path.join(vd, f'{lid}.wav')
        prev = LINES[i - 1][2] if i else ''; nxt = LINES[i + 1][2] if i + 1 < len(LINES) else ''
        if not os.path.exists(p) or '--force' in sys.argv: synth(txt, p, voice, prev, nxt); print(lid, flush=True)
    t = LEAD; segs, out = [], []
    title = None
    for i, (lid, ch, txt) in enumerate(LINES):
        if i == COLD:
            t += 0.5; title = (t, t + TITLE_DUR); t += TITLE_DUR + 0.3
        elif i and ch != LINES[i - 1][1]: t += PAUSE_CHAP - PAUSE
        x = read(os.path.join(vd, f'{lid}.wav'))
        segs.append(dict(id=lid, ch=ch, text=txt, s=round(t, 3), e=round(t + len(x) / SR, 3)))
        out.append((t, x)); t += len(x) / SR + PAUSE
    t += 0.6; end = (t, t + END_DUR); total = end[1]
    y = np.zeros(int(total * SR) + SR, np.float32)
    for s, x in out: i = int(s * SR); y[i:i + len(x)] += x
    y = np.clip(y[:int(total * SR)], -1, 1)
    with wave.open(os.path.join(HERE, 'build', 'media', 'voice_proc.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes())
    json.dump(dict(voice=voice, lines=segs, title=title, end=end, total=total), open(os.path.join(HERE, 'build', 'lines.json'), 'w'), ensure_ascii=False, indent=1)
    print(voice, f'{total//60:.0f}:{total%60:04.1f}', len(segs), 'répliques')

if __name__ == '__main__': main()
