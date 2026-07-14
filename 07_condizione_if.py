"""condizioni
 if = se
 else = altrimenti
 elif = altrimenti se

 if condizione:
     codice
 else:
    codice
concetto: permette di eseguire un blocco di codice se la condizione è vera, altrimenti esegue un altro blocco di codice
oppure 

 if condizione:
     codice
 elif condizione:
    codice
 else:
    codice

operatori di confronto
    <;>;==; <=;>=;!=
operatori logici
    and = &&
    or =  ||
    not = !
 """

# 1 esempio di login
email = 'francesca.m@gmail.com'
password = 'Francesca2003'

utente = input('Inserisci la tua email: ')
password_utente = input('Inserisci la password: ')

if email == utente and password == password_utente:
     print('Benvenuto nel sistema')
    
else:
    print('Accesso negato, email o password errate')

# 2 esempio
email = 'francesca.m@gmail.com'
password = 'Francesca2003'

utente = input('Inserisci la tua email: ')
password_utente = input('Inserisci la password: ')

if email == utente and password == password_utente:
     print('Benvenuto nel sistema')
elif password_utente != password:
     print('Password errata, riprova')
else:
    print('Accesso negato, email o password errate')

#esempio 3
email = 'francesca.m@gmail.com'
password = 'Francesca2003'

utente = input('Inserisci la tua email: ')
password_utente = input('Inserisci la password: ')

if email == utente and password == password_utente:
     print('Benvenuto nel sistema')
elif email != utente:
     print('Email errata, riprova')
elif password_utente != password:
     print('Password errata, riprova')
else:
    print('Accesso negato, email o password errate')

print('programma terminato')