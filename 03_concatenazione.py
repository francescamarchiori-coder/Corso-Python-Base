#Dichiarazione delle variabili
nome = 'Marco'
eta = 65
stipendio = 1.800
lavoratore = True

c = "Ciao, mi chiamo " + nome + " ed ho", str(eta), " anni"
print(c)
input("premi un tasto per continuare")

#stampa f per formattazione del nome -> concatenazione chiamta formattazione
print(f'ciao mi chiamo {nome} e ho {eta} anni, il mio stipendio è di {stipendio} euro')
print('\n')

#interpolazione con il metodo format, str per convertire il numnero in stringa
print('ciao mi chiamo ' + nome + ' e ho ' + str(eta) + ' anni'+ ' guadagno' + str(stipendio) + ' euro al mese')

# altro tipo di concatenazione, se metto la virgola è automatico lo spazio
print('mi chiamo: ', nome, 'ho ', eta, ' anni')

