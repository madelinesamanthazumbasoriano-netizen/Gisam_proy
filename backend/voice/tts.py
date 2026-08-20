from __future__ import annotations
import os
class Pyttsx3TTS:
    def __init__(self, rate=None): self.rate=rate or int(os.getenv('GISAM_TTS_RATE','165'))
    def synthesize(self,text,out_path):
        import pyttsx3
        engine=pyttsx3.init(); engine.setProperty('rate',self.rate)
        engine.save_to_file(text,out_path); engine.runAndWait(); return out_path
