"""The judgment half of the review: send SAFETY-PROMPT.md plus the static evidence from vet.py to a model and save its answer.
This is the 'paste the prompt into Claude' step, run against a local open model through Ollama (no account needed).
Usage: python3 review_with_llm.py <evidence.md> <link-or-name> [out.md]   (env: MODEL, OLLAMA_HOST)"""
import os, sys, json, urllib.request, datetime
ev, link = open(sys.argv[1]).read(), sys.argv[2]
out = sys.argv[3] if len(sys.argv) > 3 else "docs/llm-safety-review.md"
model = os.environ.get("MODEL", "qwen2.5:3b"); host = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")
prompt = open("SAFETY-PROMPT.md").read().replace("<LINK>", link) + "\n\n## Static evidence (from vet.py; file:line)\n\n" + ev[:6000] + \
    "\n\nAnswer the six areas in order, citing file:line from the evidence, then the verdict line."
req = urllib.request.Request(host + "/api/chat", json.dumps({"model": model, "stream": False, "options": {"temperature": 0.2, "num_predict": 900, "num_ctx": 8192},
      "messages": [{"role": "user", "content": prompt}]}).encode(), {"Content-Type": "application/json"})
ans = json.load(urllib.request.urlopen(req, timeout=1800))["message"]["content"].strip()
open(out, "w").write(f"# Safety review of {link}\n\n_Model: {model} (local, via Ollama), {datetime.date.today()}. Input: SAFETY-PROMPT.md + vet.py evidence._\n\n{ans}\n")
verdict = next((v for v in ["DO NOT INSTALL", "INSTALL WITH LIMITS", "INSTALL"] if v in ans.upper()), None)
print(f"wrote {out}; verdict: {verdict}")
sys.exit(0 if verdict else 1)
