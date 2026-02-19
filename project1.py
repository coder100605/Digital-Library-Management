## Variabili e tipi di dati ##
titolo = "Promessi Sposi"
copie = 5
prezzo_medio = 11.50
disponibile = copie > 0

print(titolo, copie, prezzo_medio, disponibile)

## Strutture dati ##
lista = ["Signore degli Anelli", "Promessi Sposi", "Don Chisciotte", "Divina Commedia","Decameron"]
diz = {"Signore degli Anelli": 2, "Promessi Sposi": 3, "Don Chisciotte": 4, "Divina Commedia": 5,"Decameron": 1}
insieme = {"Antonio Rossi", "Francesco Bianchi", "Cosimo Martini", "Dario Moccia", "Emanuele Zavattari", "Gabriele Cantoni"}

## Classi e OOP ##
class Libro:
    def __init__(self,titolo,autore,anno,copie_disponibili):
        self.titolo = titolo
        self.autore = autore
        self.anno = anno
        self.copie_disponibili = copie_disponibili
    def info(self):
        return f"""Il libro dal titolo {self.titolo} è stato scritto nel {self.anno} dall'autore {self.autore} 
        e ci sono {self.copie_disponibili} copie disponibili"""

class Utente:
    def __init__(self,nome,età,id_utente):
        self.nome = nome
        self.età = età
        self.id_utente = id_utente
    def scheda(self):
        print(f"Il nome dell'utente è {self.nome}, ha {self.età} anni e il suo id utente è {self.id_utente}")

class Prestito:
    def __init__(self,utente,libro,giorni):
        self.utente = utente
        self.libro = libro
        self.giorni = giorni
    def dettagli(self):
        print(f"L'utente {self.utente.nome} ha preso il libro {self.libro.titolo} in prestito per {self.giorni} giorni")

## Funzionalità ##
prestiti_effettuati =[]
class BookNotFound(Exception):
    pass
def presta_libro(utente,libro,giorni):
    titolo = libro.titolo
    if titolo not in diz:
        raise BookNotFound("Questo libro non è presente!")
    if diz[titolo] < 1:
        print("Nessuna copia disponible!")
        return None
    diz[titolo]-= 1
    libro.copie_disponibili -= 1
    p = Prestito(utente,libro,giorni)
    prestiti_effettuati.append(p)
    return p

libro_1 = Libro("Signore degli Anelli", "Tolkien", 1954, 2)
libro_2 = Libro("Decameron", "Boccaccio", 1350, 3)
libro_3 = Libro("Divina Commedia", "Dante", 1321, 5)
utente_1 = Utente("Antonio Rossi", 22, 321456) 
utente_2 = Utente("Francesco Bianchi", 21, 198720)
utente_3 = Utente("Cosimo Martini", 19, 349805)

presta_libro(utente_1, libro_1, 7)
presta_libro(utente_2, libro_2, 14)
presta_libro(utente_3, libro_3, 10)
for i in prestiti_effettuati:
    i.dettagli()
print(diz.items())

    



