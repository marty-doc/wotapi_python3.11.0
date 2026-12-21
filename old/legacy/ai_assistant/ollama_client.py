"Small bounded client for Ollama chat and embedding endpoints."
from __future__ import annotations
import json
import urllib.request
class OllamaError(RuntimeError): pass
class OllamaClient:
    def __init__(self, base_url="http://127.0.0.1:11434", timeout=180):
        self.base_url=base_url.rstrip("/"); self.timeout=int(timeout)
    def _request(self, endpoint, body=None, timeout=None):
        data=None if body is None else json.dumps(body,ensure_ascii=False).encode("utf-8")
        req=urllib.request.Request(self.base_url+endpoint,data=data,
            headers={"Content-Type":"application/json"} if data else {})
        try:
            with urllib.request.urlopen(req,timeout=timeout or self.timeout) as response:
                raw=response.read(64*1024*1024+1)
            if len(raw)>64*1024*1024: raise OllamaError("Ollama response exceeds 64 MiB")
            return json.loads(raw.decode("utf-8"))
        except Exception as exc:
            if isinstance(exc,OllamaError): raise
            raise OllamaError(str(exc)) from exc
    def tags(self): return self._request("/api/tags",timeout=10)
    def running(self): return self._request("/api/ps",timeout=10)
    def chat(self,model,system,prompt,format=None,options=None,keep_alive="10m"):
        body={"model":model,"stream":False,"keep_alive":keep_alive,
          "messages":[{"role":"system","content":system},{"role":"user","content":prompt}]}
        if format is not None: body["format"]=format
        if options: body["options"]=dict(options)
        return self._request("/api/chat",body).get("message",{}).get("content","")
    def embed_many(self,model,texts,truncate=True):
        values=list(texts)
        if not values: return []
        vectors=self._request("/api/embed",{"model":model,"input":values,
            "truncate":bool(truncate)}).get("embeddings") or []
        if len(vectors)!=len(values): raise OllamaError("Embedding count mismatch")
        return vectors
    def embed(self,model,text):
        vectors=self.embed_many(model,[text])
        if not vectors or not vectors[0]: raise OllamaError("No embedding vector returned")
        return vectors[0]
