"""
   Obiettivo del progetto:
   Il computer sceglie un numero tra 1 e 10
   L'utente ha 5 tentativi per indovinare

   Ad ogni tentativo il programma dice se il numero è troppo alto o troppo basso.
"""
# il computer sceglie un numero casuale con random
import random
numero_generato = random.randint(1,10)

print('=' * 70)  #genera 70 ================= per intestazione
print("INDOVINA IL NUMERO")
print('=' * 70)

print("il computer sceglie un numero tra 1 e 10.")
print("Hai a disposizione 5 tentativi.\n")

#il ciclo for permette al giocatore (utente) di fare 5 tentativi.
for tentativo in range(1, 6):
    print(f"\nTentativo [tentativo] di 5")

    # inserimento dell'utente
    
    numero = int(input("Inserisci il tuo numero: "))

    # Verifica se il numero dell'utente è uguale al numero generato dal computer
    if numero == numero_generato:
        print ('Complimenti hai indovinato!')
        break #Ci permette di uscire dal ciclo se l'utente ha indovinato
    if numero < numero_generato:
        print("Il numero segreto è più grande")
    if numero > numero_generato:
        print('Il numero segreto è più piccolo')
    
#se il ciclo termina senza break
if numero != numero_generato:
    print('Hai terminato i tentativi.')
    print('Il numero era', numero_generato)

