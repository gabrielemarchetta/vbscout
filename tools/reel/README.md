# Strumenti per i reel (non fanno parte dell'app)

Voce generata gratis con le voci neurali italiane di Microsoft Edge (`edge-tts`).

Installazione una volta sola (Windows):
```
winget install Python.Python.3.12
pip install edge-tts
```

Uso: scrivi il testo in `testo.txt` e lancia `voce.bat testo.txt` → escono `testo.mp3` e `testo.parole.json` (tempi delle parole per i sottotitoli).
Voci: `it-IT-DiegoNeural` (uomo, default), `it-IT-GiuseppeMultilingualNeural` (uomo), `it-IT-IsabellaNeural` / `it-IT-ElsaNeural` (donna).
Scrivi "Vi Bi Scout" nel testo per far pronunciare bene VBScout.
