# Genera una voz de ElevenLabs por cada plano del capítulo (HTML) y las empaca en voces.zip
import os, re, json, subprocess, zipfile, glob, time, requests

HTML = (glob.glob("*.html") + glob.glob("*.txt"))[0]   # el HTML del capítulo que subiste
VOCES = {                                              # <- pega aquí los IDs de voz que elijas
    "NARRADOR":  "PEGA_ID_NARRADOR",
    "MIGUEL":    "PEGA_ID_MIGUEL",
    "SHIMAITÍN": "PEGA_ID_SHIMAITIN",
}
MODELO = "eleven_multilingual_v2"

try:
    from google.colab import userdata
    KEY = userdata.get("ELEVEN_API_KEY")               # secreto de Colab (la llave nunca va en el código)
except Exception:
    KEY = os.environ.get("ELEVEN_API_KEY")
assert KEY, "Falta la llave ELEVEN_API_KEY (ver instrucciones)"
H = {"xi-api-key": KEY}

def listar():
    r = requests.get("https://api.elevenlabs.io/v1/voices", headers=H); r.raise_for_status()
    for v in r.json()["voices"]:
        print(v["name"], "|", v["voice_id"], "|", v.get("labels", {}).get("accent", ""), v.get("labels", {}).get("gender", ""))

def planos():
    js = ("const h=require('fs').readFileSync(process.argv[1],'utf8');const a=h.indexOf('const planes = [');"
          "const P=eval(h.slice(a+14,h.indexOf('];',a)+2));console.log(JSON.stringify(P.map(p=>({who:p[0],text:p[2]}))))")
    return json.loads(subprocess.check_output(["node", "-e", js, HTML]))

def limpiar(t):
    t = re.sub(r"\*+", "", t).replace("“", "").replace("”", "").replace("«", "").replace("»", "")
    return re.sub(r"\s+", " ", t).strip()

if __name__ == "__main__":
    if all(v.startswith("PEGA_") for v in VOCES.values()):
        print("Aún no elegiste voces. Estas son las disponibles en tu cuenta:\n"); listar(); raise SystemExit
    os.makedirs("audio", exist_ok=True)
    P = planos(); print(len(P), "planos")
    for i, p in enumerate(P):
        out = f"audio/s{i:03d}.mp3"
        if os.path.exists(out): continue               # si se corta, al repetir continúa donde quedó
        r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOCES[p['who']]}",
                          headers=H, params={"output_format": "mp3_44100_128"},
                          json={"text": limpiar(p["text"]), "model_id": MODELO,
                                "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}})
        r.raise_for_status(); open(out, "wb").write(r.content); print("ok", i + 1, "/", len(P)); time.sleep(0.3)
    with zipfile.ZipFile("voces.zip", "w") as z:
        for f in sorted(glob.glob("audio/*.mp3")): z.write(f)
    print("Listo: descarga voces.zip")
