\# ServiceFlow Manager



ServiceFlow Manager è un'applicazione backend a riga di comando sviluppata in Python per la gestione di clienti, utenti e richieste di intervento tecnico.



Il progetto simula un piccolo gestionale operativo pensato per aziende di assistenza, manutenzione, servizi tecnici o realtà che devono tracciare richieste, assegnarle a tecnici e monitorarne lo stato.



L'obiettivo principale del progetto è mostrare competenze pratiche in Python, programmazione modulare, gestione dati con MongoDB, ruoli utente, validazioni, workflow operativi, reportistica e test automatici.



\---



\## Obiettivo business



Molte piccole aziende gestiscono ancora clienti, richieste e interventi tramite fogli Excel, chat, email o appunti manuali.



ServiceFlow Manager nasce per simulare una soluzione più strutturata, dove è possibile:



\- registrare clienti;

\- creare richieste di intervento;

\- assegnare richieste a tecnici;

\- seguire lo stato delle attività;

\- bloccare operazioni non corrette;

\- consultare report operativi;

\- individuare anomalie operative, come richieste aperte assegnate a tecnici non attivi.



Il progetto non è solo un esercizio tecnico, ma una base per comprendere come costruire gestionali reali per piccole attività.



\---



\## Tecnologie utilizzate



\- Python

\- MongoDB

\- PyMongo

\- python-dotenv

\- passlib

\- bcrypt

\- pytest

\- Programmazione modulare

\- Applicazione CLI

\- Validazione input

\- Password hashing

\- Activity log

\- Test automatici



\---



\## Funzionalità principali



\### Gestione utenti



L'applicazione permette di gestire utenti con ruoli differenti:



\- admin

\- operator

\- technician



Funzionalità disponibili:



\- creazione utenti;

\- visualizzazione utenti;

\- disattivazione utenti;

\- login con password hashata;

\- inserimento password con asterischi nel terminale;

\- blocco login per utenti non attivi;

\- permessi diversi in base al ruolo.



\---



\### Gestione clienti



L'applicazione permette di:



\- creare nuovi clienti;

\- visualizzare clienti;

\- modificare dati cliente;

\- disattivare clienti;

\- bloccare la creazione di nuove richieste per clienti non attivi;

\- validare email e telefono;

\- pulire input inseriti in modo sporco, ad esempio Email: rossi@email.it.



\---



\### Gestione richieste di intervento



L'applicazione permette di:



\- creare richieste di intervento;

\- collegare ogni richiesta a un cliente;

\- impostare una priorità;

\- visualizzare le richieste;

\- assegnare una richiesta a un tecnico attivo;

\- bloccare l'assegnazione a tecnici disattivati;

\- aggiornare lo stato della richiesta;

\- tracciare lo storico delle azioni.



\---



\### Workflow stati richiesta



Le richieste seguono un flusso controllato:



NEW → ASSIGNED → IN\_PROGRESS → COMPLETED



Il sistema blocca passaggi non validi, ad esempio:



\- ASSIGNED → COMPLETED

\- COMPLETED → IN\_PROGRESS



Questo rende il comportamento più simile a un gestionale reale.



\---



\### Activity log



Ogni azione rilevante sulle richieste viene registrata nello storico.



Esempi di eventi tracciati:



\- richiesta creata;

\- richiesta assegnata;

\- cambio stato richiesta.



Lo storico permette di capire cosa è successo, quando è successo e chi ha eseguito l'azione.



\---



\### Report operativo avanzato



Il sistema include un report operativo che mostra:



\- clienti totali;

\- clienti attivi;

\- clienti non attivi;

\- richieste totali;

\- richieste aperte;

\- richieste completate;

\- richieste annullate;

\- percentuale di completamento;

\- richieste per stato;

\- richieste per priorità storica;

\- richieste aperte per priorità;

\- workload aperto per tecnico;

\- tecnico con più richieste assegnate;

\- alert su tecnici non attivi con richieste ancora aperte.



Esempio di alert operativo:



ATTENZIONE - WORKLOAD SU TECNICI NON ATTIVI



Sono presenti richieste aperte assegnate a tecnici non attivi.  

Valuta la riassegnazione operativa.



\---



\## Ruoli e permessi



\### Admin



L'admin può:



\- gestire utenti;

\- gestire clienti;

\- gestire richieste;

\- visualizzare interventi assegnati;

\- consultare report.



\### Operator



L'operator può:



\- gestire clienti;

\- gestire richieste di intervento.



Non può gestire utenti e non può accedere ai report.



\### Technician



Il technician può:



\- visualizzare gli interventi assegnati;

\- aggiornare lo stato dei propri interventi.



Non può gestire clienti, utenti o report.



\---



\## Struttura del progetto



serviceflow\_manager/



\- app/

&#x20; - auth/

&#x20;   - auth\_service.py

&#x20;   - password\_utils.py

&#x20;   - permissions.py

&#x20; - db/

&#x20;   - indexes.py

&#x20;   - mongo\_client.py

&#x20; - handlers/

&#x20;   - client\_handler.py

&#x20;   - report\_handler.py

&#x20;   - request\_handler.py

&#x20;   - technician\_handler.py

&#x20;   - user\_handler.py

&#x20; - models/

&#x20;   - client.py

&#x20;   - service\_request.py

&#x20;   - user.py

&#x20; - repositories/

&#x20;   - client\_repository.py

&#x20;   - request\_repository.py

&#x20;   - user\_repository.py

&#x20; - services/

&#x20;   - activity\_log\_service.py

