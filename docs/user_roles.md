\# User Roles - ServiceFlow Manager



\## Panoramica



ServiceFlow Manager utilizza un sistema di ruoli per controllare cosa può fare ogni utente.



I ruoli principali sono:



\- admin;

\- operator;

\- technician.



Ogni ruolo ha permessi differenti.



\---



\## Admin



L'admin è l'utente con il livello più alto di accesso.



Può:



\- gestire utenti;

\- creare utenti;

\- visualizzare utenti;

\- disattivare utenti;

\- gestire clienti;

\- creare clienti;

\- modificare clienti;

\- disattivare clienti;

\- gestire richieste di intervento;

\- assegnare richieste a tecnici;

\- visualizzare interventi assegnati;

\- consultare report operativi.



L'admin è pensato per rappresentare un responsabile o supervisore.



\---



\## Operator



L'operator è l'utente operativo.



Può:



\- gestire clienti;

\- creare clienti;

\- visualizzare clienti;

\- modificare clienti;

\- disattivare clienti;

\- creare richieste di intervento;

\- visualizzare richieste;

\- assegnare richieste a tecnici attivi;

\- visualizzare lo storico delle richieste.



Non può:



\- gestire utenti;

\- disattivare utenti;

\- visualizzare report;

\- aggiornare lo stato degli interventi come tecnico.



L'operator rappresenta una persona che riceve richieste e le organizza.



\---



\## Technician



Il technician è il tecnico che esegue gli interventi.



Può:



\- visualizzare gli interventi assegnati;

\- aggiornare lo stato dei propri interventi.



Non può:



\- gestire utenti;

\- gestire clienti;

\- creare richieste;

\- assegnare richieste ad altri tecnici;

\- visualizzare report;

\- modificare richieste non assegnate a lui.



Il technician rappresenta chi lavora sulle attività assegnate.



\---



\## Blocco utenti non attivi



Ogni utente ha un campo is\_active.



Se is\_active è False:



\- l'utente non può effettuare login;

\- il tecnico non può ricevere nuove richieste;

\- il suo eventuale workload aperto può essere segnalato nel report.



\---



\## Gestione permessi



I permessi vengono controllati tramite la funzione has\_permission.



Ogni voce del menu principale viene mostrata solo se il ruolo dell'utente ha il permesso corretto.



Esempio:



\- admin vede il menu gestione utenti;

\- operator non vede il menu gestione utenti;

\- technician vede solo gli interventi assegnati.



\---



\## Obiettivo del sistema ruoli



Il sistema ruoli serve a:



\- proteggere funzionalità sensibili;

\- evitare errori operativi;

\- separare le responsabilità;

\- simulare un'applicazione aziendale reale.



In un gestionale reale, non tutti gli utenti devono poter fare tutto.

