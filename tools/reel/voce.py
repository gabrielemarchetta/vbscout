# Voce generata gratis per i reel (Microsoft Edge TTS, voci neurali italiane).
# Uso:  python voce.py testo.txt [voce] [velocita]
#   voce: it-IT-DiegoNeural (default), it-IT-GiuseppeMultilingualNeural, it-IT-IsabellaNeural, it-IT-ElsaNeural
#   velocita: es. +8%  (default +5%)
# Crea accanto al testo: <nome>.mp3 e <nome>.parole.json (tempi di ogni parola per i sottotitoli)
import asyncio, json, sys, pathlib
import edge_tts

async def main():
    src = pathlib.Path(sys.argv[1])
    voice = sys.argv[2] if len(sys.argv) > 2 else "it-IT-DiegoNeural"
    rate = sys.argv[3] if len(sys.argv) > 3 else "+5%"
    text = src.read_text(encoding="utf-8").strip()
    out = src.with_suffix(".mp3")
    words = []
    com = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    with open(out, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                s = ch["offset"] / 1e7
                words.append({"w": ch["text"], "s": round(s, 3), "e": round(s + ch["duration"] / 1e7, 3)})
    src.with_suffix(".parole.json").write_text(json.dumps(words, ensure_ascii=False, indent=0), encoding="utf-8")
    print("ok", out, len(words), "parole")

asyncio.run(main())
