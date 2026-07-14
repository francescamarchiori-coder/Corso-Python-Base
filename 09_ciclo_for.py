"""
   Il ciclo for in python

   il ciclo "for" è una strttura di iterazione che permette di ripetere un blocco di codice 
   un numero definito di volte oppure di scorrere
   gli elementi di una sequenza (lista, stringa, tuple, dizionario, insieme, ecc...)

   Perchè usare il ciclo "for"?

   immaginate di voler stampare 100 volte ciao:
   - esempio senza for
     ciao
     ciao
     ciao
     ciao
     ciao
     ciao
     ciao
     ciao
     ciao
     ciao
  è lungo, ripetitivo e difficile da modificare

   - con il ciclo for:
   for i in range (numero desiderato):
       stampa ciao

  (in 2 righe eseguiamo la consegna)
"""
print('ciao')
print('ciao')
print('ciao')
print('ciao')
print('ciao')
print('ciao')
print('ciao')
print('ciao')
print('ciao')
print('ciao')

#oppure se i è < del numero del range stampa, quando lo supera si ferma.

for i in range (10):
       print('ciao') 

# se i nelle () conta i giri. possiamo mettere una qualsiasi lettera/parola come 'massa,

for i in range (10):
       print(i,'ciao') 
for massa in range (10):           
       print('sono massa n°',massa)

"""
   for     -> parola chiave che avvia il ciclo
   i       -> variabile del ciclo
   in      -> significa "dentro"
   range() -> genera una sequenza di numeri passato nel parametro
   :       -> indica l'inizio del blocco
   print   -> identare il ciclo
"""
# esempio 2: Range(inizio, fine)
for i in range (3, 8):
    print('numero =>', i)

# esempio 3: implementa di 2 in 2
for i in range (0, 11, 2):
    print('numero =>', i)

# tavola moltiplicazione per n
numero = int(input('Inserisci un numero maggiore di 0'))

for i in range (1,11):
    print(numero, 'x', i, '=', numero *i )

