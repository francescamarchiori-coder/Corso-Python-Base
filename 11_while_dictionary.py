"""
   Dictionary in Python
   Cos'è un dictionary?
   _____________________

   Un dizionario è una struttura che salva dati in questo modo
   chiave -> valore 

"""
# Esempio reale chiave -> valore
# nome = 'mario'
# eta = '20'
# citta = 'Roma'
studente = {
    'nome': 'Mario',
    'cognome': 'Rossi',
    'eta': 25,
    'corsi': ['Python', 'SQL Server', 'Pandas', 'FastAPI'],
    'telefono': '+393457960534'
}

print(studente)
#Accedere ai valori
print(studente['corsi'])
print(studente.get('telefono'))

# Modificare un valore
studente['eta'] = 26
print(studente['eta'])

# Ciclo su dictionary
# Esempio 1: - key ci restituisce tutte le chiavi
#for key in studente.key:
#    print(key)

# Esempio 2: solo valori
for values in studente.values():
    print(values)

# chiave e valori
for key, value in studente.items():
    print('chiave', key,'e valore =>', value)

#o
for key, value in studente.items():
    print( key, value)

#Dictionary con liste (avanzato)
utenti = {
    "name": "Marta",
    "age": 30,
    "isStudent": False,
    "courses": {
        "Math": ["Analysis", "Geometry"],
        "Science": ["Biology"]
    },
    "address": {
        "city": ["Ferrara", "Bologna", "Paris", "Barcelona"],
        "country": ["Italy", "France", "Spain"]
    }
}

print(utenti)

for key, value in utenti.items():
    print( key, value)

# Calcolare media dei voti degli studenti
studenti = {
    'Stefano': [5, 10, 28, 30, 7],
    'Massa': [10, 3, 18, 25, 30, 28],
    'Lucia': [50, 40, 30, 32, 10]

}

for nome, voti in studenti.items():
    media = sum(voti)/ len(voti)
    print('Nome:', nome, 'Voto medio:', media)

# Ciclo while
numero = 11

while True:
    if numero != 11:
       print('Ciaoo')
       break
    else:
       print('nooo')
       break

# sarà sempre vera non si ferma! Mettere sempre break
