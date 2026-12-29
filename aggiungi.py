from pathlib import Path

extra = '\n\ndef descrizione():\n    return "esercizio"\n'

for i in range(1, 9):
    file = Path(f"esercizi/es{i}/soluzione.py")
    testo = file.read_text(encoding="utf-8")
    if "def descrizione" not in testo:
        file.write_text(testo + extra, encoding="utf-8")