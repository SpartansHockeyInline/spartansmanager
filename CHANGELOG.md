# Spartans Manager — Changelog

---

## v6.12.3 · Dicembre 2026

### Novità — Amministrazione
- **📥 Esporta per metodo** (tab Prima nota): scarica un CSV con tutte le entrate e uscite, raggruppate per metodo di pagamento. Per ogni metodo: movimenti in ordine di data (data, tipo, descrizione, categoria, atleta, importo in colonna Entrata o Uscita), totale e saldo; in fondo totale e saldo generali. Rispetta i filtri Dal/Al e Atleta della Prima nota.
- Formato pensato per Excel in italiano: separatore `;`, virgola decimale, UTF-8 con BOM. Metodi uguali scritti diversamente (es. «contanti»/«Contanti») finiscono nello stesso gruppo; senza metodo → «Non indicato». Le celle che iniziano con `= + - @` sono precedute da un apostrofo per non essere eseguite come formule.
- Nessuna modifica al formato dati, solo lettura.
- Limiti: un unico file con i gruppi in sequenza (non un foglio per metodo); «Bonifico» e «Bonifico bancario» restano gruppi distinti.

---

## v6.12.2 · Dicembre 2026

### Fix — Dashboard
- **Scadenze imminenti**: nella card comparivano anche gare e attività del calendario. Ora, oltre a tessere, visite, assicurazioni, formazione safeguarding e contratti sponsor, mostra solo gli eventi di tipo «Scadenza» (promemoria e pagamenti da fare/incassare). Gare e attività restano in «Prossimi eventi»; le quote mensili/associative restano nella card «Quote mensili arretrate».
- Nessuna modifica al formato dati. Un pagamento da ricordare va inserito come «Scadenza» (Calendario → + Scadenza); se era stato inserito come «Attività» non compare più nella card.

---

## v6.12.1 · Dicembre 2026

### Fix — Modulo H2
- **Pulsante «Modulo H2» nel dettaglio gara (Calendario)**: apriva sempre il vecchio modulo vuoto. Ora, se in Campionati esiste un modulo salvato collegato a quella gara (`eventoId`), apre quello; altrimenti resta il comportamento precedente.
- **Campo «Partita»**: scegliendo la gara nel modulo H2 (Campionati) si compila col titolo della gara del calendario; resta modificabile a mano.
- Nessuna modifica al formato dati. I moduli già salvati non cambiano: per aggiornare «Partita» in uno vecchio, riscegli la gara o scrivilo a mano.

---

## v6.12.0 · Dicembre 2026

### Novità — Gare
- **⏱️ Gestione gara FISR**: nel dettaglio di una gara, un pulsante apre in una nuova scheda (`noopener`) la piattaforma federale per la gestione della partita da parte del cronometrista. Nessuna credenziale è salvata o inviata dall'app.
- **Risultato e marcatori**: nuovi campi facoltativi della gara (`golNoi`, `golAvv`, `marcatori`), inseriti a mano a partita finita e mostrati nel dettaglio (verde/rosso/giallo per vittoria/sconfitta/pareggio). Campo vuoto = non inserito (mai 0 implicito); nelle voci che non sono gare vengono rimossi.
- Compatibilità: le gare esistenti restano identiche (nessuna migrazione); in modifica gli altri campi si conservano.
- Limiti: il risultato non si importa dalla piattaforma FISR (non ha API pubbliche); non esistono ancora statistiche aggregate su risultati e marcatori.

---

## v6.11.1 · Dicembre 2026

### Novità e fix — Modulo H2
- **Logo Skate Italia** in testa al modulo (immagine JPEG incorporata di circa 10 KB, tratta dal modulo ufficiale che la federazione distribuisce alle società), anche nella stampa/PDF.
- **Fix**: nella riga di un atleta già scelto, il menu «Cognome» mostrava «Cognome Nome» e il nome compariva due volte. Ora mostra solo il cognome; l'elenco degli altri atleti disponibili resta con nome completo.

---

## v6.11.0 · Dicembre 2026

### Novità — Sezione «Campionati» e modulo H2 Skate Italia 2026/27
- Nuova voce di menu **Campionati** e nuova raccolta `DB.campionati`: `{id,nome,corsoId,corsoNome,manifestazione,serie,girone,note,moduli:[...]}`. Parte vuota; nessuna migrazione.
- Ogni modulo H2 salva solo le scelte (data, ora, avversaria, impianto, righe atleti con ruolo/maglia/C-VC, tecnici e dirigenti). Cognome, nome, tipo e numero documento, matricola (`tesseraFisr`), società, città, codice e colori divisa sono letti al momento dall'anagrafica e da «La mia struttura»: una correzione in anagrafica si riflette nei moduli.
- Il modulo a schermo riproduce l'impaginazione ufficiale (15 righe atleti, 7 ruoli tecnici/dirigenti, firme e avvertenze). Pulsanti 🪪 e 🏥 aprono il documento di riconoscimento e il certificato di visita presi dall'anagrafica (link Drive o file PDF/immagine allegato); ⚠️ segnala documento, matricola, tessera o visita mancanti/scaduti.
- Precompilazione da una gara del calendario (avversaria, struttura, convocati). La località è quella dell'avversaria se la struttura è sua, quella dell'ASD se è un nostro impianto.
- **Stampa / Salva PDF**: apre una pagina A4 senza pulsanti né campi e usa la finestra di stampa del browser («Salva come PDF» o stampa delle copie). Nessuna libreria aggiunta.
- «La mia struttura»: nuovi campi `codiceFisr`, `divisaMaglie`, `divisaPantaloni`.
- Guida in-app: nuove voci «Compilare il modulo H2 dei campionati» e «Codice FISR e colori della divisa».
- Limiti: il vecchio pulsante «Modulo H2» nel dettaglio gara resta invariato (layout non ufficiale); il logo Skate Italia non è riprodotto; massimo 15 atleti per modulo come nel modulo ufficiale; come sempre dopo l'aggiornamento riaprire l'app su tutti i dispositivi prima di salvare.

---

## v6.10.0 · Dicembre 2026

