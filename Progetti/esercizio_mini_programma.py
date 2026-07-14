import os
#oppure usiamo match: case 1, case 2, case 3
def pulisci_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def somma(x, y):
            return x + y
def concatena(x, y):
            return x + y

while True:
    print("\n--- MENU ---")
    print("1. SOMMA TRA DUE NUMERI")
    print("2. CONCATENARE DUE STRINGHE")
    print("3. PULIRE LA CONSOLE")
    print("4. TERMINARE IL PROGRAMMA")

    scelta = int(input("Scelta: "))

    if scelta == 1:

        A = int(input("Inserisci il primo numero: "))
        B = int(input("Inserisci il secondo numero: "))

        C = somma(A, B)

        print("Risultato -->", C)
        pulisci_console()

    elif scelta == 2:

        s1 = input("Inserisci la prima stringa: ")
        s2 = input("Inserisci la seconda stringa: ")
        print("Risultato =>", s1 + s2)
        pulisci_console()

    elif scelta == 3:
        pulisci_console()

    elif scelta == 4:
        print("Programma terminato.")
        break
    
    else:
        print("Scelta non valida!")
        pulisci_console()