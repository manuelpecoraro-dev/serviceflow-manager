\# Technical Overview - ServiceFlow Manager



\## Panoramica tecnica



ServiceFlow Manager è un'applicazione backend a riga di comando sviluppata in Python.



Il progetto è strutturato in modo modulare per separare le responsabilità principali:



\- gestione interfaccia CLI;

\- logica business;

\- accesso al database;

\- validazione input;

\- autenticazione;

\- autorizzazioni;

\- reportistica;

\- test automatici.



L'obiettivo tecnico è simulare una piccola applicazione gestionale reale, mantenendo il codice leggibile, ordinato e facilmente estendibile.



\---



\## Architettura generale



Il progetto segue una struttura a livelli.



\### 1. CLI layer



La CLI è il punto di ingresso con cui l'utente interagisce.



File principali:



\- run.py

\- app/cli.py

\- app/handlers/



Questo livello gestisce:



\- menu;

\- input utente;

\- messaggi a schermo;

\- chiamate ai servizi corretti.



La CLI non dovrebbe contenere troppa logica business. Il suo compito principale è ricevere input e mostrare output.



\---



\### 2. Handler layer



Gli handler gestiscono i flussi operativi delle varie sezioni.



Esempi:



\- user\_handler.py

\- client\_handler.py

\- request\_handler.py

\- technician\_handler.py

\- report\_handler.py



Gli handler ricevono input dalla CLI e chiamano i servizi.



Esempio:



\- l'utente sceglie "Crea cliente";

\- l'handler raccoglie nome, telefono, email e indirizzo;

\- l'handler passa i dati al service;

\- il service applica le regole business.



\---



\### 3. Service layer



Il livello service contiene la logica principale dell'applicazione.



Esempi:



\- user\_service.py

\- client\_service.py

\- request\_service.py

\- report\_service.py

\- activity\_log\_service.py



Questo livello si occupa di:



\- validare i dati;

\- applicare regole business;

\- impedire operazioni non corrette;

\- preparare i dati da salvare;

\- chiamare i repository.



Esempi di regole business:



\- non creare richieste per clienti non attivi;

\- non assegnare richieste a tecnici disattivati;

\- non permettere passaggi di stato non validi;

\- non salvare password in chiaro.



\---



\### 4. Repository layer



Il livello repository comunica direttamente con MongoDB.



Esempi:



\- user\_repository.py

\- client\_repository.py

\- request\_repository.py



Questo livello si occupa di:



\- inserire documenti;

\- cercare documenti;

\- aggiornare documenti;

\- leggere liste di dati.



I repository non dovrebbero contenere logica business complessa. Il loro compito principale è parlare con il database.



\---



\### 5. Model layer



I model rappresentano le entità principali del progetto.



Esempi:



\- User

\- Client

\- ServiceRequest



I model aiutano a mantenere una struttura coerente dei dati prima del salvataggio su MongoDB.



\---



\### 6. Utils layer



La cartella utils contiene funzioni di supporto.



Esempi:



\- display.py

\- validators.py

\- password\_input.py



Queste funzioni aiutano a:



\- stampare dati in modo ordinato;

\- validare email e telefono;

\- pulire input sporchi;

\- leggere password mostrando asterischi.



\---



\## Database



Il progetto utilizza MongoDB come database NoSQL.



MongoDB salva i dati in collection, simili a tabelle ma più flessibili.



Le collection principali sono:



\- users;

\- clients;

\- service\_requests;

\- activity\_logs.



\---



\## Autenticazione e sicurezza



Le password non vengono salvate in chiaro.



Quando un utente viene creato, la password viene trasformata in hash tramite passlib e bcrypt.



Durante il login, la password inserita viene confrontata con l'hash salvato nel database.



Questo rende il sistema più sicuro rispetto al salvataggio della password originale.



\---



\## Ruoli e permessi



Il sistema prevede tre ruoli principali:



\- admin;

\- operator;

\- technician.



Ogni ruolo ha permessi diversi.



La funzione has\_permission controlla se un ruolo può eseguire una determinata azione.



\---



\## Workflow richieste



Le richieste di intervento seguono un flusso controllato:



NEW → ASSIGNED → IN\_PROGRESS → COMPLETED



Il sistema blocca passaggi non corretti, ad esempio:



\- ASSIGNED → COMPLETED;

\- COMPLETED → IN\_PROGRESS.



Questo rende il comportamento più vicino a un gestionale reale.



\---



\## Reportistica



Il report operativo avanzato legge i dati dal database e li trasforma in informazioni utili.



Il report mostra:



\- clienti totali;

\- clienti attivi;

\- clienti non attivi;

\- richieste totali;

\- richieste aperte;

\- richieste completate;

\- percentuale completamento;

\- richieste per stato;

\- richieste per priorità;

\- workload aperto per tecnico;

\- alert su tecnici non attivi con richieste aperte.



\---



\## Test automatici



Il progetto include test automatici con pytest.



I test verificano:



\- password hashing;

\- validazione email;

\- validazione telefono;

\- pulizia input;

\- permessi dei ruoli;

\- workflow stati richiesta.



I test possono essere lanciati con:



python -m pytest



\---



\## Possibili evoluzioni tecniche



Il progetto può evolvere in diversi modi:



\- interfaccia Streamlit;

\- API backend con FastAPI;

\- dashboard grafica;

\- esportazione report CSV o Excel;

\- deploy cloud;

\- sistema notifiche;

\- gestione appuntamenti;

\- ruoli più avanzati;

\- audit log completo.

