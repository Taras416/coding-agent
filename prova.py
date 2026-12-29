from strumenti import proponi_patch, esegui_test

nuovo = """def somma_lista(numeri):
    totale = 0
    for n in numeri:
        totale += n
    return totale
"""

print(proponi_patch("esercizi/es1/soluzione.py", nuovo))
print(esegui_test("esercizi/es1"))