### Novità — Sezione «Avversari» e collegamento alle gare
- Nuova voce di menu **Avversari** (gruppo Struttura) e nuova raccolta `DB.avversari`: `{id,nome,citta,web,note,responsabili:[{id,nome,ruolo,tel,email}],strutture:[{id,nome,indirizzo,note}]}`. È separata da `DB.corsi` e `DB.impianti` e parte vuota. Ricerca di sezione e ricerca globale comprendono responsabili e strutture.
- Nelle **gare** due menu facoltativi, avversaria e struttura di gara (strutture dell'avversaria o nostri impianti): scegliendo la struttura il campo «Luogo» diventa «nome, indirizzo» e resta modificabile. Nuovi campi evento, solo per `tipo==='gara'`: `avversarioId`, `avversarioNome`, `strutturaId`, `strutturaNome`. Nessuna migrazione: le gare esistenti restano come sono.
- Il dettaglio evento mostra l'avversaria. Nelle righe toccate, titolo, ora, luogo, squadra e note passano da `htmlTesto()`; escapato il luogo anche nelle altre viste modificate.
- Sincronizzazione Google Calendar invariata: dell'anagrafica avversari esce solo ciò che finisce nel luogo (nome e indirizzo della struttura); i contatti dei responsabili non vengono inviati.
- Guida in-app: nuove voci «Gestire le società avversarie» e «Collegare una gara ad avversaria e struttura».
- Limiti: se si modifica l'indirizzo in anagrafica, le gare già salvate non si aggiornano; il titolo della gara non viene compilato in automatico; l'aggiornamento in tempo reale tra dispositivi scatta solo se cambia il numero di atleti o di eventi (comportamento preesistente), quindi dopo aver inserito le avversarie ricaricare l'app sugli altri dispositivi prima di salvarvi qualcosa.

---

## v6.9.8 · Novembre 2026

### Novità — Più macrogruppi per atleta
- **Causa del limite**: ogni atleta aveva un solo campo `macrogruppoId`, scelto da un menu a scelta singola.
- Nella scheda atleta il menu è sostituito da caselle di spunta; nuovo campo `macrogruppiIds` (array), letto tramite **`getMacrogruppiSocio()`**. Filtro e conteggio degli atleti per macrogruppo lo usano.
- Compatibilità: nessuna migrazione. I dati precedenti (solo `macrogruppoId`) restano validi; al salvataggio `macrogruppoId` contiene il primo macrogruppo scelto e `macrogruppoNome` i nomi separati da virgola.
- Guida in-app: nuova voce «Assegnare un atleta a più macrogruppi».
- Limiti: un dispositivo con una versione precedente ancora aperta, se salva la scheda di un atleta, ne conserva un solo macrogruppo: ricaricare l'app su tutti i dispositivi dopo l'aggiornamento.

---

## v6.9.7 · Novembre 2026

### Novità — Documento su carta intestata
- Nuova card **«📝 Documento su carta intestata»** in Genera documenti: oggetto e destinatario facoltativi, luogo (vuoto = città dell'ASD), data (vuota = `oggiLocale()`), editor `contenteditable` con barra di formattazione (grassetto, corsivo, sottolineato, elenchi, allineamento, togli formato) tramite **`docLiberoCmd()`**.
- **`apriDocumentoLibero()`** apre una nuova finestra (come Prima nota e Rendiconto) con carta intestata: logo da `DB.struttura.logo` (solo data URL immagine png/jpg/gif/webp), nome, indirizzo, contatti (tel., email, PEC, sito), C.F./P.IVA; in fondo il timbro (**`timbroAsdSvg()`**, stesso disegno dei `modulo_*.html` ma con valori escapati) e la riga di firma del Presidente (`trovaConsigliere('Presidente')`, con fallback a `struttura.presidente`). Pulsante «Stampa / Salva PDF», A4 con `@page` come gli altri documenti.
- Sicurezza: **`pulisciHtmlDocLibero()`** tiene solo `b/i/u/div/br/ul/ol/li` e l'allineamento, toglie script, stili, immagini, form e simili e riduce a testo tutti gli altri tag; **`docLiberoIncolla()`** incolla solo testo semplice. Tutti i dati dell'ASD passano da `htmlTesto()`.
- Nessuna modifica al formato di `DB` e nessuna scrittura su Firebase: il testo resta solo nell'editor finché la pagina è aperta (pulsante «🗑️ Svuota» per ricominciare).
- Guida in-app: nuova voce «Scrivere un documento su carta intestata».

---

## v6.9.6 · Novembre 2026

### Novità — Apri i documenti collegati con un clic
- **`initPulsantiApriLink()`** (chiamata da `renderAll`) affianca un pulsante «↗️ Apri» ai campi in `CAMPI_LINK_DOCUMENTO`: `m-s-visita-allegato`, `m-st-visita-allegato`, `m-s-iscrizione-allegato`, `m-s-privacy-allegato`, `m-sp-contratto-allegato`, `m-st-safeg-allegato`, `m-s-doc-drive-url`, `doc-new-link`. Il valore è letto al clic, quindi funziona anche con i campi riempiti dal codice.
- **`linkApribile()`** accetta `http(s)://…` e indirizzi senza protocollo (`www.`, `drive.google.com`, `docs.google.com`); un nome file semplice non è apribile e mostra un avviso. **`apriLinkDocumento()`** usa `window.open(…,'_blank','noopener')`.
- Percorso iscrizione: «apri documento» solo per link validi, altrimenti testo (escapato con `htmlTesto()`); i link Drive del tab Documenti hanno `rel="noopener"`.
- Limite: l'apertura nell'app di Drive dipende dal sistema (Android); da un'app installata (WebAPK) il link esterno può aprirsi nel browser integrato.

---

## v6.9.5 · Novembre 2026

### Fix — Visita medica e reimport da Google Form
- **Causa**: nel ramo «atleta già presente» di `importFromCSV()` i campi `visitaTipo`, `visitaScad`, `visitaMedico` (e maglia, allergie, farmaci, altezza, peso, taglie, dati genitori) erano riassegnati con `g(cols,…)`, che restituisce `''` per cella vuota o colonna assente. Il modulo non raccoglie la visita (si inserisce nel tab Sanitario), quindi ogni reimport la azzerava.
- **Fix**: dopo aver costruito l'oggetto aggiornato, ogni campo rimasto `''` recupera il valore esistente. Il CSV sovrascrive solo con valori non vuoti.
- Non copre: svuotare un campo dal form e reimportare non lo svuota più nell'app (va fatto dalla scheda).

---

## v6.9.4 · Novembre 2026

### Fix — Comunicati FISR
- **Causa 1 — proxy CORS non più utilizzabili**: `corsproxy.io` risponde 401 e richiede una chiave API a pagamento; `api.allorigins.win` e `api.codetabs.com` vanno in timeout (verificato dal browser, 12 s). `fetchFisrHtml` falliva sempre → messaggio «collegati direttamente a fisr.it».
- **Causa 2 — stagione 2026/27 assente**: `FISR_STAGIONI` e `FISR_STAGIONI_CAMPIONATI` finivano alla 2025/26 (il sito ha già `621-2026-27` e `622-2026-27`), e il controllo all'avvio (`checkNuoviComunicatiFisr`, badge e card Dashboard) aveva `'2025-26'` scritto a mano.
- **Nuovo job** `.github/workflows/fisr-comunicati.yml` + `.github/scripts/fisr_comunicati.mjs` (Node 20, ogni 2 ore, a mano, e a ogni push che tocca lo script): scopre le stagioni dalle pagine indice del sito, rilegge le 2 più recenti di ogni categoria (e quelle mai scaricate), e scrive `fisr-comunicati.json` **solo se i dati cambiano** (commit `[skip ci]` del bot). Il parser è quello dell'app, estratto a runtime da `index.html` (`caricaParser`): una sola logica. Se una pagina torna vuota o in errore si conservano i dati precedenti; se nulla è scaricabile il job fallisce in modo visibile.
- **App**: `leggiFisrFile()` e `ottieniComunicatiFisr()` leggono il file dal proprio sito (nessun CORS) e usano i proxy solo come ripiego; un link personalizzato diverso da quello del job ha la precedenza. `fisrStagioniAttive(categoria)` unisce mappe + stagioni del file + custom; `fisrStagioneRecente()` sostituisce i `'2025-26'` fissi. «Aggiorna» rilegge sempre il file.
- **Segnalibro per stagione**: `DB.fisrLetture[cat][uid]` ora salva anche `stagione`; i segnalibri precedenti (senza stagione) valgono per la 2025-26. «Letto anche da» mostra solo i lettori della stessa stagione.
- **Dashboard**: `_aggiornaNuoviFisrDashboard` non segnala «nuovi» quando l'elenco non ha nessun comunicato in comune con la cache (cambio stagione).
- Limite noto: la stagione 2013/14 ha un URL non-categoria e non viene scoperta dal job; resta nelle mappe dell'app (solo ripiego proxy).
- Guida: nuova voce «Come arrivano i comunicati FISR e perché possono tardare», aggiornata «Aggiungere una nuova stagione sportiva».

---

## v6.9.3 · Novembre 2026

### Novità — Sincronizzazione Google Calendar
- **Compleanni anonimi** (`.github/scripts/sync_calendario.py`): nuovo tipo `compleanni` (🎂, colore 3). `compleanni_anagrafiche()` ricava dalle anagrafiche `soci` e `staff` (già lette dal job) un evento «N compleanni» per ogni giorno in cui ne cade almeno uno, nella finestra mobile oggi → oggi+365 giorni. Chiave evento `b|AAAA-MM-GG`, quindi un cambio di numero aggiorna l'evento esistente. Nessun nome nel titolo né nelle note (il repository e i log Actions sono pubblici, i dati dei minori restano nell'app).
- Conta come la Dashboard: tutti i soci e lo staff con una data di nascita, inattivi compresi; il 29/02 negli anni non bisestili cade il 1/03. Senza promemoria, evento non bloccante (`transparent`).
- Casella «🎂 Compleanni (solo il numero, senza nomi)» in *La mia struttura* (`gcalTipi.compleanni`). Il tipo è attivo per impostazione predefinita, anche dove la chiave non è ancora salvata.
- Guida: aggiornata la voce «Sincronizzazione Google Calendar».

---

## v6.9.2 · Novembre 2026

### Novità — Filtro visita medica in Anagrafiche
- **Nuovo select `filter-visita`** nella barra filtri di Anagrafiche (visibile anche su mobile, dove la colonna «Visita» resta nascosta), con valori `agonistica`, `no-agonistica`, `non-agonistica`, `valida-senza-tipo`, `scaduta`, `mancante`.
- **Helper `statoVisitaSocio(s)`**: `mancante` se manca `visitaScad`; `scaduta` se `_giorniA(visitaScad) < 0`; altrimenti in base a `visitaTipo` (`agonistica`, `non-agonistica`, o `valida-senza-tipo` se vuoto). `no-agonistica` include tutto tranne `agonistica`.
- **`renderSoci`** riceve `visitaFilter` come settimo parametro con default letto dal select, così il filtro resta coerente anche quando `renderSoci()` viene richiamata senza argomenti (dopo un salvataggio). `applyFilters` lo passa, `resetFilters` lo azzera.
- Il badge ✓/✗ della colonna «Visita» non è cambiato: indica ancora solo se la scadenza è valida, senza distinguere il tipo.
- Guida: nuova voce «Filtrare per visita medica agonistica».

---

## v6.9.1 · Novembre 2026

### Novità — Verbale Assemblea dei soci (versione standard)
- **`modulo_verbale_assemblea.html` reso generico**: titolo e testo dipendono dal tipo (`ordinaria` / `straordinaria`); il payload non ha più `modifiche`, `mandato`, `rif`, `discussione` ma un array `punti` (`titolo`, `vigente`, `testo`, `note`, `novoto`, `fav`, `con`, `ast`) e il flag `varie`.
- **Card «Verbale Assemblea dei soci»** (`va-tipo`, repeater `.va-punto`, `vaAddPunto`/`vaRemovePunto`): ogni punto ha titolo, testo vigente facoltativo, testo proposto/contenuto, note e voti; «Solo comunicazione» nasconde i voti e il verbale scrive che l'assemblea ne prende atto.
- **Regole configurabili**: quorum 1ª/2ª convocazione liberi (vuoto = nessuna verifica; `vaTipoChange()` imposta 2/3 e 1/3 per la straordinaria, vuoti per l'ordinaria) e campo `maj` con tre regole (`presenti`: favorevoli > metà dei presenti; `votanti`: favorevoli > contrari; `duetzi`: favorevoli ≥ 2/3 dei presenti), tabella `MAGGIORANZE` nel modulo.
- **Importazione dal CD** (`vaImportaDaCD`): le modifiche diventano punti «Modifica <articolo>» con vigente e proposto.
- Controlli invariati: quorum costitutivo bloccante, conferma se favorevoli + contrari + astenuti ≠ presenti, conferma se il preavviso è insufficiente.
- Guida: voce «Verbale dell'assemblea dei soci» al posto di quella dedicata alla sola modifica statuto.

---

## v6.9.0 · Novembre 2026

### Novità — Verbale Assemblea straordinaria
- **Nuovo modulo `modulo_verbale_assemblea.html`** e nuova card «Verbale Assemblea straordinaria dei soci» in Genera documenti (`apriVerbaleAssemblea()` in `index.html`). Pensato per documentare, a assemblea avvenuta, l'approvazione delle modifiche dello statuto proposte dal CD (verbale `modificaStatuto`).
- **Campi**: data, convocazione (prima/seconda, con ora della prima andata deserta), luogo, data delibera CD e avviso con modalità, presidente e segretario (precompilati da «La mia struttura»), aventi diritto, presenti totali e deleghe, quorum (frazioni modificabili, default 2/3 e 1/3), elenco presenti, motivo, modifiche ripetibili (articolo, vigente, proposto, favorevoli/contrari/astenuti), voti sul mandato al Presidente, discussione, ora di chiusura.
- **Quorum costitutivo**: se `presenti × b < aventi × a` per la frazione `a/b` della convocazione scelta, l'app blocca la generazione e indica il numero minimo di presenti. Il modulo stampa comunque un avviso se il quorum non risulta raggiunto.
- **Esito calcolato**: una proposta è «approvata» se i favorevoli superano la metà dei presenti, altrimenti «non approvata». Conferma se favorevoli + contrari + astenuti ≠ presenti, o se il preavviso tra avviso e assemblea è inferiore al minimo.
- **Importazione dal CD**: `apriVerbaleCD()` salva in `localStorage` (`sm_ultimeModificheStatuto`, con try/catch) modifiche e date dell'ultimo verbale `modificaStatuto`; `vaImportaDaCD()` le riversa nel form. Funziona solo sullo stesso dispositivo.
- **Fix payload verbali**: il link a `modulo_verbale_cd.html` e `modulo_verbale_assemblea.html` passa ora `encodeURIComponent(encoded)`. Il base64 contiene `+`, che `URLSearchParams` legge come spazio: con certi testi il JSON risultava alterato («Impossibile leggere i dati del verbale»). I moduli leggono già con `URLSearchParams.get`, quindi non cambiano.
- **`initGeneraDocumenti`**: aggiunge la prima riga di modifica e precompila presidente/segretario solo se vuoti e non modificati a mano, così una compilazione in corso non viene azzerata dalle sincronizzazioni.
- Guida: nuova voce «Verbale dell'assemblea straordinaria (modifica statuto)».

---

## v6.8.1 · Novembre 2026

### Fix — Quote mensili arretrate
- **`getStatoPagamentoMensile`**: il totale pagato filtrava le entrate con `new Date(e.data) >= inizioComplessivo` (confronto per giorno). Un incasso datato prima dell'inizio del primo abbonamento (es. pagato il 29/10, piano dal 30/10) veniva scartato: `totalePagato = 0` e gli arretrati risultavano di un mese in più (caso Emilia e Ines Damato: «2 mesi» invece di 1). Ora il confronto è per mese (`e.data.slice(0,7) >= abbonamentiAtleta[0].inizio.slice(0,7)`) e `inizioComplessivo` è stato rimosso.

### Novità — Atleti inattivi
- **Nuovi helper** `isSocioInattivo(s)` e `getAtletiCorsoAttivi(corsoId)`.
- **Presenze**: `loadPresenze` e `salvaPresenze` usano solo atleti non inattivi (prima `salvaPresenze` scriveva `false` anche per gli inattivi). `renderStoricoPresenze` (totale sessione, presenti, media, «Atleti nel corso»), `_getPresenzeStats` (report, classifica, alert) ed `esportaPresenze` escludono gli inattivi.
- **`_getPresenzeStats`**: le sessioni valide di un atleta sono quelle successive al suo ingresso in cui è presente a registro (`presenze[chiave][socioId] !== undefined`). Le sessioni salvate mentre era inattivo non lo contengono e non diventano assenze al rientro. Le assenze già registrate prima dell'inattività restano.
- **Badge Anagrafiche** (`updateBadges`): conta atleti/amatori con stato diverso da «Inattivo». «Visualizzati» in tabella e «Soci totali» in Dashboard non cambiano.
- Guida: aggiornate «Stato pagamenti mensili in tabella» e «Sospeso vs Inattivo», nuova voce «Atleti inattivi nelle presenze».

---

## v6.8.0 · Novembre 2026

### Novità — Verbale Consiglio Direttivo
- **Nuova tipologia `modificaStatuto`** nel generatore verbali (`VERBALE_CAMPI_TIPO.modificaStatuto` in `index.html`, `TEMPLATES.modificaStatuto` in `modulo_verbale_cd.html`): esame di un rilievo (es. RASD), approvazione con votazioni separate delle proposte di modifica dello statuto, indizione dell'assemblea straordinaria.
- **Campi**: motivo/riferimento, rilievi (uno per riga), premessa facoltativa su riunione precedente, luogo/modalità della riunione, articoli da citare, elenco ripetibile di modifiche (articolo, testo vigente, testo proposto), dati assemblea (data, ore 1ª e 2ª convocazione, luogo, data invio avviso, preavviso minimo, quorum).
- **Controllo preavviso** in `apriVerbaleCD`: se i giorni tra invio avviso e assemblea sono meno del preavviso minimo, `confirm()` prima di generare.
- **`build()`**: `odg` può essere un array (più punti, con «Varie ed eventuali» sempre in coda); il template può dichiarare `esitoProprio:true` per sopprimere l'esito globale finale; `campi.luogoRiunione` sostituisce «presso la sede sociale…» se valorizzato. Estratta `esitoVotoHtml(membri)`, senza cambiare il testo degli altri tipi.
- **Perimetro**: il verbale CD è una proposta; la modifica è efficace solo con l'assemblea straordinaria. Il verbale riporta sempre la data di redazione effettiva; la premessa su una riunione precedente è solo testo libero compilato dall'utente.
- Guida: nuova voce «Verbale di modifica dello statuto (rilievi RASD)»; label del tipo «Altro» senza più «modifiche statuto».

---

## v6.7.1 · Ottobre 2026

### Novità — Contratti
- **PEC dell'ASD nei contratti**: `struttura.pec` viene passata come parametro `asdPec` a `modulo_contratto_sponsor.html` (riga «PEC» nel blocco «Dati dell'Associazione», nascosta se vuota) e a `modulo_cocoo_sportivo.html` (", PEC …" nel paragrafo delle parti, assente se vuota).
- Nel co.co.co. `asdPec` è aggiunto solo alla chiamata del contratto, non all'oggetto `ps` condiviso con gli altri moduli: la PEC non compare in documenti che non la prevedono.
- Il Codice SDI non è riportato in nessun contratto. Il timbro dell'associazione non è modificato.
- Guida e nota nel form «La mia struttura» aggiornate.

---

## v6.7.0 · Ottobre 2026

### Novità — La mia struttura
- **Codice SDI e PEC dell'associazione**: nuovi campi `struttura.codiceSdi` e `struttura.pec` (id `s-codice-sdi`, `s-pec`), caricati/salvati con gli altri dati struttura. Facoltativi.
- **Validazione al salvataggio** (`saveStruttura`): Codice SDI = 7 caratteri `[A-Z0-9]`, spazi rimossi e maiuscolo forzato; PEC = indirizzo email valido. Se un campo non è valido il salvataggio si ferma con un avviso e non scrive nulla.
- **Perimetro**: servono per ricevere le fatture dei fornitori e non entrano nell'XML FatturaPA emesso, dove `CodiceDestinatario` e `PECDestinatario` riguardano il cessionario/committente (lo sponsor, già gestito nella scheda sponsor). Nessuna modifica a `generaXmlFatturaPA` né a `validaFatturaXml`.
- Guida: nuova voce «Codice SDI e PEC dell'associazione».

---

## v6.6.0 · Ottobre 2026

### Novità — Sincronizzazione con Google Calendar
- **Job** `.github/workflows/sync-calendario.yml` (cron orario + avvio manuale con `simula` di default) che esegue `.github/scripts/sync_calendario.py`: legge `spartans/data/struttura` e `spartans/data/eventi` da Firebase con un account di servizio di **sola lettura** (`FIREBASE_SA_JSON`) e allinea un calendario Google con un secondo account di servizio (`GOOGLE_SA_JSON`). Sincronizza **tutti** gli eventi dei tipi abilitati, allenamenti automatici compresi.
- **Impostazioni** in *La mia struttura*: `struttura.gcalAttivo`, `gcalId`, `gcalTipi{gara,allenamento,attivita,scadenza}` (default tutti attivi).
- **Id stabili**: id Google = `sm` + base32hex(sha1(chiave)); chiave = `e|<id>` per gli eventi manuali, `a|<autoCorsoId>|<data>|<ora>` per gli allenamenti automatici (che l'app rigenera con id nuovi a ogni modifica del corso). Nessuno stato da conservare, job idempotente.
- **Diff per impronta**: ogni evento porta `extendedProperties.private.h`; si scrive solo se cambia. Il job tocca solo eventi con `spartans=1`.
- **Sicurezza**: non cancella mai eventi già passati; STOP se il database sembra vuoto o le cancellazioni superano 25 / metà; `FORZA=1` per scavalcare. I log (pubblici) contengono solo conteggi.
- **Promemoria**: scadenze 7 e 1 giorno prima (popup + email), gare/attività 1 giorno prima, allenamenti nessuno, completate nessuno e grigie. Orari in Europe/Rome.
- Retry con attesa crescente su 429/5xx/limiti di frequenza; 409 su id già usato (evento cancellato in passato) → PATCH `status: confirmed`.
- **Scadenze delle anagrafiche** (`tipo` sync `documenti`, `gcalTipi.documenti`, default attivo): il job legge anche `soci`, `staff`, `sponsor` e riproduce le scadenze della dashboard (`tesseraAsdScad`, `tesseraFisrScad`, `visitaScad`, `assicurazioneScad`, `safegScad`, `contratto.scadenza`). Un evento giornata intera per (categoria, campo, giorno) con il numero di persone, **mai i nominativi** (dati personali/sanitari anche di minori): titolo «Visita medica: 3 atleti in scadenza». Solo date da oggi in avanti; se una scadenza viene rinnovata l'evento si aggiorna o sparisce (futuro). Promemoria come le scadenze (7 e 1 giorno prima). Chiave sync `d|<raccolta>|<campo>|<data>`.

### Correzioni
- **Giorni alla scadenza** (tessere/visite/assicurazioni in `scadColor`, badge visita atleti, abbonamenti in amministrazione e avvisi, scadenze imminenti della dashboard, contratti sponsor): il conteggio usava `new Date('YYYY-MM-DD') - now` (mezzanotte UTC), quindi in Italia nel pomeriggio una scadenza di oggi dava «Scaduta 1gg fa» e una di domani «Oggi!». Ora tutti i punti usano `_giorniA()` (data locale). `_giorniA()` accetta anche una data con ora (`slice(0,10)`).
- **Visita medica valida fino al giorno di scadenza compreso**: `visitaOk`/`visitaValida` (checklist atleta, tabella atleti, percorso iscrizione) erano `data > ora corrente` e quindi false già dalla mezzanotte UTC del giorno di scadenza; ora `_giorniA(data) >= 0`.

### Pulizia
- Rimossi i workflow di prova `test-invito-calendario.yml` e `test-calendar-api.yml` con i relativi script (esito: gli inviti email auto-inviati non vengono aggiunti da Gmail; l'API con account di servizio funziona ed è quella usata dal job). I Secrets `GMAIL_USER` e `GMAIL_APP_PASSWORD` non servono più e possono essere eliminati da GitHub.
- `.gitignore`: `__pycache__/`.
- Guida: voce «Sincronizzazione Google Calendar» riscritta con i passaggi verificati (ruolo nel progetto del database, condivisione del calendario secondario, riattivazione del job dopo l'inattività).

---

## v6.5.0 · Ottobre 2026

### Novità — Calendario: attività e scadenze libere
- **Nuovi tipi evento** in `DB.eventi`: `tipo:'attivita'` (📌) e `tipo:'scadenza'` (⏰), accanto a `gara` e `allenamento`. Definiti in `EV_TIPI` (icona, etichetta, classe CSS, colore, flag `libero`); `_evTipo(e)` dà l'aspetto (tipo sconosciuto → neutro), `_evLibero(e)` dice se è una voce libera. Campi: `titolo`, `data` obbligatori; `ora`, `luogo`, `note`, `squadraId`/`squadraNome` facoltativi; `fatto` (booleano) solo sulle voci libere.
- **UI**: pulsanti *📌 + Attività* e *⏰ + Scadenza*; il modulo ha il nuovo campo *Tipo* (`evSetTipo()`, che aggiorna titolo del modulo e visibilità della spunta *Già completata*). Rendering mensile con icona e classi `ce-act`/`ce-due`/`ce-late`/`ce-done`; agenda con tipo, stato e giorni di ritardo; legenda aggiornata; dettaglio con stato (completata / scade tra N giorni / scaduta da N giorni).
- **Completata**: `toggleEventoFatto(id)` (*✅ Segna completata* / *↩️ Riapri*). Una scadenza non completata con data passata è rossa (`ce-late`).
- **Modifica evento**: `editEvento(id)` e pulsante *✏️ Modifica* nel dettaglio (assente per `autoCorsoId`). `saveEvento()` ora parte dall'evento esistente (`{...old}`) e non lo ricostruisce da zero: `convocati` e ogni altro campo fuori dal modulo si conservano (prima non esisteva modifica, e un salvataggio con `editingId` avrebbe azzerato `convocati`).
- **Filtro corso** (`_evFiltrati`): attività e scadenze senza `squadraId` restano visibili con qualunque filtro.
- **Dashboard**: *Prossimi eventi* esclude le voci `fatto` e usa l'icona del tipo. *Scadenze imminenti* include le voci non completate entro 60 giorni e mantiene le **scadenze** non completate già passate (diff negativo → rosso, "Scaduta N gg fa"). I giorni sono calcolati con `_giorniA()` su data locale (vedi sotto).
- **Chiusura stagione** (`chiudiStagione`): `DB.eventi` non viene più azzerato del tutto; restano le voci libere non completate. Gare, allenamenti e voci completate rimangono solo nello snapshot (`dati.eventi`), la cui tab *Eventi* mostra ora anche tipo e stato.
- **Ricerca globale**: l'etichetta usa il tipo; per le voci libere la ricerca guarda anche le note.

### Correzioni
- **`calDayClick`**: impostava la data e poi `openModal` la sovrascriveva con oggi (apre il modulo azzerando i campi). Ora apre il modulo e poi imposta il giorno cliccato.
- **`esportaIcal`**: le voci senza orario avevano `DTEND` uguale a `DTSTART` (durata zero, `DTEND` è esclusivo): ora è il giorno dopo. Aggiunti `DTSTAMP` (obbligatorio, RFC 5545) e l'escape di `\`, `;`, `,` e a capo in `SUMMARY`/`LOCATION`/`DESCRIPTION`; `CATEGORIES` per attività e scadenze.

### Da sapere
- `_giorniA()` conta i giorni in calendario locale. Le altre scadenze della dashboard (tessere, visite, assicurazione, safeguarding, sponsor) usano ancora `new Date('YYYY-MM-DD') - now` (mezzanotte UTC): nel pomeriggio una tessera o una visita che scade oggi può risultare "Scaduta 1gg fa" e una che scade domani "Oggi!" (riprodotto con l'ora di Roma alle 17:31). Non toccato in questa release (fuori dall'ambito della richiesta).
- **Compatibilità**: nessuna migrazione; gli eventi esistenti non cambiano. Il campo `fatto` è assente = non completata.
- Nuove voci di Guida: *Aggiungere un'attività o una scadenza libera*, *Segnare completata, modificare o eliminare una voce*; aggiornata *Aggiungere una gara o un evento*.

---

## v6.4.0 · Ottobre 2026

### Novità — Fatture emesse da Aruba (o da un altro software)
- **Fonte di emissione e numerazione** (*La mia struttura*, `struttura.fonteFatture`): `interna` (predefinita, come prima) oppure `esterna`. Con `esterna`, `generaFatturaSponsor()` ed `emettiNotaFattura()` si fermano con un avviso: emissione e note si fanno nel software esterno e si importano. Così i due registri non numerano in parallelo.
- **Importa fatture da Aruba** (*Amministrazione → Fatture*, `importaFattureAruba()`): accetta uno o più file `.xml` e `.xml.p7m` scaricati da Aruba (il PDF non serve). `estraiXmlDaP7m()` legge la busta CMS/BER (`_berNodo()`), ricomponendo l'`OCTET STRING` costruita a blocchi: cercare il testo dentro il file non basta, perché i blocchi inseriscono byte di intestazione a metà XML. Supporta anche `.p7m` in base64.
- **`parseFattureXml()`**: legge FatturaPA con o senza prefisso di namespace; per ogni `FatturaElettronicaBody` produce un record (`numero`, `data`, `tipo` da `TipoDocumento`, sponsor, `imponibile`/`imposta` sommati sui riepiloghi, `totale`, `natura`, `scadenzaPagamento`, `rifNumero`/`rifData` da `DatiFattureCollegate`, `causale`). Più aliquote nella stessa fattura: importi sommati, aliquota = la prima, con avviso.
- **Controlli**: duplicato = stesso `numero` + `tipo` + `anno` (quindi XML e `.p7m` della stessa fattura non si duplicano); fattura con `IdFiscaleIVA` del cedente diversa da quella della struttura → scartata; file non validi, non FatturaPA o `.p7m` troncato → elencati con il motivo. Sponsor collegato per partita IVA o codice fiscale; nota collegata alla fattura per numero.
- **Record importati** (`origine:'importata'`): conservano l'XML originale (`xmlOriginale`, fino a 200 kB) e il nome file; ⬇️ lo riscarica. Il `.p7m` è salvato come XML senza firma. Le righe mostrano 📥 e non offrono *Rigenera* né note di credito/debito.

### Modifica — XML FatturaPA allineato al file reale di Aruba
- `generaXmlFatturaPA(rec, progressivo)` riscritta sulla struttura del file scaricato da Aruba (stessa fattura, 44 elementi su 44, due sole differenze volute): root con `xmlns` predefinito e `xmlns=""` su Header e Body, `encoding="utf-8"`, `NumeroCivico` separato dall'indirizzo, `Contatti/Email`, `ImportoTotaleDocumento`, `Quantita`, `DataScadenzaPagamento`, blocco pagamento sempre presente (IBAN solo se plausibile). `Causale` solo per rettifiche e regolamento in natura/misto; niente `EsigibilitaIVA`. Le note aggiungono `DatiFattureCollegate` e non hanno blocco pagamento.
- **Differenze volute**: `IdTrasmittente` = codice fiscale (o partita IVA) dell'associazione, perché l'XML lo carichi tu sul portale (Aruba mette il proprio); `ProgressivoInvio` = progressivo del contatore XML.

### Correzioni — file che SdI avrebbe scartato
- **Regime fiscale**: menu completo RF01–RF19 (salvo RF03). Prima solo RF01 e RF19, quindi non era possibile riprodurre il RF18 usato da Aruba.
- **Nome file e `ProgressivoInvio`**: `IT<codice>_<5 cifre>.xml` con contatore Firebase `spartans/contatori/xml` (nuovo progressivo a ogni download, anche per la stessa fattura, così un file scartato e corretto non incontra il rifiuto per nome già inviato). Prima il progressivo derivava dalle cifre del numero fattura (`1/26` e `12/6` davano lo stesso `00126`) e il nome file conteneva il numero intero.
- **IVA 0%**: campo *Natura IVA* (N1–N7) nel contratto sponsor, obbligatorio con aliquota 0 (altrimenti la fattura non viene emessa); `<Natura>` in linea e riepilogo; note di credito/debito la ereditano.
- **`validaFatturaXml()`**: prima di generare, controlla partita IVA/CF, indirizzo, CAP (5 cifre), comune, provincia (2 lettere), regime fiscale, codice destinatario (7 caratteri), numero (1–20 caratteri con una cifra), data, importi coerenti e natura. Se qualcosa non va l'XML non viene generato e un avviso elenca i campi. Prima uscivano tag vuoti e `CAP 00000`.
- **Caratteri**: `_xmlTesto()` converte virgolette tipografiche, trattini lunghi, `€`, puntini di sospensione e spazi speciali nell'equivalente ASCII e sostituisce con `?` ciò che resta fuori da Basic Latin + Latin-1.

### Da sapere
- L'XML è confrontato campo per campo con un file reale, ma **non è validato contro l'XSD ufficiale** (non raggiungibile dall'ambiente di sviluppo): prima del primo invio usa *Controlla file* sul portale.
- Il codice RF da usare per la tua struttura (es. ASD in regime 398/91) va confermato con il commercialista e deve coincidere con quello del software di fatturazione.
- **Compatibilità**: fatture e contratti esistenti non cambiano; `fonteFatture` assente = `interna`.
- Nuove voci di Guida: *Fonte di emissione e numerazione*, *Fatture emesse da Aruba: importarle*, *Regime fiscale della fattura (codici RF)*; aggiornata *Generare la fattura per uno sponsor*.

---

## v6.3.0 · Ottobre 2026

### Novità — Sponsorizzazioni pagate in natura (permuta)
- **Scheda sponsor → Contratto**: nuovo campo *Modalità di regolamento* — **In denaro** (default, come prima), **In natura** (permuta), **Misto**. Per natura/misto: descrizione dei beni/servizi ceduti dallo sponsor (obbligatoria), data di consegna, e nel misto il valore normale della parte in natura (imponibile, > 0 e < importo). L'*Importo* resta il valore in euro della sponsorizzazione (imponibile); l'anteprima mostra "in natura + in denaro".
- **Calcolo unico** `_regolamentoContratto()`: parte in natura valorizzata con la stessa aliquota del contratto; parte in denaro = totale − natura; totale sempre uguale alla somma. Se la parte in natura coincide con l'importo vale come permuta totale.
- **Contratto (Art. 5)** riscritto con natura/misto: cessione dei beni (valore normale, IVA, consegna), compensazione tra le reciproche obbligazioni, fattura di ciascuna parte, rimedio in caso di mancata o difforme consegna (sospensione del marchio o pagamento in denaro del valore), garanzia di conformità 24 mesi. Testo base: va verificato prima della firma.
- **Fattura sponsor**: resta per il valore pieno; riporta la dicitura di regolamento (`regolamentoTesto`) e salva `denaroTot` nel registro. **XML FatturaPA**: dicitura nella `Causale`; `DatiPagamento` con la sola quota in denaro (omesso se tutto in natura). La `Causale` oltre i 200 caratteri è ora divisa in più elementi (limite del tracciato).
- **Entrata in Amministrazione**: registra solo la quota in denaro realmente incassata (nessuna entrata se tutto in natura; descrizione con "(quota in denaro)" nel misto).
- **Elenco sponsor**: badge 🔁 *permuta in natura / misto*; stato "Regolato" / "Da regolare" per le permute totali; l'opzione di stato nel form diventa "Incassato / regolato".
- **Compatibilità**: i contratti salvati prima di v6.3.0 non hanno il campo `regolamento` e restano "in denaro", invariati.
- **Da sapere**: la permuta non è esente da imposte — anche lo sponsor fattura all'ASD la fornitura, e il trattamento IVA/redditi in regime 398/91 va confermato con il commercialista.
- Nuova voce di Guida "Sponsorizzazione pagata in natura (permuta)".

---

## v6.2.2 · Ottobre 2026

### Modifica — Contratto sponsor: l'importo è l'imponibile, l'IVA si aggiunge
- **Richiesto dall'utente**: nel contratto di sponsorizzazione l'importo del form deve essere l'**imponibile** e l'IVA va aggiunta (prima era il totale IVA compresa).
- **Form sponsor**: etichetta "Importo (€) — imponibile, IVA esclusa" e anteprima "Imponibile + IVA = totale" sotto i campi importo/aliquota.
- **Art. 5**: "€ imponibile + IVA aliquota% (€ imposta), per un totale di € totale (in lettere)"; con aliquota 0 l'IVA non è indicata. Il modulo riceve `importo` (imponibile) e `aliquotaIva` e ricalcola imposta e totale con la stessa formula dell'app.
- **Importo in lettere con i centesimi**: "centocinquanta euro e sessantuno centesimi"; corretti "un euro" e gli accenti (ventitré, centotré).
- **Un solo calcolo**: nuova funzione `_importoContratto()` usata da contratto, fattura, elenco sponsor ed entrata (imponibile e imposta arrotondati al centesimo, totale = somma).
- **Entrata in Amministrazione**: registra l'incasso reale, cioè imponibile + IVA.
- **Compatibilità**: i contratti salvati prima di v6.2.2 non hanno il campo `importoTipo` e restano interpretati come *totale IVA compresa* (stesso totale, stessa fattura). Aperti nel form mostrano l'imponibile equivalente e restano invariati finché importo e aliquota non vengono modificati; da lì si salvano con `importoTipo:'imponibile'`. Scelta motivata: la conversione forzata sposta di 1 centesimo circa il 18% dei totali (es. 13,00 € → 13,01 €), anche su contratti già fatturati.
- Note di credito/debito invariate (lavorano sul totale IVA compresa della fattura originale).
- Nuova voce di Guida "Importo del contratto: imponibile e IVA"; aggiornate le voci su entrata e fattura sponsor.

---

## v6.2.1 · Ottobre 2026

### Correzione — Impaginazione di stampa dei documenti (A4)
- **Segnalato dall'utente**: i PDF generati dall'app risultavano impaginati male in stampa (contenuti tagliati, testo a filo del bordo dalla seconda pagina, firme separate dal testo).
- **Causa**: i moduli usavano `@page{margin:0}` con un padding applicato una sola volta al contenitore, quindi solo la prima pagina aveva margini; in più alcuni blocchi con `break-inside:avoid` troppo lunghi per una pagina (articoli del contratto) venivano spostati interi lasciando vuoti, e firme/timbro potevano finire su una pagina senza testo. Le stampe di Modulo H2, Prima nota e Rendiconto non avevano alcuna regola `@page`.
- **Pagina A4 standard**: `@page{size:A4;margin:12mm 14mm}` su tutti i moduli (verbale CD e co.co.co. restano a 2 cm); regole comuni: sezioni/articoli/firme/timbro non spezzati, titoli non orfani, intestazione tabella ripetuta nelle stampe tabellari.
- **Contratto sponsor**: gli articoli scorrono tra le pagine; Art. 12, luogo/data, firme e timbro formano un blocco unico (mai firme da sole su una pagina).
- **Modulo iscrizione**: spaziature di stampa compattate, dati + firme + timbro su una pagina (prima 3 pagine, ora 2: dati e informativa Safeguarding).
- **Modulo incarico**: il timbro e il piè di pagina non finiscono più su una seconda pagina quasi vuota.
- Verificato con stampa PDF in Chromium (A4) di tutti i 15 moduli con dati di esempio.

### Correzione — Contratto di sponsorizzazione: IVA
- **Art. 5 Corrispettivo**: il contratto non riportava l'IVA. Ora, se l'aliquota è maggiore di 0, l'articolo espone "imponibile + IVA (aliquota e importo), per un totale di …", coerente con la fattura: l'importo inserito nel form resta il **totale IVA compresa** e viene scomposto come in `_calcolaScompostoIva` (stesso default 22%). Imponibile e imposta sono arrotondati al centesimo in modo che la somma coincida col totale. Con aliquota 0 il testo non cambia.
- Il modulo contratto riceve ora il parametro `aliquotaIva`.

### Modifica — Amministrazione
- **Rimosso il pulsante "Riallinea saldi ai valori reali"** dalla pagina principale di Amministrazione, insieme alla funzione `riallineaSaldi()` (non più richiamata). Il saldo di apertura calcolato al primo avvio resta invariato.
- Aggiornata la voce di Guida sui saldi conto corrente/cassa.

### Documentazione
- Nuova voce di Guida: "Stampare i documenti su A4".

---

## v6.2.0 · Ottobre 2026

### Nuovo — Saldo separato tra conto corrente e cassa
- **Segnalato dall'utente**: il Riepilogo di Amministrazione mostrava solo il saldo totale, senza distinguere tra conto corrente e cassa contanti.
- **Regola di attribuzione**: i movimenti (entrate e uscite) con metodo **Bonifico, Carta, POS, Altro** aggiornano il saldo del conto corrente; quelli con metodo **Contanti** aggiornano il saldo della cassa. Un movimento senza metodo è attribuito alla cassa; un testo libero non riconosciuto al conto corrente.
- **Nuove card nel tab Riepilogo**: "Saldo conto corrente" e "Saldo cassa", ciascuna con entrate e uscite; il saldo totale resta invariato ed è sempre la somma dei due.
- **Nessuna migrazione dati**: il saldo è derivato dal campo `metodo` già presente su ogni movimento, quindi vale retroattivamente per lo storico. Per spostare un movimento da un conto all'altro basta modificarne il metodo.
- **Prima nota**: accanto al saldo del periodo compaiono il saldo del periodo per conto corrente e per cassa.
- **Coerenza dati**: l'entrata generata da un contratto sponsor registrava il metodo come `bonifico` (minuscolo); ora `Bonifico`. Il confronto del metodo ignora comunque maiuscole/minuscole e accetta diciture come "Bonifico bancario". Il metodo digitato nei rimborsi staff viene riportato alla dicitura standard quando coincide.
- **Saldo di apertura**: indicati dall'amministratore i saldi reali al 05/10/2026 (conto corrente €1.670,00, cassa €80,00). Al primo caricamento dei dati l'app calcola una *rettifica di apertura* per ciascun conto = saldo reale − saldo dei movimenti con data ≤ 05/10/2026, e la salva in `saldiApertura`. Saldo mostrato = rettifica + movimenti; alla data di riferimento coincide quindi con i valori reali e da lì segue i movimenti. L'operazione è deterministica (idempotente anche con più utenti connessi) e avviene una volta sola.
- **Riallinea saldi**: pulsante nel Riepilogo per ricalcolare la rettifica inserendo i saldi reali del momento (es. dopo una riconciliazione con l'estratto conto).
- **Nota**: Totale entrate e Totale uscite restano la somma dei movimenti; il Saldo totale include la rettifica, quindi può differire da entrate − uscite. La Prima nota mostra i flussi del periodo e non include la rettifica.

### Correzione — Calendario mensile: intestazioni dei giorni
- **Segnalato dall'utente**: nella vista mensile la riga con i nomi dei giorni (`GGCORTE`) partiva da Domenica, mentre la griglia usa l'offset lunedì-first `(getDay()+6)%7`; ogni data compariva quindi sotto il giorno sbagliato (es. giovedì 1 ottobre sotto "MER"). Gli eventi erano salvati nei giorni corretti (martedì e giovedì per gli allenamenti): il difetto era solo di visualizzazione.
- **Fix**: `GGCORTE` ora è `Lun–Dom`. Il calcolo dell'offset non è stato modificato. `GGCORTE` è usato solo in `renderCalendar()`; la generazione degli allenamenti (`generateAllenamentiCorso`) usa una mappa propria e non è coinvolta.
- **Colonne uniformi**: `.cal-grid` passa da `repeat(7,1fr)` a `repeat(7,minmax(0,1fr))` e `.cal-day` riceve `min-width:0; overflow:hidden`, così le etichette lunghe non allargano la colonna e vengono troncate con i puntini (già previsti da `.cal-event`). La riga delle intestazioni usa la stessa classe e resta allineata alla griglia.
- Nessun cambio di versione: correzione inclusa nella 6.2.0.

### Correzione — Data di "oggi" calcolata in UTC invece che in ora locale
- **Segnalato dall'utente** (verifica del cerchio "oggi" nel calendario): `new Date().toISOString().slice(0,10)` restituisce la data UTC, quindi tra le 00:00 e le 02:00 ora italiana in ora legale (00:00–01:00 in ora solare) dava il giorno precedente. Riprodotto con fuso Europe/Rome alle 00:30 del 07/10/2026: il codice restituiva `2026-10-06`, la data corretta era `2026-10-07`.
- **Impatto**: oltre al cerchio rosso del calendario, la stessa espressione datava in quella fascia oraria ricevute, movimenti, presenze, abbonamenti, valutazioni, annullamenti, saldi di apertura, solleciti e scadenze, e decideva il controllo "già caricati oggi" dei Comunicati FISR.
- **Fix**: nuova funzione `oggiLocale(d)` (data `YYYY-MM-DD` dal calendario locale, parametro opzionale). Sostituite 37 occorrenze di `new Date().toISOString().slice(0,10)`, 3 di `now.toISOString().slice(0,10)`, 3 calcoli "oggi + 30 giorni" e 2 conversioni di `lastFetch` per i Comunicati FISR (stesso fuso del confronto con "oggi").
- **Non modificati di proposito**: i timestamp `creato`, `ts`, `chiusa`, `fisr_last_fetch` (restano UTC completi con `toISOString()`), `calcolaScadenzaPiano` e `generateAllenamentiCorso`, che derivano le date da stringhe `YYYY-MM-DD` e sono già coerenti.
- **Dati esistenti**: nessuna migrazione. Eventuali movimenti registrati in passato tra mezzanotte e le 02:00 conservano la data salvata e si correggono dalla modifica del singolo movimento.
- Nessun cambio di versione: correzione inclusa nella 6.2.0.

---

## v6.1.5 · Ottobre 2026

### Correzione — Card Dashboard: solo i comunicati realmente nuovi
- **Segnalato dall'utente il giorno stesso della v6.1.4**: la card "Comunicati FISR" in Dashboard mostrava tutti i comunicati non ancora segnati come "visti" da nessuno in struttura, non i soli nuovi arrivi — un difetto di design, non un bug di codice: se il pulsante "✓ Segna tutti come visti" non viene mai usato, quell'elenco con il tempo diventa l'intero storico della stagione.
- **Nuova definizione di "nuovo"**: ora si confronta ogni caricamento dei comunicati generali con quello precedente, e la card mostra solo i comunicati apparsi nel frattempo — in pratica nessuno la maggior parte dei giorni, uno o due quando la FISR pubblica davvero qualcosa. Il badge sul menu laterale e la lista completa nella pagina Comunicati FISR continuano invece a basarsi su "letto/non letto", comportamento diverso ma corretto per quel contesto.
- **Posizione**: spostata dalla colonna sinistra (sopra "Scadenze imminenti") alla colonna destra, subito sotto il Riepilogo economico.

---

## v6.1.4 · Ottobre 2026

### Nuovo — Comunicati FISR non letti in Dashboard
- **Nuova card "📋 Comunicati FISR" in Dashboard**: il controllo automatico all'apertura dell'app (già esistente da prima, limitato a una verifica di rete al giorno per non sovraccaricare i servizi di CORS-proxy pubblici e condivisi con cui l'app legge il sito FISR, che non espone un'API) ora mostra i comunicati generali non ancora letti direttamente nella Dashboard, non solo come numero sul badge del menu laterale.
- **"Non letto" = stato condiviso, non locale**: si basa sul pulsante "✓ Segna tutti come visti" già presente nella pagina Comunicati FISR, salvato per l'intera struttura (non per singolo dispositivo/utente). Finché nessuno lo ha mai usato, la card non mostra nulla — evita falsi allarmi su comunicati che in realtà sono sempre stati lì, non appena pubblicati.
- **Nota su "ad ogni apertura"**: la *verifica in dashboard* avviene ad ogni apertura; il *download* dai proxy resta volutamente limitato a una volta al giorno — scaricarlo ad ogni login di ogni utente avrebbe moltiplicato il traffico sui proxy pubblici appena stabilizzati in v6.1.3, vanificando quel fix.

---

## v6.1.3 · Ottobre 2026

### Fix — Proxy CORS principale sempre in errore 403
- **Causa reale trovata, non più un'ipotesi**: il fallimento "ogni tanto" dei comunicati FISR non era un sovraccarico dei servizi pubblici condivisi (ipotesi della v6.1.2, confermata insufficiente dal log della console del browser fornito dall'utente). `corsproxy.io` ha cambiato il proprio formato richiesto e ora impone il parametro `?url=<indirizzo>`: il codice costruiva l'indirizzo come `https://corsproxy.io/?<indirizzo>`, privo della chiave `url=`, causando un errore `403 Forbidden` deterministico su **ogni** richiesta al proxy principale, non occasionale.
- **Il terzo proxy aggiunto in v6.1.2 non risolveva il problema**: mascherava solo in parte il sintomo quando anche i proxy di riserva erano temporaneamente irraggiungibili, ma il proxy principale restava comunque sempre in errore.
- **Fix**: corretto il formato dell'indirizzo passato a `corsproxy.io` aggiungendo il parametro `url=` mancante.

---

## v6.1.2 · Ottobre 2026

### Fix — Comunicati FISR, scaricamento intermittente
- **Terzo proxy CORS di riserva** (`api.codetabs.com`) aggiunto ai due esistenti (`corsproxy.io`, `api.allorigins.win`). Il sito FISR non espone un'API: l'app legge la pagina pubblica tramite servizi di CORS-proxy gratuiti e condivisi con chiunque altro li usi nel mondo, senza alcuna garanzia di disponibilità — da qui i fallimenti "ogni tanto" (non un bug nel parser, che darebbe un fallimento costante, non intermittente). Il terzo tentativo riduce la probabilità che tutti i proxy risultino irraggiungibili nella stessa richiesta.
- **Non risolto alla radice**: resta una dipendenza da infrastruttura pubblica non garantita. Se le interruzioni restano frequenti, la soluzione solida è un proxy dedicato (es. un Cloudflare Worker gratuito, sotto il controllo dell'associazione e non condiviso con altri utenti).

---

## v6.1.1 · Ottobre 2026

### Correzione — Fattura elettronica obbligatoria, non più esonerata
- **La v6.1.0 presupponeva un esonero non più in vigore**: la soglia dei 65.000 € di ricavi commerciali (DL 119/2018) che esentava le ASD in regime 398/91 dalla fattura elettronica è stata abrogata gradualmente dal DL 36/2022 (Decreto PNRR 2) — obbligo dal 1° luglio 2022 per chi supera 25.000 €, e dal 1° gennaio 2024 per **tutte** le ASD con partita IVA, senza più alcuna soglia. La fattura ordinaria di carta introdotta in v6.1.0 non ha quindi più valore fiscale per le sponsorizzazioni.
- **Generatore XML FatturaPA**: il registro fatture (Amministrazione → 📄 Fatture) genera ora, per ogni riga (fattura, nota di credito, nota di debito), il file XML nel formato FatturaPA (FPR12) da caricare manualmente sul servizio gratuito "Fatture e Corrispettivi" dell'Agenzia delle Entrate — l'app non effettua alcun invio automatico al Sistema di Interscambio.
- **Nuovi campi richiesti dal tracciato XML**: "La mia struttura" ha Provincia e Regime fiscale (RF01 ordinario / RF19 forfettario); la scheda sponsor ha CAP, Comune, Provincia, Codice Destinatario SdI e PEC — tutti necessari per compilare correttamente l'anagrafica del cessionario nel file.
- **Da verificare prima del primo invio reale**: l'XML è stato costruito seguendo la documentazione pubblica del tracciato FatturaPA (nomi ed ordine degli elementi), ma non è stato validato contro lo schema XSD ufficiale da questa applicazione né da un validatore esterno. Prima di trasmettere una fattura vera, usa la funzione "Controlla file" del portale Entrate (segnala eventuali errori di formato senza alcuna conseguenza fiscale) oppure fai verificare il file al commercialista.

---

## v6.1.0 · Ottobre 2026

### Nuovo — Impianto fatture sponsor
- **Registro fatture dedicato** (Amministrazione → 📄 Fatture) — la precedente "🧾 Genera fattura" nella scheda sponsor apriva solo un documento stampabile senza lasciare traccia nel gestionale: non c'era modo di sapere quali numeri erano già stati usati, né di correggere un errore se non rigenerando lo stesso numero (rischio di doppioni). Ora ogni fattura emessa viene registrata in modo permanente (numero, data, sponsor, imponibile, aliquota IVA, imposta, totale), con numerazione progressiva dedicata — separata da quella delle ricevute — che si azzera a ogni nuovo anno (formato `NNNN/AAAA`, es. `0001/2026`) e non torna mai indietro una volta avanzata.
- **Scomposizione IVA corretta** — il documento non riporta più la dicitura "operazione fuori campo IVA", non corretta per le sponsorizzazioni (che sono imponibili IVA ad aliquota ordinaria, con detrazione forfettaria del 50% solo sul lato della liquidazione interna dell'associazione, non sull'importo addebitato allo sponsor). Ora il modulo calcola automaticamente imponibile, imposta e totale a partire dall'importo complessivo incassato indicato nel contratto sponsor (resta quello il dato che alimenta l'entrata in Amministrazione), con aliquota IVA configurabile per singolo sponsor (default 22%).
- **Nota di credito / nota di debito al posto dell'"annulla"** — a differenza delle ricevute, una fattura non si annulla né si rinumera mai una volta emessa. Due nuovi pulsanti nel registro (➖ nota di credito, per importi in diminuzione o fatture duplicate/errate; ➕ nota di debito, per importi aggiuntivi) generano un nuovo documento che riferisce sempre numero e data della fattura originale, consumando un numero della stessa sequenza annuale. La fattura originale resta sempre visibile e intatta nello storico.
- **Fattura ordinaria, non elettronica** — l'app non genera né trasmette alcun file XML/SdI. Verificato (fonti pubbliche, DL 119/2018): le ASD in regime 398/91 con ricavi commerciali annui (sponsorizzazioni comprese) non superiori a 65.000 € sono esonerate dall'obbligo di fattura elettronica — una fattura ordinaria stampata/PDF, con il contenuto minimo richiesto dall'art. 21 DPR 633/1972, è sufficiente. Da riconfermare con il commercialista che questa soglia sia rimasta invariata dopo la riforma IVA 2026 (passaggio da esclusione a esenzione, obbligo di partita IVA) prima di superarla o in caso di dubbio.
- **Nuovi campi in "La mia struttura"**: CAP e IBAN, riportati automaticamente sulle fatture generate.

> Prima di generare la prima fattura reale con questa versione: il vecchio contatore `spartans/contatori/fatture` (usato dalla versione precedente, priva di registro) va eliminato dalla Console Firebase — conteneva solo numeri di prova mai effettivamente registrati da nessuna parte. La nuova numerazione annuale parte da zero in autonomia non appena il vecchio nodo viene rimosso.

---

## v6.0.2 · Ottobre 2026

### Fix — Categoria "Iscrizione" mancante nei movimenti
- **Nuova categoria "Iscrizione associativa"** nel modulo entrate/uscite — prima l'iscrizione andava registrata come "Quota associativa" (unica categoria disponibile che si avvicinava), ma questo la faceva sommare al conteggio mensile delle quote usato per gli arretrati in Dashboard, come se fosse una rata ricorrente invece che un versamento una tantum. Rinominare solo la causale non risolveva il problema perché il controllo guarda anche il campo Categoria, non solo il testo libero. Ora selezionando "Iscrizione associativa" come categoria l'importo resta tracciato in Amministrazione ma esce dal calcolo di regolarità mensile.

---

## v6.0.1 · Ottobre 2026

### Fix — Mesi arretrati conteggiati in doppio dopo un cambio di piano
- **Corretto il doppio conteggio del mese di passaggio tra due abbonamenti** — quando a un atleta viene assegnato un nuovo piano (es. un aumento di quota mensile), il mese in cui avviene il cambio veniva contato due volte nel calcolo "mesi arretrati" in Dashboard: una come ultimo mese del piano precedente, una come primo mese di quello nuovo. Riscontrato dopo l'aumento della quota mensile a €40: due atleti risultavano con un mese arretrato in più del dovuto, e il problema peggiorava (un mese arretrato in più per ogni piano aggiuntivo) se si provava ad "aggiustare" la situazione assegnando un ulteriore abbonamento. Il calcolo ora chiude il periodo del piano uscente all'ultimo giorno del mese precedente a quello in cui inizia il piano successivo, così ogni mese viene attribuito a un solo piano e non si somma più.

> Nessun impatto sugli atleti che non hanno mai cambiato piano/abbonamento: per loro il calcolo era già corretto. L'anomalia si manifestava solo da quando esisteva più di un'assegnazione di abbonamento per lo stesso atleta.

---

## v6.0.0 · Settembre 2026

### Fix — Numerazione ricevute
- **Le entrate a €0 non propongono più una ricevuta** — un'entrata registrata con importo zero (es. quota esonerata/agevolata) non fa più scattare la richiesta automatica "Generare la ricevuta?": non essendoci un incasso da documentare, non deve consumare un numero della sequenza ufficiale. L'esonero dal pagamento resta comunque tracciato in Amministrazione e va formalizzato con una delibera del Consiglio Direttivo.
- **Annullamento reale delle ricevute** — nel registro (Amministrazione → Ricevute) ogni riga mostra ora uno stato (✓ valida / 🚫 ANNULLATA / 🧪 TEST) e un nuovo pulsante "🚫 Annulla", che richiede un motivo e marca la ricevuta come annullata senza mai alterare numero, data o importo originali. Sostituisce la precedente prassi manuale di modificare a mano il testo della causale.
- **Modalità test separata dalla numerazione ufficiale** — la card "Ricevuta pagamento" in Genera documenti ha una nuova casella "🧪 Genera in modalità test": i documenti generati così sono numerati "TEST-0001" ecc. su un contatore Firebase indipendente e il PDF è marcato "DOCUMENTO DI PROVA — NON VALIDO", così una verifica di funzionamento non incrocia mai più, per errore, la numerazione delle ricevute realmente emesse.
- **Emissione manuale con numero forzato** — nel tab "🧾 Ricevute" una nuova sezione "⚠️ Emissione manuale con numero forzato" permette, solo per regolarizzazioni concordate con il commercialista, di emettere una ricevuta scrivendo direttamente il numero (senza passare dal contatore automatico, che non può più tornare indietro una volta avanzato). Include un pulsante che compone in automatico la causale di regolarizzazione concordata, e un avviso se il numero indicato è già presente nel registro. Le ricevute emesse così sono segnalate con il badge "✍️ manuale". Il socio/atleta non è più obbligatorio: è possibile indicare un **nominativo libero** (donatore esterno non tesserato, oppure un nominativo di prova come "Prova tecnica" per i numeri da annullare), e la ristampa di queste ricevute (🔄) funziona anche senza un socioId collegato.

> Queste correzioni chiudono le "Azioni correttive" richiamate nella nota interna di regolarizzazione della numerazione delle ricevute (Settembre 2026 — commercialista dott. Francesco Chimienti), propedeutiche all'emissione delle ricevute nn. 9–22 e all'annullamento delle nn. 1–8/53/57-58.

### Guida interna
- Aggiornate le voci "Generare una ricevuta di pagamento", "Registro Ricevute" e "Registrare un abbonamento o una quota gratuita" nella sezione Sistema → Guida, e aggiunta la voce "Emissione manuale con numero forzato (regolarizzazione)", per riflettere la modalità test, l'annullamento reale, l'emissione manuale e l'esclusione delle entrate a €0 dalla generazione automatica.

---

## v5.9.1 · Settembre 2026

### Fix — Anagrafiche soci su smartphone
- **Vista a card leggibile** — da smartphone la tabella Atleti (20 colonne) diventava un elenco di numeri e spunte senza etichetta, illeggibile senza affiancare la testata. Ogni valore ora mostra il nome del campo sopra di sé, e la card si apre con nome e maglia dell'atleta come intestazione. Per restare compatta, la card mostra solo i campi utili a colpo d'occhio (età, categoria, corso, abbonamento, pagamenti, stato); tessere, visita medica, assicurazione e checklist dettagliata restano un tocco più in là, nella scheda di modifica (✏️), già raggiungibile da ogni card.

---

## v5.9.0 · Settembre 2026

### Nuove funzionalità
- **Avviso di presenza multi-utente** — quando un altro utente è collegato all'app, compare accanto allo stato di sincronizzazione un indicatore "👥 N collegati" (con l'elenco delle email al passaggio del mouse/tocco), e un toast avvisa a ogni nuovo collegamento o scollegamento. Se quell'utente sta effettivamente scrivendo sul database (ha una modifica in corso di salvataggio), compare in alto un banner lampeggiante con il suo nome, per evitare di salvare nello stesso momento sovrascrivendo a vicenda le rispettive modifiche.

### Miglioramenti
- **Verbale Consiglio Direttivo — "Varie ed eventuali" automatico** — l'ordine del giorno generato include ora sempre, come ultimo punto, "Varie ed eventuali", in linea con la prassi degli altri facsimile verbali FISR/Skate Italia.

---

## v5.8.0 · Settembre 2026

### Nuove funzionalità
- **Storico Abbigliamento** — nuova scheda "🧥 Abbigliamento" nell'anagrafica di ogni atleta, per registrare ogni capo/attrezzatura assegnato: 🛒 acquisto, 🎁 fornitura gratuita o 🔄 prestito di materiale didattico. Ogni evento ha articolo, data, note e — solo per gli acquisti — importo. I prestiti restano segnati come "in corso" finché non vengono marcati come restituiti (con relativa data), e finché sono aperti compaiono automaticamente in un nuovo promemoria di Dashboard, "🔄 Prestiti materiale in corso", con l'elenco di chi ha in mano cosa e da quando — utile per non perdere traccia del materiale didattico dato in prestito (es. caschi, pattini, protezioni condivise).

---

## v5.7.1 · Settembre 2026

### Fix — Book allenamenti
- **Istruttori selezionabili corretti** — il campo Istruttore (sia nella modale "Nuova sessione" sia nel filtro dell'elenco) proponeva tutto lo Staff, inclusi dirigenti, segretario, tesoriere e altre cariche non necessariamente abilitate all'insegnamento. Ora attinge solo dai nominativi registrati in "Maestri/Tecnici" — la stessa lista già usata per assegnare l'istruttore a un corso.

---

## v5.7.0 · Settembre 2026

### Nuove funzionalità
- **Book allenamenti** — nuova sezione "📔 Book allenamenti" per annotare esercizi e idee di ogni sessione. Ogni voce ha data (assegnabile liberamente, non legata a un corso o a un evento specifico) e istruttore, con quattro fasi strutturate (🔥 Riscaldamento, 🎯 Tecnica, 🧠 Tattica, 🏁 Defaticamento/Partitella) più un campo di note libere. Filtrabile per istruttore e per mese, visibile e compilabile da tutto lo staff — non solo da chi ha scritto una determinata sessione.

---

## v5.6.1 · Settembre 2026

### Fix — Scadenze imminenti
- **Abbonamenti doppi e falsi promemoria per chi non ha ancora pagato** — la card "Scadenze imminenti" mostrava un promemoria per ogni singolo record di abbonamento assegnato, non per atleta: con più abbonamenti in sequenza sulla stessa persona (es. quota iscrizione + quota mensile), comparivano più righe per lo stesso atleta. Inoltre il promemoria scattava sulla data di scadenza nominale del record, creata al momento dell'assegnazione del piano indipendentemente da qualunque pagamento — risultando fuorviante per chi non aveva ancora versato nulla. Rimossi gli abbonamenti da questa card: la regolarità dei pagamenti (basata sulle entrate realmente registrate, senza doppioni) è già gestita correttamente dalla card "💳 Quote mensili arretrate". Restano invece qui, senza modifiche, le vere scadenze senza equivalente altrove: tessere, visite mediche, assicurazioni, contratti sponsor ed eventi.

---

## v5.6.0 · Settembre 2026

### Nuove funzionalità
- **Spazio utilizzato** — nuova card in Impostazioni ("📊 Calcola") che stima lo spazio occupato su Firebase, scomposto per capire cosa lo fa crescere: dati correnti del database, di cui allegati incorporati (foto profilo e file caricati direttamente, non i link Drive — quelli sono solo testo), backup automatici cloud (con conteggio delle copie), e backup locali sul dispositivo. Utile prima di popolare un dataset ricco (es. la futura demo) per capire quanto pesa, e per individuare se conviene preferire i link Drive invece di allegare file di grandi dimensioni. Google Drive non è invece verificabile dall'app: quello spazio è gestito interamente dal tuo account Google.

---

## v5.5.1 · Settembre 2026

### Fix
- **Scadenze abbonamento non rispettavano lo stato dell'atleta** — la card "Scadenze imminenti" in Dashboard segnalava il rinnovo dell'abbonamento anche per atleti Sospesi o attualmente dentro un periodo di inattività registrato, cosa che non ha senso (non c'è nulla da rinnovare per chi non è al momento operativo). Ora questi casi vengono esclusi automaticamente.
- **Scadenze imminenti limitate a 8 voci, senza indicazione delle altre** — con più di 8 scadenze contemporanee, le successive sparivano silenziosamente dalla vista. Ora la card mostra tutte le scadenze entro i 60 giorni, con scroll interno se sono numerose, invece di troncarle senza avviso.

### Semplificazione — Abbonamenti
- **Rimossi i campi "Importo pagato" e "Metodo" dalla sezione Abbonamenti** — erano scollegati dal reale tracciamento dei pagamenti (che vive in Amministrazione → Entrate, la stessa fonte usata per "Pagamenti mensili" in Anagrafiche): risultavano popolati solo se inseriti manualmente da questa sezione, sempre a €0,00 se il piano veniva assegnato dalla scheda atleta — la stessa incoerenza segnalata. La sezione "Abbonamenti soci" resta comunque utile come elenco di tutti i piani assegnati e per correggerne/eliminarne uno specifico.
- **Statistiche abbonamenti ricalcolate sulla fonte corretta** — "Totale incassato", "Incasso per piano" e "Incassi per mese" ora si basano sulle entrate reali registrate in Amministrazione, non più sul campo "pagato" appena rimosso: i numeri restano quindi accurati e coerenti con il resto dell'app.

---

## v5.5.0 · Settembre 2026

### Nuove funzionalità
- **Stato "Sospeso" escluso dai pagamenti** — un atleta con stato "Sospeso" non compare più tra le quote arretrate in Dashboard, non è selezionabile come "Atleta collegato" in una nuova entrata/ricevuta, e il suo stato pagamenti mostra "⏸ Sospeso" invece di un giudizio di regolarità: resta congelato finché non torna Attivo o passa a Inattivo.
- **Periodi di inattività con date specifiche** — nella scheda atleta (tab Anagrafica) è possibile registrare uno o più periodi di inattività (data inizio, data fine facoltativa se ancora in corso, motivo). I mesi coperti da un periodo NON vengono conteggiati come dovuti nel calcolo dei pagamenti mensili — a differenza di "Sospeso", l'atleta resta normalmente conteggiato per gli altri mesi, e il periodo resta valido anche se in seguito lo stato torna "Attivo" (utile per pause temporanee — infortuni, trasferimenti, ecc. — che non devono generare falsi arretrati).
- Le selezioni "Atleta collegato" in Amministrazione e Genera documenti ora includono anche gli atleti "Inattivo" (possono comunque dover pagare mesi fuori dal periodo escluso), escludendo solo i "Sospeso".

---

## v5.4.2 · Settembre 2026

### ⚠ Fix critico — riapertura di un'entrata/uscita mostrava l'atleta/fornitore sbagliato
- **Il campo "Atleta collegato" (o "Fornitore") non veniva mai ripristinato aprendo ✏️ un movimento esistente** — data, descrizione, importo e categoria tornavano corretti, ma il menu a tendina restava fermo su qualunque valore fosse rimasto dall'ultima registrazione fatta in precedenza. Risultato: riaprendo una vecchia entrata dopo averne registrata una nuova per un altro atleta, sembrava che quella vecchia fosse collegata al secondo atleta — mentre il dato salvato era in realtà sempre corretto. **Attenzione:** se in quella situazione si premeva "Salva" senza accorgersi del valore sbagliato nel menu, il collegamento veniva davvero sovrascritto. Riprodotto e verificato con un test automatico (simulazione dell'esatta sequenza segnalata, con jsdom) prima di correggerlo.
- Se hai già modificato e salvato movimenti in questa condizione, controlla in Amministrazione che l'Atleta collegato di ciascuna entrata corrisponda davvero alla persona giusta — usa lo "Storico pagamenti" nella scheda di ogni atleta (corretto in v5.4.1) come riferimento incrociato.

---

## v5.4.1 · Settembre 2026

### ⚠ Fix critico — pagamenti di un fratello comparivano su un altro
- **Storico pagamenti errato per famiglie con più figli** — nella scheda atleta, lo "Storico pagamenti" cercava le entrate anche per corrispondenza testuale sul cognome nella descrizione, oltre che per collegamento esplicito. Per fratelli che condividono lo stesso cognome (anche solo in parte, es. un cognome materno composto), questo faceva comparire il pagamento di un fratello anche nella scheda dell'altro, raddoppiando il totale mostrato. Ora il collegamento è solo tramite "Atleta collegato" (socioId): se un'entrata storica non risulta collegata a nessun atleta, va corretta da Amministrazione selezionando l'atleta giusto.

### Modifiche di forma alla tabella Atleti
- **Numero Tessera ASD di nuovo visibile** — torna a mostrare il numero effettivo (ordinabile cliccando sull'intestazione), utile per individuare a colpo d'occhio il numero successivo da assegnare a un nuovo atleta. Tessera FISR, Visita medica e Assicurazione restano invece semplici flag ✓/✗.
- **Colonna Atleta sempre visibile** — insieme al numero di riga, resta fissa a sinistra durante lo scroll orizzontale, così anche scorrendo verso le colonne più a destra si vede sempre a quale atleta si riferisce la riga.
- **Intestazione su un solo livello** — rimossa la riga di raggruppamento "Checklist iscrizione": tutte le intestazioni di colonna sono ora allo stesso livello. Le colonne della checklist sono rinominate con un ✓ (es. "Corso ✓") per non confondersi con le colonne dati omonime (es. "Corso").
- **Colonne più compatte** — ridotti font e spaziatura delle colonne meno critiche, per una tabella meno dispersiva scorrendo l'elenco.

---

## v5.4.0 · Settembre 2026

### Fix
- **Impossibile registrare un'entrata a zero euro** — la validazione trattava l'importo 0 come "dato mancante" (comportamento di JavaScript), bloccando la registrazione di abbonamenti/quote gratuite. Ora un importo di 0€ è accettato; resta bloccato solo il campo lasciato vuoto o un valore negativo. La Checklist ("primo pagamento") e il calcolo dei pagamenti mensili riconoscono inoltre come "in regola" un atleta con un piano assegnato a costo zero, anche senza nessuna entrata registrata.
- **Registro storico presenze mostrava una pagina vuota all'apertura** — richiedeva di selezionare prima un corso specifico. Ora mostra di default lo storico di tutti i corsi insieme (con colonna Corso per distinguerli), lasciando comunque la possibilità di filtrare su un singolo corso.

### Nuove funzionalità
- **Registro Ricevute** — nuovo tab "🧾 Ricevute" in Amministrazione: ogni ricevuta generata viene ora registrata in modo permanente (numero, data, atleta, importo, causale, metodo), non solo contata. Se il PDF/la stampa di una ricevuta va perso, può essere rigenerato identico in un click dal registro — prima questa informazione non veniva salvata da nessuna parte e andava persa non appena si chiudeva la scheda del documento.
- **Link Google Drive nei documenti dell'atleta** — nel tab Documenti della scheda atleta, oltre ad allegare un file, ora si può collegare direttamente il link di un documento salvato su Google Drive (utile per moduli scansionati/firmati recuperati con strumenti come DocHub o Adobe), senza dover scaricare e ricaricare il file nell'app.

### Nota aperta
- **Fornitori — persistenza tra stagioni**: verificato che `chiudiStagione()` non tocca in alcun modo `DB.fornitori` nel codice attuale — la perdita dati segnalata risale quasi certamente allo stesso incidente di giugno già diagnosticato (chiusura stagione che allora cancellava anche altri dati, prima dei fix). Nessuna azione di codice necessaria per il futuro su questo punto specifico.
- **Campo con testo non pertinente nella pagina Fornitori**: non individuato tramite revisione del codice (titolo pagina e campo di ricerca risultano corretti) — serve uno screenshot per localizzarlo con certezza.

---

## v5.3.0 · Settembre 2026

### ⚠ Fix sostanziale — calcolo pagamenti mensili
- **Il conteggio dei mesi dovuti partiva dalla data sbagliata** — usava la data di creazione della scheda atleta, che spesso risale a molto prima della reale iscrizione (es. importazioni o test precedenti), gonfiando artificialmente i mesi risultati arretrati. Ora il conteggio parte dalla data di inizio dell'abbonamento effettivamente assegnato all'atleta, impostabile liberamente.
- **Gestione di tariffe diverse in mesi diversi** — se un atleta ha avuto più abbonamenti assegnati in sequenza (es. un piano per il mese di iscrizione e uno successivo per la quota a regime), il calcolo ora somma correttamente l'importo atteso per ciascun periodo con il piano/prezzo di competenza, invece di applicare un unico piano a tutta la stagione.
- **Campo data di inizio nella scheda atleta** — il campo Abbonamento ora ha anche una data di inizio modificabile, invece di essere sempre fissata a "oggi" al momento dell'assegnazione.

### Nuove funzionalità
- **Quote mensili arretrate in Dashboard** — nuova card "💳 Quote mensili arretrate" che elenca direttamente gli atleti non in regola (calcolato sui pagamenti reali, non sulla sola scadenza "grezza" dell'abbonamento), con pulsanti per sollecitare subito via email o WhatsApp.

---

## v5.2.1 · Settembre 2026

### Modifiche di forma alla tabella Atleti
- **Tessere, visita medica e assicurazione come flag** — le colonne Tessera ASD, Tessera FISR, Vis. Medica e Assicurazione mostrano ora un semplice ✓/✗ invece del numero o della data per esteso, con il dettaglio completo disponibile passando il mouse sopra. Le scadenze imminenti restano comunque segnalate con 60 giorni di anticipo in Dashboard, quindi in tabella basta sapere se la pratica è a posto.

### Abbonamento nella scheda atleta
- **Campo Abbonamento ripristinato** — accanto al N° Maglia, la scheda atleta mostra ora il piano assegnato e lo stato dei pagamenti, con possibilità di assegnare o cambiare il piano direttamente da qui (senza dover passare dalla pagina Abbonamenti). Cambiare piano e salvare crea un nuovo abbonamento da oggi, senza cancellare lo storico dei piani precedenti.
- **Pagamenti mensili calcolati sul piano effettivo dell'atleta** — se è assegnato un abbonamento con un prezzo/durata riconoscibili, lo stato "in regola"/"arretrato" ora confronta i pagamenti ricevuti con la quota mensile DI QUEL piano specifico, non con uno standard generico: un atleta con una quota scontata/agevolata che paga regolarmente secondo il proprio piano risulta correttamente "in regola". Senza un piano assegnato, resta il conteggio per presenza di pagamento mensile già introdotto in precedenza.

---

## v5.2.0 · Settembre 2026

### Nuove funzionalità
- **Metodo di pagamento nella ricevuta** — la card "Ricevuta pagamento" in Genera documenti ora ha un menu per scegliere il metodo (Contanti, Bonifico, Carta, POS, Altro), che prima era fissato sempre a "Contanti" indipendentemente da come era stato effettuato il pagamento.
- **Proposta automatica di ricevuta dopo un'entrata** — quando registri in Amministrazione un'entrata collegata a un atleta (quota associativa, mensile o qualsiasi altro incasso), l'app chiede subito se vuoi generare la ricevuta, già precompilata con atleta, importo, causale e metodo appena inseriti — senza dover tornare su Genera documenti e reinserire gli stessi dati a mano.

---

## v5.1.1 · Settembre 2026

### Fix
- **Pagamenti mensili non si aggiornavano** — la colonna "Pagamenti mensili" e la voce "Primo pagamento" della Checklist cercavano le entrate con nomi di campo sbagliati (`atletaId`/`causale`) mentre Amministrazione le salva come `socioId`/`cat`/`descr`: nessun pagamento veniva mai riconosciuto, qualunque descrizione o categoria si usasse. Corretto — ora riconosce le entrate con categoria "Quota associativa" o "Abbonamento", o descrizione contenente "quota"/"abbonamento".
- **Nessuna modifica possibile per gli abbonamenti** — la tabella "Abbonamenti attivi" permetteva solo di assegnare un nuovo abbonamento o eliminarne uno esistente, senza alcuna possibilità di correggere quello già assegnato. Aggiunto il pulsante ✏️ per modificare socio, piano, date, importo e metodo di un abbonamento esistente.

### Altre modifiche
- **Checklist dettagliata invece di un unico campo** — nella tabella Atleti, i 7 passi della checklist non sono più raggruppati in un unico badge "N/7": ognuno ha ora la propria colonna (✓/✗) sotto l'intestazione di gruppo "Checklist iscrizione", per un controllo immediato senza dover passare il mouse sopra per vedere il dettaglio.
- **Rimossa la colonna "Tipo"** dalla tabella Atleti — nella vista per singola tipologia (es. tutti "atleta") era un valore ripetuto su ogni riga senza reale utilità; resta comunque disponibile come filtro sopra la tabella.

---

## v5.1.0 · Settembre 2026

### Nuove funzionalità
- **Checklist consolidata in tabella Anagrafiche** — la colonna "Moduli" è sostituita da "Checklist": un riepilogo compatto dei 7 passi di iscrizione (anagrafica completa, corso assegnato, moduli iscrizione/privacy firmati, primo pagamento, tessera FISR, certificato medico) direttamente nella tabella, con conteggio "N/7" e 7 pallini colorati (verde = fatto), senza dover aprire la scheda di ogni singolo atleta. Passa il mouse sopra per vedere il dettaglio di quali passi mancano.
- **Stato pagamenti mensili in tabella** — nuova colonna che segnala a colpo d'occhio se un atleta è "in regola" con la quota mensile o quanti mesi risulta arretrato, calcolato confrontando i mesi trascorsi da quando è iscritto con i pagamenti registrati in Amministrazione (causale contenente "quota"). È una stima basata sui dati già presenti, non un registro di rate separato: se serve un controllo puntuale mese per mese, è un possibile sviluppo futuro.
- **Eliminazione atleta spostata nella scheda singola** — il pulsante 🗑️ non è più nella tabella (per ridurre il rischio di click accidentali scorrendo l'elenco): ora si trova nella scheda di modifica dell'atleta, accanto al pulsante "Salva".

---

## v5.0.2 · Agosto 2026

### Fix
- **Verbale CD — esito della votazione poco chiaro** — il verbale generato non dichiarava esplicitamente l'approvazione della delibera: elencava solo chi aveva votato a favore e chi si era astenuto, senza concludere che la delibera risultava approvata. Ora il verbale afferma esplicitamente "la delibera risulta approvata" (all'unanimità, o a maggioranza con il dettaglio di favorevoli/astenuti).
- **Verbale CD — tipo "Altro" (testo libero)** — il testo inserito come "testo della delibera" veniva ripetuto nella premessa e poi sostituito, nella sezione DELIBERA vera e propria, da un generico "quanto esposto in premessa". Ora il testo inserito diventa direttamente il contenuto della delibera, come atteso.
- **A-capo non visualizzati** — corretto un errore che impediva la corretta formattazione degli a-capo nei campi a testo libero (ordine del giorno assemblea, testo delibera).

---

## v5.0.1 · Agosto 2026

### Fix
- **Menu a tendina del generatore verbali non aggiornati** — nei menu "Consigliere interessato" e "Responsabile nominato" del Verbale Consiglio Direttivo potevano comparire solo alcuni membri (es. il solo Presidente) se i dati del Consiglio Direttivo arrivavano da Firebase dopo l'apertura della pagina "Genera documenti", perché quella pagina non veniva mai aggiornata automaticamente. Ora si aggiorna da sola quando cambia la composizione del Consiglio Direttivo, senza però azzerare un verbale che si sta compilando se a cambiare sono dati non collegati (es. un nuovo atleta).

---

## v5.0.0 · Agosto 2026

### Nuove funzionalità
- **Consiglio Direttivo strutturato** — nuova sezione in "La mia struttura": elenco completo e ripetibile dei membri del Consiglio Direttivo (ruolo, dati anagrafici, CF, residenza, documento d'identità, rappresentanza legale, durata mandato), non più limitato al solo Presidente. Sostituisce i vecchi campi fissi "Presidente/Legale rappresentante" (migrati automaticamente al primo avvio) e resta valido sia in caso di cambio cariche sia per una nuova installazione dell'app presso un altro cliente.
- **Verbale Consiglio Direttivo generico** — nuovo generatore in "Genera documenti": intestazione, elenco presenti e quorum letti automaticamente dal Consiglio Direttivo, con sei tipologie di delibera pronte all'uso (apertura conto corrente, contratto co.co.co. istruttore/collaboratore, nomina Responsabile Safeguarding, convocazione assemblea, determinazione quote associative, e un tipo a testo libero per tutto il resto — regolamenti, deleghe, nomine di commissioni, provvedimenti disciplinari, modifiche statutarie). Gestione generica di conflitto d'interesse: ogni consigliere può essere segnato come "interessato" (astensione automatica dal voto) con eventuale delega di rappresentanza per la firma, riutilizzando lo schema già validato per i contratti co.co.co. di Presidente e Vicepresidente.
- **Contratti e documenti aggiornati** — il contratto co.co.co. sportivo e il contratto di sponsorizzazione ora leggono i dati del legale rappresentante dal nuovo Consiglio Direttivo invece dei vecchi campi fissi.

### File aggiunti
- `modulo_verbale_cd.html`

---

## v4.5.0 · Agosto 2026

### ⚠ Fix critico
- **Chiusura stagione azzerava entrate e uscite** — la funzione "Chiudi stagione" cancellava silenziosamente tutti i movimenti di Amministrazione (entrate/uscite), senza salvarne una copia da nessuna parte. Il bug contraddiceva quanto dichiarato fin dalla v4.2.0 (i dati finanziari dovevano restare esclusi dalla chiusura stagione) ed era presente dalla stessa versione, quindi ogni chiusura stagione eseguita da giugno 2026 in poi ha cancellato i dati finanziari. Ora la chiusura stagione non tocca più entrate/uscite: restano sempre visibili in Amministrazione, indipendentemente da quante stagioni vengono chiuse.

### Nuove funzionalità
- **Backup cloud automatico** — nuovo snapshot completo giornaliero salvato su Firebase (non solo in locale sul dispositivo/browser come il backup automatico esistente), consultabile e ripristinabile da Impostazioni → Backup automatico cloud, conservato per 90 giorni a rotazione. Pensato per proteggere da errori come quello descritto sopra: anche se un bug futuro dovesse cancellare dei dati, resta sempre disponibile una copia recente indipendente dal dispositivo usato.

---

## v4.4.2 · Agosto 2026

### Nuove funzionalità
- **Contratto co.co.co. sportivo** — nuovo documento in Genera documenti: collaborazione coordinata e continuativa nell'area del dilettantismo (art. 25, D.Lgs. 36/2021), con mansione, periodo, compenso e ore settimanali personalizzabili, campo per il firmatario ASD (utile quando il collaboratore è lo stesso Presidente e serve un delegato alla firma), avviso automatico se il compenso supera la soglia di esenzione IRPEF di 15.000 €/anno, pronto per la doppia firma.

### Fix — Importazione Google Sheets
- **Validazione link CSV** — se il link inserito restituisce una pagina HTML invece del CSV grezzo (es. link di condivisione anziché di export diretto), l'app lo segnala subito con un messaggio chiaro invece di tentare l'importazione e fallire silenziosamente.
- **Colonne Nome/Cognome non trovate** — se l'intestazione del CSV non contiene le colonne obbligatorie l'importazione si ferma con un errore esplicito, invece di segnalare genericamente "N righe saltate" senza indicarne il motivo.
- **Log di debug righe saltate** — le righe scartate durante l'importazione (nome o cognome mancante) vengono ora elencate in console con numero di riga e contenuto, per un controllo rapido.
- **Data di nascita e scadenza visita medica** — corretta la conversione dal formato italiano (GG/MM/AAAA) usato dal modulo Google al formato interno dell'app; risolve l'età mostrata come "NaN" e la categoria FISR calcolata in modo errato per gli atleti importati.
- **Campi Genitore/Tutore 1 e 2** — il riconoscimento delle colonne (nome, cognome, rapporto, CF, telefono, email) ora si basa sul contenuto dell'intestazione invece che su un testo fisso, quindi resta valido anche se le domande del modulo vengono rinominate (es. da "genitore" a "genitore / tutore").
- **Rapporto di parentela** — il valore importato (es. "Padre", "Madre") viene normalizzato per essere riconosciuto correttamente dal menu a tendina nella scheda atleta.
- **Corso/Squadra** — il testo libero del modulo viene ora confrontato con i corsi configurati in "Corsi e squadre" e collegato automaticamente se corrisponde; se non trova corrispondenza, l'app avvisa quali corsi vanno assegnati manualmente.
- **Istruzioni modale import CSV** — aggiornate per riflettere il riconoscimento delle colonne per nome (non più per posizione fissa) e il formato reale del modulo Google di iscrizione Spartans.

### Fix — Interfaccia
- **Colonna Azioni sempre visibile** — resta agganciata a destra durante lo scroll orizzontale in tutte le tabelle dell'app.
- **Intestazioni tabella sempre visibili** — tutte le tabelle ora hanno un'altezza massima con scroll interno: l'intestazione delle colonne resta agganciata in alto durante lo scroll verticale, e la barra di scorrimento orizzontale resta sempre raggiungibile senza dover scorrere fino in fondo a tabelle lunghe.
- **Footer versione** — spostato dentro la barra di sincronizzazione in fondo alla pagina; risolto un difetto per cui il footer bloccava lo scroll orizzontale/verticale sopra le tabelle.

### File aggiunti
- `modulo_cocoo_sportivo.html`

---

## v4.4.1 · Luglio 2026

### Nuove funzionalità
- **Auto-login demo via link** — aggiunto supporto al parametro `?demo=1` nell'URL: aprendo il link diretto alla demo l'app accede automaticamente con le credenziali demo senza inserirle manualmente. Utile per link condivisi su social e materiali promozionali.
- **Importazione Google Sheets — merge atleti esistenti** — l'importazione CSV non salta più gli atleti già presenti in anagrafica, ma ne aggiorna i campi vuoti con i dati presenti nel foglio. Il toast finale mostra il dettaglio: quanti aggiunti, quanti aggiornati, quanti saltati (già completi).

---

## v4.4.0 · Giugno 2026

### Nuove funzionalità
- **Nuova sezione Sponsor** — anagrafica completa (ragione sociale, CF/P.IVA, referente, contatti, logo, categoria: main sponsor, sponsor tecnico, sponsor ufficiale, fornitore-sponsor)
- **Contratto di sponsorizzazione** — descrizione, importo, periodicità (una tantum / annuale / mensile), data inizio e scadenza, stato pagamento
- **Integrazione con Amministrazione** — al contrassegno "Incassato" il contratto genera automaticamente un'entrata collegata, identificata in tabella con il badge 🤝 sponsor; aggiornamenti e cancellazioni si propagano automaticamente
- **Fattura sponsor** — documento generabile dalla tabella sponsor con numerazione progressiva, dati ASD e sponsor, dettaglio contratto e timbro digitale
- **Alert scadenza contratti** — i contratti sponsor in scadenza entro 60 giorni compaiono nelle Scadenze imminenti della dashboard
- **Oggetto della sponsorizzazione** — nuovo campo per descrivere le controprestazioni dell'ASD (es. apposizione marchio su divise, banner, social)
- **Contratto di sponsorizzazione generabile** — documento completo con dati ASD, dati sponsor, legale rappresentante di entrambe le parti, oggetto, durata e corrispettivo, pronto per la doppia firma
- **Dati Presidente/Legale rappresentante ASD** — nuova sezione in "La mia struttura" per inserire i dati anagrafici del presidente, riutilizzati automaticamente nei contratti
- **Allegato contratto firmato** — campo per archiviare il link al contratto firmato e scansionato (es. Google Drive) nella scheda sponsor

### Fix
- **Ricerca globale** — gli sponsor sono ora indicizzati nella ricerca globale (ragione sociale, categoria, referente, descrizione contratto)
- **Contratto sponsor** — corretto il Codice Fiscale dell'ASD (mostrava erroneamente quello del Presidente) e il campo "Luogo" in epigrafe (mostrava il numero civico invece della città)

### Altre modifiche
- **Documento d'identità in anagrafica** — nuovi campi tipo, numero e scadenza documento per atleti, utili per gare e procedure FISR
- **Documenti struttura con link Drive** — la tab Documenti di "La mia struttura" ora permette di allegare data e link al file per ogni documento
- **Rimossa tab Sport** da "La mia struttura" (non utilizzata)
- **Scadenza CI Presidente** — aggiunto campo data di scadenza della carta d'identità del Presidente/Legale rappresentante
- **Lettera di incarico** — nuovo documento in Genera documenti per membri dello staff: incarico per prestazioni sportive dilettantistiche (art. 67/69 D.P.R. 917/1986), con mansione presa automaticamente dal ruolo, periodo e compenso personalizzabili, pronta per la doppia firma
- **Formazione Safeguarding per lo staff** — nuovi campi in Anagrafica → Staff (data formazione, scadenza, attestato) ai sensi del Regolamento FISR per la Tutela dei Tesserati; badge di stato in tabella (✓ valida, ⚠ scaduta, ✗ mancante) e alert in dashboard per le scadenze imminenti
- **Nomina Duty Officer Safeguarding** — nuovo documento in Genera documenti per formalizzare la nomina del responsabile Safeguarding della società (artt. 17-18 Regolamento FISR), con elenco dei compiti e doppia firma
- **Informativa Safeguarding nel modulo di iscrizione** — il modulo di iscrizione ai corsi include ora una seconda pagina con il riepilogo delle politiche di tutela dei tesserati adottate dall'ASD, in conformità al Regolamento FISR, con dichiarazione di presa visione da firmare
- **Comunicati Campionati FISR** — nuova tab in Comunicati FISR, affiancata a quella esistente, con i comunicati ufficiali relativi ai campionati di hockey inline (11 stagioni storiche disponibili)
- **Fix numerazione Comunicati Campionati** — i comunicati con prefisso "CUC" (es. CUC 039) ora mostrano correttamente il proprio numero invece di "000"
- **Lettura comunicati FISR per utente** — lo stato "letto/nuovo" dei comunicati ora è sincronizzato su Firebase per ogni account, invece che salvato solo sul singolo dispositivo: ogni utente vede chi altro nello staff ha già letto i comunicati, e fino a quale numero
- **Gestione manuale stagioni FISR** — nuovo pulsante "⚙️ Gestisci stagioni" in Comunicati FISR per aggiungere il link di una nuova annata sportiva non ancora presente nell'app, o correggere un link non più funzionante, senza dover attendere un aggiornamento dell'app
- **Fix proxy CORS Comunicati FISR** — risolto un bug per cui i comunicati più recenti non comparivano a causa della cache del servizio proxy esterno; aggiunto cache-busting e un proxy di riserva automatico
- **Guida aggiornata** — nuove voci per documenti, checklist iscritto, archivio stagioni, compleanni, gestione sponsor, lettera di incarico, Safeguarding e modalità demo

### File aggiunti
- `modulo_fattura_sponsor.html`
- `modulo_contratto_sponsor.html`
- `modulo_incarico.html`
- `modulo_duty_officer.html`

---

## v4.3.0 · Giugno 2026

### Nuove funzionalità
- **Accesso demo** — login con `demo@spartansmanager.app` attiva la modalità demo: dati dimostrativi su nodo Firebase separato (`/spartans/demo/`), completamente isolato dai dati reali
- **Sola lettura** — tutte le operazioni di scrittura (salvataggio, eliminazione, importazione) sono bloccate in modalità demo con avviso toast
- **Dataset dimostrativo** — ASD Demo Hockey Inline, Milano: 15 atleti (9 Under 12 + 6 Avviamento), 3 staff, 20 eventi, presenze, abbonamenti, valutazioni e fornitori pre-popolati
- **Banner demo** — badge arancione lampeggiante 🎭 MODALITÀ DEMO in basso a destra durante la navigazione

---

## v4.2.0 · Giugno 2026

### Nuove funzionalità
- **Avvisi compleanno in Prossimi eventi** — soci e staff con compleanno entro 14 giorni appaiono in dashboard con sfondo azzurro, età che compiono e label Oggi! 🎉 / Domani / fra Ngg
- **Snapshot completo alla chiusura stagione** — alla chiusura vengono salvati integralmente: atleti, staff, corsi, presenze, eventi, abbonamenti, piani e valutazioni atleti; i dati sono navigabili in futuro senza limiti
- **Archivio stagione a 5 tab** — il dettaglio di ogni stagione archiviata mostra: Riepilogo (statistiche chiave + risultato sportivo), Atleti (tabella completa con tessere), Presenze (classifica % per atleta con barra visiva), Valutazioni (punteggi fisico/tecnico/tattico per ogni atleta al momento della chiusura), Eventi (calendario gare e allenamenti)
- **Badge snapshot** — indicatore visivo "✓ Snapshot completo" vs "⚠ Snapshot parziale" per distinguere le stagioni archiviate con la nuova logica da quelle precedenti
- **Separazione stagione sportiva / anno fiscale** — i dati finanziari (entrate/uscite) sono esclusi dallo snapshot di stagione; la chiusura fiscale sarà gestita separatamente in Amministrazione
- **Avvisi compleanno in Prossimi eventi** — soci e staff con compleanno entro 14 giorni appaiono in dashboard con sfondo azzurro, età che compiono e label Oggi! 🎉 / Domani / fra Ngg

---

## v4.1.0 · Giugno 2026

### Nuove funzionalità
- **Certificato di iscrizione** — nuovo documento in Genera documenti: certifica l'iscrizione dell'atleta all'ASD per la stagione sportiva in corso, con testo legale formale, dati tessera ASD/FISR e firma presidente
- **Attestato di frequenza** — nuovo documento in Genera documenti: attesta la partecipazione dell'atleta alle attività sportive in un periodo personalizzabile (data inizio / data fine), con testo legale formale e firma presidente
- **Checklist nuovo iscritto** — nuovo tab "✅ Checklist" nella scheda atleta: mostra i 7 passi del processo di iscrizione (anagrafica completa, corso assegnato, modulo iscrizione firmato, modulo privacy firmato, primo pagamento, tessera FISR, certificato medico) con stato FATTO/DA FARE, barra di avanzamento % e link diretto al tab da completare
- **Badge Moduli in tabella anagrafica** — nuova colonna che indica a colpo d'occhio se i moduli iscrizione e privacy firmati sono stati caricati (✓ verde / ⚠ parziale / ✗ mancante)

### Fix
- **Presenze strutturale** — aggiunta funzione `riparaPresenzeOrphane()` che corregge automaticamente le voci di presenza quando un atleta viene spostato da un corso all'altro; il fix scatta ad ogni salvataggio, importazione, caricamento app e ripristino backup
- **Colonna # duplicata nello staff** — rimossa la seconda intestazione `#` nella tabella staff che causava lo spostamento di tutte le colonne
- **Età senza suffisso "a"** — rimosso il suffisso "a" (anni) dall'indicazione dell'età nelle tabelle anagrafica e staff

### File aggiunti
- `modulo_certificato_iscrizione.html`, `modulo_attestato_frequenza.html`

---

## v4.0.0 · Maggio 2026

### Cambiamento architetturale
- **Ricerca globale** — barra di ricerca nella topbar: cerca trasversalmente su atleti, staff, fornitori, entrate, uscite ed eventi; click sul risultato porta direttamente alla sezione
- **Guida integrata** — nuova sezione in Sistema → Guida: 20 guide pratiche organizzate per argomento (Anagrafiche, Amministrazione, Presenze, Calendario, Documenti, Comunicazioni, Fornitori, Impostazioni) con ricerca interna
- **UX mobile migliorata** — le tabelle su schermi ≤640px si trasformano automaticamente in card stacked per una navigazione più comoda da smartphone
- **Pagamenti atleta unificati** — il tab Pagamenti nella scheda atleta mostra lo storico delle entrate registrate in Amministrazione; campo "Atleta collegato" nelle entrate; filtro per atleta nella Prima Nota

---

## v3.8.0 · Maggio 2026

### Nuove funzionalità
- **Solleciti abbonamenti** — lista abbonamenti scaduti o in scadenza entro 30gg; sollecito diretto via email o WhatsApp
- **Storico abbonamenti** — elenco completo con filtro per socio e piano, stato colorato, metodo di pagamento
- **Statistiche abbonamenti** — totali attivi/scaduti/incassati, breakdown per piano e grafico incassi per mese
- **Alert scadenza in scheda atleta** — avviso nel tab Pagamenti se l'abbonamento è scaduto o in scadenza entro 30 giorni

### Fix
- **Link fornitori** — il sito web si apre correttamente in una nuova scheda (https:// aggiunto automaticamente se mancante)

---

## v3.7.0 · Maggio 2026

### Nuove funzionalità
- **Vista Agenda calendario** — lista eventi del mese per giorno con icona, orario, luogo e squadra
- **Filtro corso/squadra calendario** — filtra eventi per corso in entrambe le viste
- **Esporta iCal** — formato .ics per Google Calendar e Apple Calendar
- **Oggi evidenziato** — il giorno corrente è evidenziato nella vista mensile
- **Lista iscritti per corso** — click su 👥 per vedere atleti iscritti con avatar e categoria FISR
- **Linee / Gruppi** — crea sottogruppi dentro ogni corso, assegna/rimuovi atleti per testare combinazioni; salvato su Firebase senza toccare l'anagrafica

---

## v3.6.0 · Maggio 2026

### Nuove funzionalità
- **Report % presenze** — percentuale per atleta con barra visiva colorata, periodo default = stagione corrente
- **Classifica frequenza** — ranking con medaglie 🥇🥈🥉
- **Alert bassa frequenza** — soglia configurabile (default 50%), sollecito diretto via email o WhatsApp
- **Esporta presenze CSV** — filtro per corso, mese, anno
- **Calcolo corretto** — base = sessioni totali del corso, non solo quelle dell'atleta

---

## v3.5.0 · Maggio 2026

### Nuove funzionalità
- **Gestione fornitori** — anagrafica con ragione sociale, CF/P.IVA, indirizzo, referente, categoria, sito web
- **Collegamento fornitori alle uscite** — campo opzionale nel modal Nuova uscita
- **Totale speso per fornitore** — nel riepilogo e nel Rendiconto economico

---

## v3.4.0 · Maggio 2026

### Nuove funzionalità
- **Prima nota** — movimenti cronologici con saldo progressivo, filtro periodo e atleta, stampa
- **Rendiconto economico** — totali per causale con avanzo/disavanzo, stampabile
- **Solleciti di pagamento** — quote scadute/in scadenza entro 30gg; sollecito via Gmail o WhatsApp
- **Comunicazioni** — genitori e staff nella lista; Gmail diretto; mittente fisso spartanshockeyinline@gmail.com

---

## v3.3.1 · Maggio 2026

### Fix
- **Scadenze dashboard** — visita medica, assicurazione, tessere staff, eventi non-allenamento entro 60gg
- **Timbro documenti** — 5 righe con dati fissi dell'associazione
- **Numero ricevuta** — progressivo Firebase, parte da 1, formato 4 cifre
- **Comunicati FISR** — URL corretti stagioni 2013/14, 2014/15, 2015/16

---

## v3.3.0 · Maggio 2026

### Nuove funzionalità
- **Genera documenti** — 5 modelli pre-compilati: 730, Giustificazione scolastica, Visita medica, Volontariato/Co.Co.Co., Ricevuta pagamento
- **Timbro digitale automatico** — SVG con dati fissi dell'associazione
- **Sidebar scrollabile**

### File aggiunti
- `modulo_730.html`, `modulo_giustificazione.html`, `modulo_visita_medica.html`, `modulo_volontariato.html`, `modulo_ricevuta.html`

---

## v3.2.0 · Maggio 2026

### Nuove funzionalità
- **Separazione Atleti / Staff** — 3 tab: Atleti, Staff, Macrogruppi
- **Scheda atleta a 6 tab** — Anagrafica, Sanitario, Genitori (2), Taglie, Pagamenti, Documenti
- **Visita medica, genitori strutturati, macrogruppi**
- **Importazione Google Form** — 39 colonne, aggiorna campi vuoti
- **Colonna Azioni fissa**

### File aggiunti
- `modulo_iscrizione_spartans.html`, `modulo_consenso_privacy.html`

---

## v3.1.0 · Maggio 2026
- Comunicati FISR, ordinamento amministrazione, fasi sensibili Martin 1982

## v3.0.0 · Maggio 2026
- Migrazione Firebase, login email/password, sync realtime

## v2.x · Aprile–Maggio 2026
- v2.5: PWA + Drive; v2.4: comunicazioni, valutazioni; v2.3: presenze, categorie FISR; v2.2: filtri, ordinamento; v2.1: sync live; v2.0: riscrittura completa; v1.x: base
