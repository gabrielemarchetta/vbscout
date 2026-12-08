@echo off
rem Doppio clic o:  voce.bat testo.txt [voce] [velocita]
rem Genera testo.mp3 + testo.parole.json con la voce italiana gratuita di Edge.
python "%~dp0voce.py" %*
