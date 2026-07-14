#formattazione dei numeri decimali
#f2(è usato per la formattazione dei numeri decimali) -> f2 = 2 decimali (dietro alla virgola)

media = 23.456789
#errore comune perchè è un float non attribuibile a f2 print(media.2f) 
#corretto
print(f"La media è: {media:.2f}") 
print(f"La media è: {media:.5f}") 