from __future__ import annotations
class VoicePipeline:
    def __init__(self,stt,tts,brain): self.stt,self.tts,self.brain=stt,tts,brain
    def process(self,user_id,wav_path,out_path):
        text=self.stt.transcribe_wav(wav_path)
        result=self.brain.respond(user_id,text)
        self.tts.synthesize(result['text'],out_path)
        return {'text':text,'response':result,'audio_path':out_path}
