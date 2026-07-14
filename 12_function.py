# esempio con le function
import os
def pulisci_console():
    # 'nt' indica Windows, 'posix' indica macOS e Linux
   os.system('cls' if os.name == 'nt' else 'clear')
   os.system('cls')

def Stampa_In_Console():
    pulisci_console()
    print()
# questo programma calcola la somma tra 2 numeri

#definire la  function
def Somma(x,y):
    c=x+y
    return c


Stampa_In_Console()

A= input("Inserisci il primo numero")
B=  input("Inserisci il secondo numero")
a=int(A)
b=int(B)

C=Somma(a,b)

print("Risultato-->"+str(C))
print(f'La somma è {C}')
Stampa_In_Console()
#stampa un messaggio a video

testo="""
Oggi è la prima lezione di python
facciamo un ripasso.

Domani, nzi mercoledi riprndiamo!

"""

print(testo)
Stampa_In_Console()
# Voglio creare un codice in Python per pulire la mia console
