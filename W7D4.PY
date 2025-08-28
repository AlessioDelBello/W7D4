# CON QUESTO ESERCIZIO HO AVUTO UN POCHINO PIU DI DIFFICOLTA' RISPETTO AGLI ALTRI E AVEVO ANCHE DIMENTICATO DI CONSEGNARE!!!


import sys
#con questo comando importiamo il modulo sys che ci permette di interagire con il sistema operativo
import socket
# con questo comando importiamo il modulo socket che ci permette di creare connessioni di rete
import random
# con questo comando importiamo il modulo random che ci permette di generare numeri casuali

if len(sys.argv) != 4: #questo comando verifica che il numero di argomenti passati al programma sia esattamente 4 (il nome del file e tre argomenti)

    print("Usage: python3 W7D4.py <ip< <porta< <numero di pacchetti<")
    sys.exit(254)
    # se il numero di argomenti non è corretto, stampiamo un messaggio di errore e usciamo dal programma con un codice di errore 254

ip    = sys.argv[1] 
# qui stiamo assegnando il primo argomento passato al programma (l'indirizzo IP) alla variabile ip
porta = sys.argv[2]
# qui stiamo assegnando il secondo argomento passato al programma (la porta) alla variabile porta
npack = int(sys.argv[3])
# qui stiamo assegnando il terzo argomento passato al programma (il numero di pacchetti) alla variabile npack, convertendolo in un intero


s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
# qui stiamo creando un socket UDP (SOCK_DGRAM) per la comunicazione su Internet (AF_INET)
s.connect((ip, int(porta)))
# qui stiamo connettendo il socket all'indirizzo IP e alla porta specificati

for i in range(npack):
    time_casuale = random.randint(0, 100)
    # qui stiamo generando un numero casuale tra 0 e 100 che rappresenta il tempo di attesa tra l'invio dei pacchetti
    time_casuale = float(time_casuale) / 1000.0
    # qui stiamo convertendo il tempo di attesa in secondi dividendo per 1000
    print(f"Attendo {time_casuale} secondi prima di inviare il pacchetto {i+1}")
    # qui stiamo stampando un messaggio che indica il tempo di attesa e il numero del pacchetto
    time.sleep(time_casuale)
    # qui stiamo mettendo in pausa l'invio del pacchetto per il tempo di attesa generato
    packet = random.randbytes(1024)
    # qui stiamo generando un pacchetto di 1024 byte casuali
    s.send(packet)
    # qui stiamo inviando il pacchetto al socket connesso
    print(f"Invio pacchetto {i+1}/{npack} a {ip}:{porta}")
    # qui stiamo stampando un messaggio che indica il numero del pacchetto inviato e l'indirizzo di destinazione

s.close()
print("Paccheti inviati con successo")
# qui stiamo chiudendo il socket e stampando un messaggio di ritorno se tutto è andato a buon fine