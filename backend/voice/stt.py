from __future__ import annotations
import os

class VoskSTT:
    """STT local opcional. Recibe un WAV PCM mono y devuelve texto."""
    def __init__(self, model_path=None): self.model_path=model_path or os.getenv('GISAM_VOSK_MODEL','models/vosk-es')
    def transcribe_wav(self, wav_path):
        from vosk import Model, KaldiRecognizer
        import wave, json
        wf=wave.open(wav_path,'rb')
        if wf.getnchannels()!=1 or wf.getsampwidth()!=2:
            raise ValueError('WAV debe ser PCM mono de 16 bits')
        rec=KaldiRecognizer(Model(self.model_path),wf.getframerate())
        while True:
            data=wf.readframes(4000)
            if not data: break
            rec.AcceptWaveform(data)
        return json.loads(rec.FinalResult()).get('text','')
