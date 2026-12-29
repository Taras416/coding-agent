from openai import OpenAI

# Ollama gira sul tuo PC; la chiave è richiesta ma viene ignorata
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

def chiedi(domanda):
    risposta = client.chat.completions.create(
        model="qwen3:4b",
        messages=[{"role": "user", "content": domanda}],
    )
    return risposta.choices[0].message.content

print(chiedi("Correggi questa funzione Python: def somma_lista(numeri): return sum(numeri[1:])"))