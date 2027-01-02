import json
import sys
from pathlib import Path
from openai import OpenAI
from strumenti import elenca_file, leggi_funzione, proponi_patch, esegui_test

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

def descrivi(nome, descrizione, parametro=None):
    proprieta = {parametro: {"type": "string"}} if parametro else {}
    return {"type": "function", "function": {
        "name": nome, "description": descrizione,
        "parameters": {"type": "object", "properties": proprieta,
                       "required": list(proprieta)}}}

cartella = Path(sys.argv[1])
max_tentativi = int(sys.argv[2])
file = cartella / "soluzione.py"
originale = file.read_text(encoding="utf-8")

strumenti = [
    descrivi("elenca_file", "Elenca i file dell'esercizio"),
    descrivi("leggi_funzione", "Legge una funzione di soluzione.py", "nome"),
    descrivi("proponi_patch", "Sostituisce soluzione.py con il nuovo contenuto completo", "nuovo_codice"),
]
test = (cartella / "test_soluzione.py").read_text(encoding="utf-8")
nome_funzione = test.split()[3]  # da "from soluzione import nome"
richiesta = f"La funzione {nome_funzione} in soluzione.py ha un bug. "
richiesta += "Leggila con leggi_funzione, poi correggila con proponi_patch."
if max_tentativi > 1:
    strumenti.append(descrivi("esegui_test", "Esegue i test"))
    richiesta += " Prima di correggere, usa esegui_test per vedere l'errore."

messaggi = [{"role": "user", "content": richiesta}]
tentativi = 0
superati = False

try:
    for passo in range(max(12, 4 * max_tentativi)):
        msg = client.chat.completions.create(
            model="qwen3:4b", messages=messaggi, tools=strumenti
        ).choices[0].message
        messaggi.append(msg)
        if not msg.tool_calls:
            messaggi.append({"role": "user", "content": "Usa lo strumento proponi_patch."})
            continue
        for chiamata in msg.tool_calls:
            nome = chiamata.function.name
            print("-> il modello chiama:", nome)
            try:
                argomenti = json.loads(chiamata.function.arguments)
                if nome == "elenca_file":
                    risultato = str(elenca_file(cartella))
                elif nome == "leggi_funzione":
                    risultato = leggi_funzione(file, argomenti["nome"])
                elif nome == "esegui_test" and max_tentativi > 1:
                    risultato = esegui_test(cartella)[1]
                elif nome == "proponi_patch" and tentativi < max_tentativi and not superati:
                    tentativi += 1
                    applicata = proponi_patch(file, argomenti["nuovo_codice"])
                    superati, output = esegui_test(cartella)
                    risultato = output if applicata else "Modifica rifiutata"
                else:
                    risultato = "Strumento non disponibile"
            except Exception as errore:
                risultato = f"Errore: {errore}"
                print(risultato)
            messaggi.append({"role": "tool", "tool_call_id": chiamata.id, "content": risultato})
        if superati or tentativi >= max_tentativi:
            break
    print(f"Superati: {superati} - Tentativi: {tentativi}")
finally:
    file.write_text(originale, encoding="utf-8")  # rimette il bug