from pathlib import Path

esercizi = {
 2: ("massimo",
     "def massimo(numeri):\n    m = 0\n    for n in numeri:\n        if n > m:\n            m = n\n    return m\n",
     ["massimo([1, 7, 3]) == 7", "massimo([-5, -2, -9]) == -2"]),
 3: ("conta_vocali",
     "def conta_vocali(testo):\n    return sum(1 for c in testo if c in 'aeiou')\n",
     ["conta_vocali('casa') == 2", "conta_vocali('Ape') == 2"]),
 4: ("e_palindromo",
     "def e_palindromo(testo):\n    return testo == testo[::-1]\n",
     ["e_palindromo('Anna')", "e_palindromo('i topi non avevano nipoti')", "not e_palindromo('casa')"]),
 5: ("media",
     "def media(numeri):\n    return sum(numeri) // len(numeri)\n",
     ["media([1, 2]) == 1.5", "media([]) == 0"]),
 6: ("rimuovi_duplicati",
     "def rimuovi_duplicati(lista):\n    return list(set(lista))\n",
     ["rimuovi_duplicati([3, 1, 3, 2]) == [3, 1, 2]"]),
 7: ("fattoriale",
     "def fattoriale(n):\n    r = 1\n    for i in range(1, n):\n        r *= i\n    return r\n",
     ["fattoriale(4) == 24", "fattoriale(0) == 1"]),
 8: ("secondo_massimo",
     "def secondo_massimo(numeri):\n    return sorted(numeri)[-2]\n",
     ["secondo_massimo([1, 5, 3]) == 3", "secondo_massimo([1, 5, 5, 3]) == 3"]),
}

for numero, (nome, codice, controlli) in esercizi.items():
    cartella = Path("esercizi") / f"es{numero}"
    cartella.mkdir(parents=True, exist_ok=True)
    (cartella / "soluzione.py").write_text(codice)
    test = f"from soluzione import {nome}\n"
    for i, controllo in enumerate(controlli, 1):
        test += f"\ndef test_{i}():\n    assert {controllo}\n"
    (cartella / "test_soluzione.py").write_text(test)