&#x20;   - client\_service.py

&#x20;   - report\_service.py

&#x20;   - request\_service.py

&#x20;   - user\_service.py

&#x20; - utils/

&#x20;   - display.py

&#x20;   - password\_input.py

&#x20;   - validators.py

&#x20; - cli.py

&#x20; - config.py

&#x20; - constants.py



\- scripts/

&#x20; - create\_admin\_user.py

&#x20; - reset\_admin\_password.py

&#x20; - seed\_demo\_data.py



\- tests/

&#x20; - test\_auth.py

&#x20; - test\_permissions.py

&#x20; - test\_status\_transitions.py

&#x20; - test\_validators.py



\- .env.example

\- .gitignore

\- README.md

\- requirements.txt

\- run.py



\---



\## Installazione



\### 1. Scaricare il progetto



Scaricare il progetto in locale oppure clonarlo da GitHub.



\### 2. Creare un ambiente virtuale



Comando:



python -m venv venv



\### 3. Attivare l'ambiente virtuale



Su Windows:



venv\\Scripts\\activate



\### 4. Installare le dipendenze



Comando:



pip install -r requirements.txt



\---



\## Configurazione ambiente



Creare un file .env partendo dal file .env.example.



Esempio configurazione:



MONGO\_URI=mongodb://localhost:27017/  

DATABASE\_NAME=serviceflow\_db  

DEBUG=True



Il file .env contiene configurazioni locali e non dovrebbe essere caricato su GitHub.



\---



\## Avvio MongoDB



Prima di avviare l'applicazione, MongoDB deve essere installato e avviato sul computer.



L'applicazione verifica automaticamente:



\- connessione MongoDB;

\- creazione indici database.



Se MongoDB non è disponibile, l'app segnala l'errore all'avvio.



\---



\## Creazione primo utente admin



Per creare il primo utente admin:



python scripts\\create\_admin\_user.py



Esempio dati demo:



Username: admin  

Password: Admin1234



La password viene salvata nel database in forma hashata.



\---



\## Avvio applicazione



Per avviare ServiceFlow Manager:



python run.py



\---



\## Esecuzione test automatici



Per lanciare tutti i test:



python -m pytest



Il progetto include test su:



\- password hashing;

\- validazione email;

\- validazione telefono;

\- pulizia input;

\- permessi ruoli;

\- workflow stati richiesta.



Esempio risultato atteso:



21 passed



\---



\## Sicurezza



Il progetto utilizza password hashate tramite passlib e bcrypt.



Questo significa che le password non vengono salvate in chiaro nel database.



Durante l'inserimento della password nel terminale, il sistema mostra asterischi.



Esempio:



Password: \*\*\*\*\*\*\*\*



\---



\## Validazioni implementate



Il sistema valida:



\- email;

\- telefono;

\- lunghezza minima titolo richiesta;

\- priorità richiesta;

\- cliente esistente;

\- cliente attivo;

\- tecnico esistente;

\- tecnico attivo;

\- ruolo tecnico corretto;

\- workflow corretto degli stati.



\---



\## Esempio flusso operativo



1\. Admin crea utenti.

2\. Operator crea un cliente.

3\. Operator crea una richiesta di intervento.

4\. Operator assegna la richiesta a un tecnico attivo.

5\. Technician visualizza i propri interventi.

6\. Technician aggiorna lo stato da ASSIGNED a IN\_PROGRESS.

7\. Technician aggiorna lo stato da IN\_PROGRESS a COMPLETED.

8\. Admin consulta il report operativo.



\---



\## Sviluppi futuri



Possibili miglioramenti futuri:



\- interfaccia grafica con Streamlit;

\- dashboard visuale;

\- esportazione report in CSV o Excel;

\- gestione appuntamenti;

\- notifiche email;

\- ricerca avanzata clienti e richieste;

\- riassegnazione guidata delle richieste aperte;

\- ruoli personalizzabili;

\- deploy cloud;

\- API backend con FastAPI;

\- autenticazione più avanzata;

\- audit log completo.



\---



\## Scopo formativo



Questo progetto è stato sviluppato come project work pratico per consolidare competenze in:



\- Python;

\- logica backend;

\- struttura modulare;

\- database NoSQL;

\- gestione utenti;

\- validazioni;

\- workflow operativi;

\- test automatici;

\- documentazione tecnica.



L'obiettivo finale è costruire una base concreta per futuri progetti gestionali, automazioni operative e applicazioni digitali per piccole aziende.



\---



\## Requisiti



Per eseguire il progetto sono necessari:



\- Python 3.13 o versione compatibile;

\- MongoDB installato e avviato localmente;

\- pip;

\- ambiente virtuale Python attivo;

\- dipendenze installate tramite requirements.txt.



\---



\## Credenziali demo



Esempi di utenti utilizzati durante i test:



Admin:



Username: admin  

Password: Admin1234



Operator:



Username: operator1  

Password: Operator123



Technician:



Username: technician2  

Password: technician123



Le password sono mostrate solo a scopo dimostrativo. Nel database vengono salvate in forma hashata.



\---



\## Stato del progetto



Il progetto è attualmente una versione CLI funzionante.



Sono già implementati:



\- gestione utenti;

\- gestione clienti;

\- gestione richieste;

\- assegnazione tecnici;

\- workflow stati controllato;

\- activity log;

\- report operativo avanzato;

\- test automatici.



La prossima evoluzione naturale sarà trasformare la logica backend in una versione più visuale, ad esempio con Streamlit o una futura API con FastAPI.

