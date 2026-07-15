# Pandas è una libreria di python:
# Legge dati (CSV, Excel, Text)
# Analizzza dati
# Filtra, modificare, aggregare

# E' lo strumento principale per un data analyst 
# Installazione di pandas: pip install pandas nel terminale

"""
    .env => salva pacchetti 
         => riutilizzare i pacchetti installati per ogni file di progetto 
         => esempio: import panda as pd
    1 per crearlo nel terminale "python3 -m venv .venv", si crea cartella
    2 dopo nel temrinale per mac source .venv/bin/activate
    e dopo nel terminale "pip installl pandas"
"""
import pandas as pd

studenti = {
    'nome': ['Massa', 'Antonella', 'Luigi', 'Edoardo', 'Matteo', 'Alice', 'Stefano', 'Lucia', 'Francesca', 'Moussa'],
    'voti': [10, 8, 9, 7, 10, 6, 5, 4, 10, 8]
}

#Creazione del dataframee (Foglio excel, Tabella, Entità)
df = pd.DataFrame(studenti)

print(df)