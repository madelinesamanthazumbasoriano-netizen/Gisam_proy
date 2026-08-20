from __future__ import annotations
import os, json, urllib.request

class OpenAICompatibleLLM:
    """Cliente mínimo para APIs compatibles con /v1/chat/completions. API key stays server-side."""
    def __init__(self, base_url=None, api_key=None, model=None, timeout=45):
        self.base_url=(base_url or os.getenv('GISAM_LLM_BASE_URL','')).rstrip('/')
        self.api_key=api_key or os.getenv('GISAM_LLM_API_KEY','')
        self.model=model or os.getenv('GISAM_LLM_MODEL','')
        self.timeout=timeout
    def generate(self, text, context):
        if not self.base_url or not self.api_key or not self.model:
            raise RuntimeError('LLM no configurado')
        system=('Eres GISAM, un asistente de acompañamiento general. No diagnostiques ni sustituyas a profesionales. '
                'Usa el contexto autorizado sin inventar datos. Si hay riesgo, respeta el protocolo de seguridad.')
        body={'model':self.model,'messages':[{'role':'system','content':system},
              {'role':'user','content':json.dumps({'text':text,'context':context},ensure_ascii=False)}]}
        req=urllib.request.Request(self.base_url+'/v1/chat/completions',data=json.dumps(body).encode(),
            headers={'Authorization':'Bearer '+self.api_key,'Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=self.timeout) as r:
            data=json.load(r)
        return data['choices'][0]['message']['content']
