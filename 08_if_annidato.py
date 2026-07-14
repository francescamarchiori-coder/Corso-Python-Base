""" 
If annidato in python
if condizione
    codice eseguito se l'istruzione è vera

    if altra condizione
        codice eseguito se anche la seconda istruzione è vera
    else 
        codice eseguito se la seconda istruzione è falsa
else
    codice eseguito se la prima istruzione è falsa

se il primo if è vero, allora il secondo if viene valutato, altrimenti viene saltato e si passa al secondo else.
"""
#esempio 1 Maggiore età
eta = int(input('Inserisci la tua età: '))
patente = True

if eta >= 18:
    print('Sei maggiorenne')

    if patente:
        print('Puoi guidare...')
    else:
        print('Non puoi guidare perchè non hai la patente')

else: 
    print('Sei minorenne!')

#esempio 2 login sistem
email = 'francesca.m@gmail.com'
password = '1234'
email_utente = input('Inserisci la tua email: ')
password_utente = input('Inserisci la tua password: ')

if email_utente == email:
    if password_utente == password:
        print('Accesso consentito')
    else:
        print('Password errata')
else: print('Utente inesistente')

#se sviluppiamo un algoritmo complicato usiamo if, altrimenti usa i casi tipo switch
#se voto >= 18 se >= 30 complimeti altrimenti se ha 18 hai superato l'esame. altrimenti non l'hai passato

voto = input('Inserisci il voto: ')

if voto >= 18:
      print('Hai superato l'esame)
    if voto == 30:
      print ('Complimenti')
    else: 
      print('Promosso con', voto)
else voto < 18
    print ('Non hai superato l\'esame perchè hai ottenuto', voto,'minore di 18' )