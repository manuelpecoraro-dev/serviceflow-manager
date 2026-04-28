\# Workflow - ServiceFlow Manager



\## Panoramica



Il workflow principale del progetto riguarda la gestione delle richieste di intervento.



Una richiesta nasce, viene assegnata a un tecnico, viene presa in lavorazione e infine viene completata.



\---



\## Stati richiesta



Gli stati principali sono:



\- NEW;

\- ASSIGNED;

\- IN\_PROGRESS;

\- COMPLETED;

\- CANCELLED.



\---



\## Significato degli stati



\### NEW



La richiesta è stata creata ma non è ancora stata assegnata a un tecnico.



\### ASSIGNED



La richiesta è stata assegnata a un tecnico.



\### IN\_PROGRESS



Il tecnico ha preso in carico la richiesta e la sta lavorando.



\### COMPLETED



La richiesta è stata completata.



\### CANCELLED



La richiesta è stata annullata.



\---



\## Flusso principale



Il flusso corretto è:



NEW → ASSIGNED → IN\_PROGRESS → COMPLETED



\---



\## Regole di transizione



Il tecnico può aggiornare solo le richieste assegnate a lui.



Il tecnico può eseguire questi passaggi:



\- ASSIGNED → IN\_PROGRESS;

\- IN\_PROGRESS → COMPLETED.



Il sistema blocca passaggi non validi, ad esempio:



\- ASSIGNED → COMPLETED;

\- COMPLETED → IN\_PROGRESS;

\- CANCELLED → IN\_PROGRESS.



\---



\## Creazione richiesta



Una richiesta può essere creata solo se:



\- il cliente esiste;

\- il cliente è attivo;

\- il titolo rispetta la lunghezza minima;

\- la priorità è valida.



\---



\## Assegnazione richiesta



Una richiesta può essere assegnata solo se:



\- la richiesta esiste;

\- la richiesta non è completata;

\- la richiesta non è annullata;

\- il tecnico esiste;

\- il tecnico ha ruolo technician;

\- il tecnico è attivo.



\---



\## Aggiornamento stato



Un tecnico può aggiornare lo stato solo se:



\- la richiesta è assegnata a lui;

\- la richiesta non è già completata;

\- la richiesta non è annullata;

\- il nuovo stato rispetta le transizioni consentite.



\---



\## Activity log



Ogni evento importante viene registrato nello storico.



Eventi tracciati:



\- creazione richiesta;

\- assegnazione richiesta;

\- cambio stato richiesta.



Questo permette di ricostruire la storia operativa della richiesta.



\---



\## Alert operativi



Il report può evidenziare situazioni anomale.



Esempio:



\- tecnico disattivato con richieste ancora aperte.



Questa informazione aiuta un responsabile a riassegnare il lavoro in modo corretto.



\---



\## Obiettivo del workflow



Il workflow serve a evitare confusione operativa.



Senza regole, una richiesta potrebbe essere completata direttamente senza essere mai lavorata.



Con un workflow controllato, il sistema rende il processo più ordinato, tracciabile e vicino a un gestionale reale.

