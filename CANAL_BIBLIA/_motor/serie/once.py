"""Recoge del registro de la sesión lo generado en ElevenLabs (sin copiar enlaces a mano).
gens() -> {session_id: {"url","words","status","cred","prompt","voice","dur"}}  ; prompt = texto completo del pedido"""
import json, glob, os
def gens():
    L = max(glob.glob("/root/.claude/projects/*/*.jsonl"), key=os.path.getmtime); ask, G = {}, {}
    def res(o):
        if not isinstance(o, dict): return
        for s in [o]+list(o.get("sessions", []) or []):
            for g in s.get("generations", []) or []:
                u = g.get("content_url") or ""; varias = len(s.get("generations") or []) > 1   # con varias a la vez, la sesión buena es la de la dirección
                sid = (u.split("content_generation/")[1].split("/")[0] if "content_generation/" in u else None) or (None if varias else s.get("session_id") or g.get("session_id"))
                if sid: G.setdefault(sid, {}).update(**({"url": u} if u else {}), status=g.get("status"), cred=(g.get("price") or {}).get("credits"), dur=g.get("duration_secs"), gid=g.get("id") or g.get("generation_id"))
        for m in o.get("media", []) or []:
            u = m.get("url", "")
            if "content_generation/" in u and m.get("words"): G.setdefault(u.split("content_generation/")[1].split("/")[0], {})["words"] = m["words"]
    for l in open(L):
        if "ElevenLabs" not in l and "generation" not in l and "session_id" not in l: continue
        try: d = json.loads(l)
        except Exception: continue
        c = (d.get("message") or {}).get("content")
        if not isinstance(c, list): continue
        for x in c:
            if x.get("type") == "tool_use" and "ElevenLabs__creative_generate" in x["name"]: ask[x["id"]] = x["input"]
            if x.get("type") == "tool_result":
                t = x.get("content"); t = t if isinstance(t, str) else "".join(y.get("text", "") for y in t or [])
                if "saved to:" in t[:400]:
                    p = t.split("saved to: ")[1].split("\n")[0].strip(); t = open(p).read() if os.path.exists(p) else ""
                i = t.find("{")
                if i < 0: continue
                try: o = json.JSONDecoder().raw_decode(t[i:])[0]
                except Exception: continue
                if x["tool_use_id"] in ask and isinstance(o, dict):
                    for s in o.get("session_ids", []) or []: q = ask[x["tool_use_id"]]; G.setdefault(s, {}).update(prompt=q.get("prompt"), voice=q.get("voice_id"), flow=o.get("flow_id"), node=o.get("node_id"))
                res(o)
    return G
