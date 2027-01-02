import ast
from pathlib import Path

def elenca_file(cartella):
    return [f.name for f in Path(cartella).glob("*.py")]

def leggi_funzione(percorso, nome):
    codice = Path(percorso).read_text()
    for nodo in ast.parse(codice).body:
        if isinstance(nodo, ast.FunctionDef) and nodo.name == nome:
            return ast.get_source_segment(codice, nodo)
    return f"Funzione {nome} non trovata"


import subprocess
import sys

def esegui_test(cartella):
    try:
        r = subprocess.run(
            [sys.executable, "-m", "pytest", "-q"],
            cwd=cartella, capture_output=True, text=True, timeout=30,
        )
    except subprocess.TimeoutExpired:
        return False, "I test hanno superato i 30 secondi (ciclo infinito?)"
    return r.returncode == 0, r.stdout + r.stderr




import difflib

def unisci(vecchio, nuovo):
    righe = vecchio.splitlines()
    pezzi = ast.parse(nuovo).body
    nuove = {p.name: ast.get_source_segment(nuovo, p)
             for p in pezzi if isinstance(p, ast.FunctionDef)}
    # dal fondo, per non spostare i numeri di riga
    for nodo in reversed(ast.parse(vecchio).body):
        if isinstance(nodo, ast.FunctionDef) and nodo.name in nuove:
            righe[nodo.lineno - 1:nodo.end_lineno] = nuove.pop(nodo.name).splitlines()
    for funzione in nuove.values():  # eventuali funzioni nuove, in fondo
        righe += ["", "", *funzione.splitlines()]
    importazioni = [ast.get_source_segment(nuovo, p) for p in pezzi
                    if isinstance(p, (ast.Import, ast.ImportFrom))]
    return "\n".join(importazioni + righe) + "\n"



def proponi_patch(percorso, nuovo_codice):
    file = Path(percorso)
    vecchio = file.read_text(encoding="utf-8")
    nuovo_codice = unisci(vecchio, nuovo_codice)
    diff = difflib.unified_diff(
        vecchio.splitlines(), nuovo_codice.splitlines(),
        "prima", "dopo", lineterm="",
    )
    print("\n".join(diff))
    if input("Applico la modifica? (s/n) ").strip().lower() != "s":
        return False
    file.write_text(nuovo_codice, encoding="utf-8")
    return True