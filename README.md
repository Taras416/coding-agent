# Coding agent (progetto A9)

Agente da riga di comando che corregge funzioni Python difettose.
Usa Qwen3 4B in locale tramite Ollama.

## Requisiti
- uv
- Ollama, installato e avviato (https://ollama.com/download)

## Installazione
```
git clone https://github.com/taras416/coding-agent.git
cd coding-agent
ollama pull qwen3:4b
uv sync
```

## Uso
```
uv run agente.py esercizi/es1 1
uv run agente.py esercizi/es1 3
```
L'ultimo numero è il massimo di patch. Il modello legge il codice
con gli strumenti; solo con più di un tentativo può vedere i test.
Ogni modifica richiede conferma (s/n). Alla fine il file torna
alla versione difettosa.

## Risultati
| Modalità | Esercizi superati | Esercizi con righe estranee modificate |
|---|---|---|
| 1 patch | 5/8 | 0/8 |
| Fino a 3 | 8/8 | 0/8 |

Una prova per esercizio e modalità: i risultati possono variare.
