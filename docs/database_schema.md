\# Database Schema - ServiceFlow Manager



\## Panoramica



ServiceFlow Manager utilizza MongoDB come database principale.



MongoDB organizza i dati in collection. Ogni collection contiene documenti in formato simile a JSON.



Le collection principali del progetto sono:



\- users;

\- clients;

\- service\_requests;

\- activity\_logs.



\---



\## Collection: users



La collection users contiene gli utenti dell'applicazione.



Esempio campi principali:



\- username;

\- password\_hash;

\- role;

\- is\_active;

\- created\_at;

\- updated\_at.



\### Significato campi



username:

Identifica l'utente nel sistema.



password\_hash:

Contiene la password in forma hashata. La password originale non viene salvata in chiaro.



role:

Definisce il ruolo dell'utente.



Valori principali:



\- admin;

\- operator;

\- technician.



is\_active:

Indica se l'utente può accedere all'applicazione.



Se is\_active è False, il login viene bloccato.



created\_at:

Data di creazione dell'utente.



updated\_at:

Data ultimo aggiornamento.



\---



\## Collection: clients



La collection clients contiene i clienti o aziende gestite dal sistema.



Esempio campi principali:



\- client\_code;

\- name;

\- phone;

\- email;

\- address;

\- notes;

\- is\_active;

\- created\_at;

\- updated\_at.



\### Significato campi



client\_code:

Codice univoco del cliente.



name:

Nome cliente o azienda.



phone:

Numero di telefono.



email:

Email del cliente.



address:

Indirizzo del cliente.



notes:

Note operative sul cliente.



is\_active:

Indica se il cliente è attivo.



Se is\_active è False, il sistema blocca la creazione di nuove richieste per quel cliente.



created\_at:

Data di creazione cliente.



updated\_at:

Data ultimo aggiornamento.



\---



\## Collection: service\_requests



La collection service\_requests contiene le richieste di intervento.



Esempio campi principali:



\- request\_code;

\- client\_code;

\- title;

\- description;

\- priority;

\- status;

\- created\_by;

\- assigned\_to;

\- created\_at;

\- updated\_at.



\### Significato campi



request\_code:

Codice univoco della richiesta.



client\_code:

Codice del cliente collegato alla richiesta.



title:

Titolo breve del problema.



description:

Descrizione più dettagliata del problema.



priority:

Priorità della richiesta.



Valori possibili:



\- LOW;

\- MEDIUM;

\- HIGH;

\- URGENT.



status:

Stato della richiesta.



Valori principali:



\- NEW;

\- ASSIGNED;

\- IN\_PROGRESS;

\- COMPLETED;

\- CANCELLED.



created\_by:

Utente che ha creato la richiesta.



assigned\_to:

Tecnico a cui è assegnata la richiesta.



created\_at:

Data di creazione richiesta.



updated\_at:

Data ultimo aggiornamento.



\---



\## Collection: activity\_logs



La collection activity\_logs contiene lo storico delle azioni rilevanti.



Esempio campi principali:



\- entity\_type;

\- entity\_code;

\- action;

\- performed\_by;

\- details;

\- created\_at.



\### Significato campi



entity\_type:

Tipo di entità coinvolta.



Esempio:



\- service\_request.



entity\_code:

Codice dell'entità coinvolta.



Esempio:



\- codice richiesta.



action:

Azione eseguita.



Esempi:



\- REQUEST\_CREATED;

\- REQUEST\_ASSIGNED;

\- STATUS\_CHANGED.



performed\_by:

Utente che ha eseguito l'azione.



details:

Dettagli aggiuntivi sull'azione.



created\_at:

Data in cui l'azione è stata registrata.



\---



\## Indici database



Il progetto crea indici per migliorare coerenza e ricerca dei dati.



Esempi di campi che possono avere indice:



\- username;

\- client\_code;

\- request\_code;

\- entity\_code.



Gli indici aiutano a evitare duplicati e rendono più efficiente la ricerca.



\---



\## Relazioni logiche tra dati



MongoDB non usa relazioni rigide come un database SQL, ma il progetto gestisce relazioni logiche tramite codici.



Esempi:



\- service\_requests.client\_code collega una richiesta a un cliente;

\- service\_requests.assigned\_to collega una richiesta a un tecnico;

\- activity\_logs.entity\_code collega un evento a una richiesta.



\---



\## Regole principali sui dati



Il sistema applica alcune regole:



\- non creare utenti con username duplicato;

\- non creare clienti con codice duplicato;

\- non creare richieste con codice duplicato;

\- non creare richieste per clienti non attivi;

\- non assegnare richieste a tecnici non attivi;

\- non permettere workflow di stato non validi.

