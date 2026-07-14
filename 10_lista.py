# Creiamo una lista (vatiabile) = list
            #  0       1        2
mia_lista = ["Mela","Banana", "Pera"]
        #  0        1      2      3        4
colori = ["Rosso", "Blu", "Verde", "Giallo", "Bianco"]

#Stampa della lista
print(mia_lista)

#Estraiamo un solo elemento della lista giallo
print(colori[3])

#Modificare un elemento della lista
mia_lista[1] = 'Kiwi'
print(mia_lista)

#Lunghezza della lista
studenti = ['Massa','Antonella', 'Luigi', 'Edoardo', 'Matteo', 'Alice']
print(len(studenti))

#Aggiungere elementi alla lista
voti: int = []
voti.append(10)
voti.append([15]) #così sappiamo cosa abbiamo aggiunto
print('lista dei voti', voti)

frutti = ['Mela', 'Banana']
frutti.insert(1, 'Ananas') #append o insert per aggiungere con il numero
frutti.insert(2, ['Cocco','Melone'])
print(frutti)

#Eliminare elemento dalla lista es. Banana
frutti.remove('Banana') #uso remove = delete from frutti where Nome = Banana in sql
print(frutti)

#oppure
print(studenti)
studenti.pop(2) #eliminiamo lo studente numero 2 dalla lista in questo caso Luigi/ in SQL delete from studenti where Id = 2
print(studenti)

#per svuotare la lista
utenti = ['Massa', 'Antonella', 'Luigi', 'Edoardo', 'Matteo', 'Alice']
print(utenti)

utenti.clear() #uso clear
print('Lista vuota', utenti)

#voglio scorrere una lista
persone =  ['Massa', 'Antonella', 'Luigi', 'Edoardo', 'Matteo', 'Alice']

for i in range(len(persone)):  #lunghezza delle persone
    print('persona', i, persone[i])

#per revuperare una persona dall'indice
print(persone[4])