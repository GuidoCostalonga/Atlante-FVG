# Atlante dei Comuni del Friuli Venezia Giulia

Pagina pubblicata su [atlantefvg.it](https://atlantefvg.it/). Il vecchio indirizzo costalonga.org/Atlante-FVG rimanda qui.

I 215 comuni del Friuli Venezia Giulia comune per comune: popolazione, amministratori,
Terzo settore, sport, cultura, servizi sanitari, scuole, turismo, redditi e ambiente.
Con le mappe dei comuni (oltre 30 indicatori, 15 cartine dell'Annuario e 8 strati di servizi),
la mappa delle regioni d'Italia (24 cartine), la mappa degli autobus con linee, fermate e arrivi in tempo reale, il confronto fra sei comuni, la scheda di
ogni comune stampabile in PDF e l'archivio completo: 575 fogli e oltre 3,5 milioni di righe,
filtrabili per provincia, per comune, per testo e colonna per colonna.

## Come è fatta

| File | Contenuto |
|---|---|
| `index.html` | La pagina: HTML, stile e programma in un solo file, con i dati riassuntivi dei comuni incorporati |
| `dati/*.txt` | Un file per foglio del database (i fogli più grandi sono divisi in parti). Ogni file è JSON compresso con gzip e codificato in base64; la pagina lo scarica e lo decomprime solo quando il foglio viene aperto |
| `dati/raccolte/*.txt` | I 435 fogli delle raccolte di ottobre 2026, stessa codifica; le colonne stanno nel primo file di ogni foglio |
| `scripts/importa_raccolte.py` | Importazione dei fogli del file «Atlante FVG: archivio delle nuove raccolte» |
| `dati/_mappe_0.txt` | Confini di comuni, province, regione e regioni italiane, con le classi delle 41 cartine dell'Annuario (stessa codifica degli altri file) |
| `dati/_punti_0.txt` | Punti della mappa dei servizi (farmacie, guardie mediche, residenze per anziani, fermate, accessi a internet, impianti dei rifiuti, stazioni meteo) già proiettati sul disegno della mappa |
| `dati/_tpl_0.txt` | Rete degli autobus TPL FVG (Trasporto pubblico locale del Friuli Venezia Giulia): fermate con il loro comune e percorsi con il tracciato stradale (semplificato a 8 metri), già proiettati sul disegno della mappa |
| `scripts/aggiorna_autobus.py` | Aggiornamento automatico della rete degli autobus |
| `c/<comune>/index.html` | Una pagina per comune, solo per l'anteprima nelle condivisioni (titolo e residenti del comune): rimanda subito a `?comune=<comune>`. Creata da `scripts/pagine_comuni.py`, insieme a `sitemap.xml` e `robots.txt` |
| `scripts/aggiorna_dati.py` | Aggiornamento automatico dei dati aperti regionali che cambiano spesso |
| `.github/workflows/aggiorna-dati.yml` | Esegue l'aggiornamento ogni lunedì e pubblica le novità |
| `favicon.ico`, `favicon-32.png`, `icona-192.png`, `apple-touch-icon.png` | Icona del sito (la cartina del logo) per le schede del browser e per la schermata Home dei telefoni |
| `anteprima.jpg` | Immagine di anteprima (1200 × 630) mostrata da WhatsApp, Facebook e dagli altri social quando si condivide il collegamento |
| `CNAME` | Dominio della pagina, atlantefvg.it |
| `.nojekyll` | Dice a GitHub Pages di servire i file così come sono |
| `atlante/` | Atlante dei dati (indicatori mondiali ed europei e matrici bilaterali FAOSTAT), pubblicato su atlantefvg.it/atlante. È una copia della cartella `atlante/` di GuidoCostalonga/open-data, identica a costalonga.org/atlante: non va modificata qui |
| `.github/workflows/sincronizza-atlante.yml` | Ogni ora controlla se l'Atlante dei dati è cambiato in open-data e, se sì, lo copia e ripubblica il sito; l'ultimo commit copiato è in `.github/origine-atlante.txt` |
| `geografia/index.html` | Mappa della geografia del Friuli Venezia Giulia (confini, acque, rilievo, natura, strade, edifici e servizi), pubblicata su atlantefvg.it/geografia. È una copia di `geografia-fvg/index.html` di GuidoCostalonga/open-data: non va modificata qui. I dati non sono in questo repository: la pagina li legge da costalonga.org/open-data/geografia-fvg |
| `.github/workflows/sincronizza-geografia.yml` | Ogni sei ore controlla se la pagina della geografia è cambiata in open-data e, se sì, la copia e ripubblica il sito |
| `news/index.html` | Notizie, pubblicata su atlantefvg.it/news: Friuli Venezia Giulia (comunicati di Giunta e Consiglio regionale, ANSA FVG, TGR Rai, Messaggero Veneto, Il Piccolo, Il Gazzettino, Telefriuli, Il Friuli, Friuli Oggi, UdineToday, PordenoneToday, TriestePrima, Nordest24, Diario di Pordenone, Pordenone Oggi, Il Popolo), agenzie di stampa nazionali (ANSA, AGI, Adnkronos, Dire, LaPresse, Italpress, Askanews, Agenzia Nova: politica, cronaca, economia, esteri) e notizie di Camera, Senato e Governo in un solo elenco, con filtri per sezione, testata, argomento e periodo. Esclusa dai motori di ricerca (noindex) e dalla sitemap, perché ripubblica titoli e prime righe di altre testate. Il Consiglio regionale (ACON) e il Senato arrivano tramite il feed di ricerca di Google News, con qualche ora di ritardo, perché i loro siti non rispondono ai lettori automatici; i comunicati ARC della Giunta non arrivano, perché regione.fvg.it non risponde ai computer fuori Italia (lo stesso vale per il lavoro dei Bandi, fermo ai dati del 3/12/2026) |
| `news/fonti.json` | Elenco dei feed delle notizie: nome, sigla, indirizzo, metodo (`rss` o `html` con i selettori), categoria (FVG, Agenzie, Istituzioni), colore, attiva; `gruppo` riunisce le sezioni della stessa testata (una sigla, niente doppioni), `argomento` alimenta il filtro. Si corregge qui, senza toccare il codice |
| `scripts/aggiorna_notizie.py` | Legge i feed, riconosce i doppioni (guid o collegamento normalizzato, per testata), unisce gli argomenti della stessa notizia, tiene gli ultimi 7 giorni e registra per ogni feed l'ultima lettura riuscita e l'ultimo errore |
| `.github/workflows/aggiorna-notizie.yml` | Ogni 15 minuti (e subito quando cambiano fonti o programma) esegue la lettura e pubblica il risultato nel ramo `notizie-dati` (un solo file, `notizie.json`, riscritto a ogni giro, letto dalla pagina da raw.githubusercontent.com): la storia di main non si riempie e il sito non viene ripubblicato |
| `scripts/notizie_italia.py`, `news/fonti-italia.json` | Lettura di ARC (comunicati della Giunta) e ACON (comunicati del Consiglio regionale) da un piccolo server in Italia, ogni 15 minuti: i loro siti non rispondono ai computer fuori Italia, compresi quelli di GitHub. Pubblica il ramo `notizie-italia` (un solo file, `italia.json`, senza storia) con un permesso di GitHub limitato a questo repository; la pagina news/ lo unisce alle altre notizie. Se il server è spento la pagina resta com'è |
| `scripts/installa_notizie_italia.sh` | Installazione sul server (Ubuntu o Debian) con un solo comando: `curl -fsSL https://raw.githubusercontent.com/GuidoCostalonga/Atlante-FVG/main/scripts/installa_notizie_italia.sh \| sudo bash`. Chiede il permesso di GitHub (fine-grained token, solo Atlante-FVG, «Contents: Read and write»), crea un utente dedicato e un timer di sistema ogni 15 minuti; ultimi giri con `journalctl -u notizie-italia -n 20` |

Ogni file di dati contiene le righe del foglio (`rows`) e, quando il foglio ha una colonna
del comune, l'indice del comune collegato a ciascuna riga (`k`), nello stesso ordine dei
comuni del foglio «Comuni».

## Collegamento diretto a un comune

Ogni comune ha il suo indirizzo: `https://atlantefvg.it/?comune=roveredo-in-piano` apre la pagina con il comune già
scelto nel filtro e la sua scheda aperta. Quando si sceglie un comune, l'indirizzo nella barra del browser si aggiorna da
solo. Il pulsante «Condividi il comune» nella scheda manda invece `https://atlantefvg.it/c/roveredo-in-piano/`, che
mostra nell'anteprima di WhatsApp il nome e i residenti del comune e apre una pagina con i dati principali e il
pulsante per la scheda completa.
Se l'indirizzo indica anche una pagina (`?pagina=mappe&comune=sacile`), il comune resta scelto nel filtro ma la scheda
non si apre da sola.

## Il mio Comune, ricerca degli indicatori, confronto e link

- **Il mio Comune.** Nella pagina iniziale il filtro territoriale e «Il mio Comune» stanno in un solo blocco con un solo
  selettore: il pulsante con la stella (sotto il filtro territoriale e nella scheda del comune) salva il comune preferito in `localStorage` (chiave `atlante-fvg:mio-comune`, il nome del comune nell'indirizzo,
  per esempio `porcia`): nessuna registrazione, nessun invio. Il riquadro della pagina iniziale mostra provincia, residenti al
  31 dicembre 2025 e i collegamenti a scheda, meteo (`meteo/#porcia`), autobus e confronto; si cambia con il selettore e si toglie
  con «Rimuovi». Il preferito non imposta mai il filtro territoriale: contano la scelta esplicita e i collegamenti con `?comune=`.
  Se la memoria del browser non è disponibile il sito funziona e il comune vale finché la pagina resta aperta.
- **Ricerca degli indicatori.** Nella pagina Mappe il campo «Cerca un indicatore» filtra il selettore per nome e argomento,
  senza badare a maiuscole e accenti, mantiene i gruppi, annuncia il numero di risultati ai lettori di schermo, mostra un
  messaggio con il comando «Cancella la ricerca» quando non trova nulla; Invio apre il primo risultato, Esc cancella.
  L'indicatore mostrato sulla mappa resta scelto anche se non corrisponde alla ricerca (voce «In mappa»).
- **Confronto.** Fino a sei comuni (costante `CF_MAX`). A confronto vuoto compaiono «Confronta il mio Comune» (con il
  preferito e i tre comuni della provincia con popolazione più vicina) e un esempio (Roveredo in Piano, Porcia, Cordenons,
  San Quirino); «Azzera confronto» svuota i selettori; la scelta resta passando ad altre sezioni e dopo il ricaricamento
  (`sessionStorage`, solo nella scheda del browser in uso). L'intestazione con i nomi dei comuni e la colonna degli indicatori
  restano ferme mentre si scorre la tabella.
- **Link.** «Copia link» e «Condividi» (solo dove il sistema offre la condivisione) nelle mappe e nel confronto; il link
  conserva pagina, indicatore, livello, filtro territoriale e comuni a confronto. Senza accesso agli appunti compare una
  finestra con il link da copiare a mano. **Indietro e Avanti** ripristinano pagina, comune, indicatore e confronto
  dell'indirizzo; i parametri mancanti o non validi si ignorano.
- **Telefono.** Sui dispositivi touch ogni comando è alto almeno 44 pixel; il pizzico a due dita sulle mappe, descritto in
  «Grafica e uso sul telefono», resta e un dito continua a far scorrere la pagina.

Prova dei percorsi: `SITE=<cartella del sito> CHROMIUM=<chrome> node prove/percorsi.js` (vedi l'intestazione del file).

## Dossier del comune in PDF

Nella scheda di ogni comune il pulsante «Crea dossier PDF» apre una finestra di scelta e poi la stampa del browser («Salva come PDF»). Si scelgono gli argomenti (popolazione, economia e redditi, bilancio comunale, turismo, associazioni e Terzo settore, servizi, opere pubbliche, elezioni, rischio idrogeologico), fino a tre comuni di confronto (proposti quelli già nel confronto, altrimenti i tre della provincia con popolazione più vicina), le medie della provincia e della regione e i grafici.

Il documento è in A4 con testo selezionabile, pagine numerate («pagina N di M» nel piè di pagina), tabelle che non si spezzano fra le righe e intestazioni ripetute. Per ogni indicatore: valore del comune, comuni di confronto, medie territoriali, posto in regione, periodo e fonte; poi le opere più grandi, le liste più votate, i grafici a barre (comune, confronto, medie) e le serie storiche della scheda; in coda fonti, periodi e note di metodo. «n.d.» è un dato non disponibile, «0» un valore pari a zero, «non calc.» una media che i dati non permettono di calcolare correttamente.

**Medie territoriali.** Non sono mai la media semplice dei valori comunali: la regola di ogni indicatore sta nella tabella `AGG` del modello (somma per i totali; numeratore totale su denominatore totale per rapporti e percentuali; media ponderata con il peso indicato, per esempio i contribuenti per il reddito medio o i residenti al 1° gennaio 2024 per la spesa per abitante). Le ponderazioni che sono un'approssimazione lo dichiarano nella nota. Gli indicatori senza regola (affluenze, variazione del reddito, previsioni ISTAT) restano «non calc.». Le stesse medie sono usate dal confronto.

Prova: `node prove/dossier.js` (apre le opzioni, esclude un argomento, genera il PDF di controllo e verifica confronto, medie, note e ritorno alla pagina normale).

## Confronto avanzato

Nella pagina Confronto, oltre alla tabella dei sei comuni:

- **Comune di riferimento** (il primo scelto, modificabile): ogni altro comune mostra lo scostamento assoluto e percentuale dal riferimento; per gli indicatori in percentuale lo scostamento è in punti.
- **Medie della provincia del riferimento e del FVG**, calcolate con la stessa tabella `AGG` del dossier (somma, numeratore su denominatore, media ponderata), mai come media semplice dei valori comunali; il metodo compare passando sul valore e nelle colonne «Metodo» dei download. «non calc.» segnala le medie che i dati non permettono.
- **Scelta degli indicatori** (pannello «Scegli gli indicatori»), grafici a barre per i primi dodici scelti (oro il riferimento, blu gli altri, grigio le medie), con testo alternativo.
- **Esportazioni**: CSV ed Excel con medie, metodo e scostamenti; PNG dei grafici composto con titolo, legenda, fonti, marchio e data, in tre formati (documenti A4 orizzontale, presentazioni 16:9, social quadrato) tramite `esportaImmagine`.
- **Comuni di taglia simile** con criteri dichiarati e modificabili: popolazione più vicina (rapporto fra le popolazioni più vicino a 1), stessa provincia, stessa zona altimetrica e stesso grado di urbanizzazione (classificazioni ISTAT dall'Annuario 2026, cartine 1.2 e 1.4), eventualmente anche la densità. Se i criteri lasciano pochi comuni si allargano uno alla volta e il messaggio lo dice. I criteri restano salvati sul dispositivo e valgono anche per «Confronta il mio Comune» e per il dossier.
- Lo stato (riferimento, scostamenti, medie, grafici, indicatori) è nell'indirizzo: `rif`, `scost`, `medie`, `grafici`, `ind`.

Prova: `node prove/confronto.js`.

## Serie storiche e mappe nel tempo

- **Scheda del comune**: il grafico dei residenti 2002-2026 ha i selettori «Dal» e «Al» e mostra la variazione assoluta e percentuale dell'intervallo scelto; il grafico dei conti riporta la variazione della spesa corrente per abitante fra il primo e l'ultimo rendiconto disponibile. Gli anni senza dato non sono stimati né interpolati. Per i comuni nati da fusioni (Campolongo Tapogliano, Rivignano Teor, Valvasone Arzene, Fiumicello Villa Vicentina, Treppo Ligosullo) e per Sappada, passata dal Veneto nel 2017, la scheda dice che la serie è ricostruita dalla fonte sui confini attuali (tabella `FUSIONI`).
- **Mappe**: due indicatori nuovi, «Residenti al 1° gennaio (anno scelto)» e «Variazione dei residenti fra due anni», con i selettori dell'anno in mappa e dell'anno di confronto, lo scambio dei due anni e il passaggio alla mappa della variazione. Con «Stesse soglie per i due anni» (opzione predefinita) le classi della legenda sono calcolate sui valori di tutti e due gli anni, così le due mappe si confrontano a colpo d'occhio; si può togliere. Lo stato è nell'indirizzo (`anno`, `anno2`, `soglie=libere`).
- La sola serie con definizione e territorio comparabili per tutti i 215 comuni è quella dei residenti (Annuario 2026, tavola 19.4, ricostruzione intercensuaria ISTAT fino al 2019). Le altre serie della scheda (rendiconti 2018-2023, presenze 2022-2025, raccolta differenziata 1998-2017, opere per anno) restano grafici per comune, senza mappa per anno.

Prova: `node prove/serie.js`.

## Mappe e grafici esportabili

- **Mappa dei comuni e delle regioni**: menu «Scarica l'immagine» con formato (documenti A4 orizzontale 2000×1414, presentazioni 16:9 1920×1080, social quadrato 1080×1080) e scarico in **PNG** o in **SVG**. Lo SVG (`svgMappaCompleta`) è un documento autonomo con titolo, sottotitolo (territorio, unità, periodo), mappa con i 215 comuni, legenda, fonte, marchio e data, testi veri e modificabili, logo incorporato; il PNG è composto da `esportaImmagine` con gli stessi elementi. Nessun comando dell'interfaccia finisce nell'immagine; i nomi dei file portano l'indicatore e, per la serie storica, gli anni.
- **Grafici della scheda del comune** (residenti, conti, opere per anno, presenze, raccolta differenziata): pulsante «Scarica PNG» sotto ogni grafico, con titolo, comune, periodo, fonte e marchio.
- **Grafici del confronto**: vedi il paragrafo sul confronto avanzato.
- La base cartografica dei confini è quella dell'Atlante (`dati/_mappe_0.txt`); le mappe stradali e satellitari delle pagine Stradario, Orari e Servizi hanno attribuzioni obbligatorie (OpenStreetMap, Esri) e non si esportano da qui.

Prova: `node prove/immagini.js` (SVG e tre PNG della mappa, PNG di un grafico; immagini controllate a occhio).

## Cosa è cambiato (registro degli aggiornamenti)

La pagina `aggiornamenti/` elenca ogni modifica pubblicata con data, tipo (nuovi dati, correzione, metodo, funzione nuova), origine (automatica o redazionale), dati o servizi interessati con il collegamento alla sezione, descrizione e, quando il flusso li registra, i valori di prima e di dopo con la differenza (righe dei fogli, fermate e percorsi della rete, voci dei bandi). In fondo, per ogni foglio dell'archivio, l'ultima consultazione della fonte e il periodo dei dati dichiarato nell'indice.

Il registro è `dati/aggiornamenti.json`, costruito da `scripts/registro_aggiornamenti.py` leggendo la storia del repository (`git log --first-parent`): parte dalla prima versione pubblicata (6 ottobre 2026) e non ricostruisce nulla a mano. I flussi automatici scaricano la storia completa (`fetch-depth: 0`), rigenerano il registro dopo aver scritto il messaggio dell'aggiornamento e lo includono nello stesso commit prima di pubblicarlo. Dopo una modifica redazionale si rigenera con `python scripts/registro_aggiornamenti.py` (il commit in corso entra al prossimo giro, oppure si passa `--messaggio` e `--corpo`).

Prova: `node prove/aggiornamenti.js`.

## Ricerche condivisibili e download

L'indirizzo conserva il comune (o la provincia), la pagina e i filtri della pagina aperta, così chi riceve il collegamento
vede la stessa vista. Il pulsante «Condividi questa vista» copia l'indirizzo, «Azzera tutti i filtri» riporta tutto
allo stato iniziale.

| Parametro | Pagina | Esempio |
|---|---|---|
| `comune`, `provincia` | tutte | `comune=roveredo-in-piano`, `provincia=PN` |
| `livello`, `indicatore` | mappe | `livello=regioni`, `indicatore=tribAb` |
| `confronta`, `mostra` | confronto | `confronta=udine,pordenone`, `mostra=rapporto` (oppure `assoluti`) |
| `voto`, `ordina` | comuni | `voto=2027`, `ordina=-p25` |
| `foglio`, `cerca`, `colonne` | archivio | `foglio=Farmacie&cerca=comunale&colonne={"2":{"sel":"206"}}` |

Registro, tabella della mappa, confronto e fogli dell'archivio si scaricano in **CSV** (virgola come separatore, punto
decimale, UTF-8) ed **Excel** (libreria SheetJS caricata solo al clic). Si scaricano solo le righe filtrate. Nel CSV
ogni riga porta tre colonne finali con fonte, periodo dei dati e condizioni di riutilizzo; nel file Excel le stesse
informazioni stanno nel foglio «Informazioni». Riutilizzo: vale la licenza della fonte; per i dati aperti della Regione le
licenze in uso sono IODL 2.0 e CC BY 4.0 (verificato sul catalogo regionale il 6 ottobre 2026).

## Motori di ricerca e prestazioni

- **Pagine statiche** generate da `scripts/pagine_comuni.py`, leggibili senza eseguire il programma della pagina:
  `c/<comune>/` (dati principali con la fonte di ogni riga, percorso, comuni di taglia simile), `provincia/<nome>/`
  (elenco dei comuni) e una pagina per argomento (`mappe/`, `confronto/`, `autobus/`, `ambiente/`, `comuni/`,
  `archivio/`, `metodo/`) con il pulsante che apre la pagina interattiva. Non rimandano più da sole all'Atlante.
- Ogni pagina ha titolo e descrizione propri, un solo H1, indirizzo canonico, percorso (breadcrumb) e dati strutturati
  schema.org: `BreadcrumbList` ovunque (anche su `catasto/`), `City` su ogni comune (nome, codice ISTAT, provincia e
  regione), `Dataset` su `archivio/` (senza licenza unica, che le fonti non hanno), `WebSite` sulla pagina principale.
  Descrizioni entro i 160 caratteri che i motori di ricerca mostrano; immagine di anteprima con tipo, misure e testo
  alternativo su tutte le pagine pubbliche. Gli indirizzi con parametri (`?comune=`, `?pagina=`, filtri) hanno come canonico
  `https://atlantefvg.it/`: si indicizzano le pagine statiche, non le combinazioni di filtri.
- **Indicizzazione (12 ottobre 2026)**: la pagina principale ha nel piè di pagina un «Indice del sito» con link veri a
  `comuni/`, alle 4 province e alle pagine per argomento; le pagine statiche hanno nell'intestazione un menu con gli stessi
  collegamenti. Ogni indirizzo della sitemap è raggiungibile dalla pagina principale in al massimo 2 clic.
- `sitemap.xml` è un indice di tre sitemap (`sitemap-servizi.xml`, `sitemap-province.xml`, `sitemap-comuni.xml`, 239
  indirizzi in tutto). `<lastmod>` è la data dell'ultima modifica reale di ogni file (ultimo commit che lo ha cambiato, o la
  data di oggi se cambia nell'esecuzione). Le pagine fatte a mano o da altri script (orari, bandi, opere, finanziamenti, PNRR,
  bilancio, Consiglio, servizi, meteo, stradario, catasto, aggiornamenti) sono nell'elenco `PAGINE_FISSE` di
  `scripts/pagine_comuni.py`: una pagina nuova va aggiunta lì. Le sezioni riservate `elezioni/` e `monitor/` restano fuori
  dalla sitemap e hanno `noindex`. `robots.txt` senza esclusioni.
- **Schede dei comuni**: oltre ai dati principali con la fonte di ogni riga, riportano maschi e femmine, associazioni di
  promozione sociale e organizzazioni di volontariato (sezioni del RUNTS), posti letto nelle residenze per anziani, quota di
  presenze straniere, un confronto con la provincia e la regione (densità, variazione dei residenti, posizioni) calcolato
  dai dati dell'Annuario, e i **comuni confinanti**, calcolati dai confini delle mappe (`dati/_mappe_0.txt`): due comuni
  confinano se condividono almeno 300 metri di confine; se il calcolo non è simmetrico o un comune resta senza confinanti
  lo script si ferma.
- `mappe/` e `confronto/` elencano gli indicatori con la loro fonte, `autobus/` le fermate per provincia (dagli orari GTFS),
  `ambiente/` i comuni di ogni zona d'allerta. `404.html` porta a tutti i comuni.
- **Stile e icone compilati** dentro `index.html` con `scripts/compila_stile.js` (Tailwind CSS 3.4.19, Lucide 0.469:
  solo le 111 icone usate). Chart.js si scarica solo al primo grafico. Misura su telefono simulato (Pixel 7, rete 4G
  lenta, processore rallentato quattro volte): spostamenti del layout da 0,405 a 0, tempo bloccato da circa 5 a circa
  1,3 secondi. Dopo una modifica allo stile: `npm i --no-save tailwindcss@3.4.19 lucide@0.469.0` e
  `node scripts/compila_stile.js`.
- **Controlli dopo il rilascio**: `scripts/controlla_rilascio.py` (flusso «Controlli dopo il rilascio», a ogni
  pubblicazione e ogni martedì) verifica reindirizzamenti da http e www, sitemap, titoli e descrizioni unici, H1,
  canonici, dati strutturati, collegamenti interni, file di dati e servizi esterni.

## Segnalazioni, correzioni e statistiche

- **Segnala un errore** (per posta o via WhatsApp al +39 328 369 2227): nella scheda di ogni comune, sotto le mappe, nel confronto, nel dettaglio di ogni riga
  dell'archivio, nella pagina Metodo e in fondo a ogni pagina statica. Apre un messaggio per `info@atlantefvg.it` con
  l'indirizzo della pagina (filtri compresi), il dato di cui si parla e la versione dei dati.
- **Registro delle correzioni**: `dati/correzioni.json`, mostrato in Metodo e fonti (pagina interattiva e `metodo/`).
  Per ogni dato corretto si aggiunge una voce con `data` (AAAA-MM-GG), `dato`, `prima`, `dopo`, `fonte` (indirizzo
  completo), poi si rigenerano le pagine con `python scripts/pagine_comuni.py`.
- **Statistiche** con GoatCounter (`guidocostalonga.goatcounter.com`): niente cookie, nessun indirizzo IP conservato.
  Pagine viste (`/?pagina=...` e indirizzi delle pagine statiche) ed eventi: `ricerca/comune-scelto` (mai il testo
  scritto), `filtro/...`, `mappa/<indicatore>`, `confronto/<n>-comuni`, `archivio/<foglio>`, `download/<tabella>/<formato>`,
  `condividi/vista`, `segnala-errore/<dove>`, `errore/caricamento`, `errore/programma`. L'informativa è in Metodo e fonti.
- **Google Analytics 4 (GA4), solo con il consenso**: `consenso.js`, richiamato in ogni pagina subito dopo GoatCounter
  (`<script src="/consenso.js" defer></script>`, anche nei generatori `pagine_comuni.py`, `porta_meteo.py`, `porta_catasto.py`,
  `genera_stradario.py`). Mostra il riquadro con «Accetta» e «Rifiuta» di pari evidenza (la X vale come rifiuto) e scarica
  `gtag.js` solo dopo «Accetta». Consent Mode v2 con tutto negato per impostazione predefinita; con il consenso si concede solo
  `analytics_storage`; segnali Google e personalizzazione della pubblicità disattivati; cookie di GA4 al massimo 6 mesi.
  La scelta sta in `localStorage` (chiave `atlante-fvg:consenso`) e vale 6 mesi; «Preferenze sui cookie», aggiunto in fondo a
  ogni pagina (o qualunque elemento con `data-consenso-apri`), la cambia; la revoca cancella i cookie `_ga` e ricarica la pagina.
  L'ID di misurazione (`G-380D56PCJN`) è la costante `ID_MISURAZIONE` in cima a `consenso.js`: con il segnaposto `G-XXXXXXXXXX` lo script non fa nulla.
  Informativa sui cookie: Metodo e fonti, sezione `#cookie` (pagina interattiva e `metodo/`).

## Grafica e uso sul telefono

- Atlante editoriale: fondo avorio uniforme, blu profondo per struttura e pagina attiva, oro per gli accenti; titoli in
  Source Serif 4 con maiuscole e minuscole normali, testi in Plus Jakarta Sans (16 px sul telefono, nessun testo
  essenziale sotto i 12 px); comandi uniformi: principali blu, secondari con bordo, di servizio come collegamenti.
- Intestazione compatta senza orologio. Su desktop le pagine stanno in una barra essenziale con la pagina attiva su
  fondo blu; su telefono e tablet quattro voci («Inizio», «Mappe», «Comuni», «Altro»): «Altro» apre Confronto,
  Archivio, Autobus, Allerte e aria, Metodo e fonti. Gli aggiornamenti sono una riga con i dettagli a richiesta.
- Pagina iniziale: titolo, ricerca «Cerca il tuo comune» e sagoma vettoriale del Friuli Venezia Giulia con i confini
  comunali (ricavata da `dati/_mappe_0.txt` e semplificata); la ricerca dell'intestazione compare solo dopo lo scorrimento.
  Le tre azioni principali stanno sotto il riquadro blu; i numeri regionali sono cifre grandi, note e fonti a richiesta.
- Filtro territoriale: barra compatta con il comune per primo; provincia secondaria (sul telefono dentro «Opzioni»);
  «Togli il filtro», «Azzera tutti i filtri» e «Condividi questa vista» raccolti in «Opzioni».
- Pagina Mappe: indicatore e comune sulla stessa riga, mappa subito visibile, legenda a lato della mappa su desktop (sopra la mappa solo a schermo intero) e
  sotto sul telefono, indicatore in un solo campo con ricerca ed elenco, scheda del comune selezionato con nome, valore, unità e posizione (sul telefono in un pannello
  dal basso), classifica compatta, servizi spenti all'avvio, istruzioni in «Come usare la mappa».
- **Gesti sulle mappe** (comuni e regioni, autobus con le vie, allerte, aria), un solo modulo `collegaGesti` con
  Pointer Events: due dita ingrandiscono e riducono centrando sul punto medio e spostano la mappa, senza ingrandire la
  pagina; un dito fa scorrere la pagina (a schermo intero sposta la mappa); mouse con rotella e trascinamento;
  pulsanti +, −, ripristina e schermo intero; limiti di zoom; un trascinamento o un pizzico non selezionano mai un
  comune; rotazione e interruzioni chiudono il gesto senza perdere l'inquadratura. Lo zoom del browser resta libero
  fuori dalle mappe. Prove automatiche: `prove/gesti.js` (28 controlli con eventi multitocco di Chromium).

## Accessibilità e movimento

- Fuoco da tastiera ben visibile (bordo blu scuro e alone dorato); intestazioni del registro ordinabili anche con Invio.
- Tabelle con intestazioni di riga e di colonna; sul telefono la prima colonna di registro e confronto resta ferma.
- Ogni mappa ha accanto la tabella con gli stessi valori; i grafici hanno un testo alternativo con i loro numeri.
- Animazioni brevi solo all'apertura di menu, schede e sezioni; i grafici si animano solo la prima volta; con la
  preferenza di sistema «movimento ridotto» non si muove nulla.
- Caricamento (rotella), assenza di dati (icona informativa) ed errore (triangolo rosso) hanno tre aspetti diversi.
- Controllo automatico con axe-core 4.10 sulle pagine principali: nessuna violazione grave o critica al 6 ottobre 2026.

## Trasparenza dei dati

- **Metodo e fonti** (`?pagina=metodo`): versioni e date di aggiornamento di ogni gruppo di dati, come leggere zero, dato non
  disponibile, non applicabile e non aggiornato, i tre tipi di collegamento ai comuni, la copertura dei bilanci, le fonti con i
  collegamenti alla documentazione originale e tutte le avvertenze.
- Sotto la barra delle pagine una riga indica lo **stato dei dati**: versione dell'archivio e ultimo aggiornamento automatico
  nelle pagine statistiche, ultima lettura e stato del servizio (attivo, in attesa, non risponde) nelle pagine in tempo reale.
- Sotto ogni mappa: fonte con collegamento, periodo, unità e copertura (comuni con il dato su 215).
- **Collegamenti ai comuni**: certo (codice ISTAT), ricostruito (nome del comune o indirizzo), nel testo (da verificare,
  escluso dai conteggi della scheda e del filtro).
- **Sindaci**: nel registro e nella scheda c'è la data di aggiornamento dell'anagrafe; se è ferma da oltre due anni rispetto
  all'acquisizione del 5 ottobre 2026 il dato è segnato «DA VERIFICARE».
- **Bilanci**: per ogni comune gli anni dei rendiconti di spesa e di entrata pubblicati (`EXTRA.E[i].bil`); dove manca il
  rendiconto la pagina scrive «non pubblicato», non zero.

## Raccolte di ottobre 2026

Il 13 ottobre 2026 sono stati aggiunti all'archivio i 435 fogli del file «Atlante FVG: archivio delle nuove raccolte»
(raccolte del 12 e 13 ottobre 2026, 3.019.487 righe), con `python scripts/importa_raccolte.py <file.xlsx> --cache <cartella>`.
Lo script legge ogni foglio (titolo alla riga 2, descrizione alla riga 3, intestazione alla riga 5, colonna A vuota),
toglie le colonne di contatto e i codici fiscali delle imprese aggiudicatarie, collega le righe al comune con il codice
ISTAT quando il foglio lo ha (405 fogli; negli altri 30 si cerca il nome del comune nel testo), scrive i file in
`dati/raccolte/` e aggiunge i fogli all'indice della pagina con un nome leggibile (campo `nome`). Per non appesantire
la pagina, nei fogli delle raccolte le colonne stanno nel primo file (campo `cols`, l'indice ha solo `ncol`) e i
conteggi per comune sono un elenco nell'ordine di `MAN.istat`. Si può rieseguire: i fogli già importati vengono
sostituiti. Prova: `node prove/raccolte.js`.

| Ambito nell'archivio | Fonte | Fogli |
|---|---|---|
| Raccolte di ottobre 2026: guida e controlli | Indice, metodo, piano, copertura, fonti, controlli, anomalie e dizionario della raccolta | `INDICE_raccolte_ottobre`, `LEGGIMI_raccolte_ottobre`, `PIANO_OPERATIVO`, `COPERTURA_LIMITI`, `FONTI`, `VERIFICA_QUALITA`, `COMUNI_BASE`, `ALIAS_TERRITORIALI`, `ANOMALIE`, `DIZIONARIO`, `FONTI_DA_INTEGRARE`, `CATALOGO_INTEGRAZIONI`, `CONTROLLI_INTEGRAZIONE`, `RACCOLTA_13OTTOBRE`, `QA_PROSECUZIONE`, `FONTI_PROSECUZIONE` |
| Nidi e prima infanzia | Registro regionale dei servizi per la prima infanzia (8 ottobre 2026); ISTAT per i bambini da 0 a 2 anni | `NIDI_STRUTTURE`, `NIDI_COMUNI`, `INFANZIA_DATI`, `INFANZIA_0_2` |
| Popolazione per età (ISTAT) | Popolazione residente per età al 1° gennaio, 2019-2026 (2026 stima) | `ETA_2019` … `ETA_2026` |
| Medici di famiglia e pediatri | Elenchi di ASFO, ASUFC e ASUGI (12 ottobre 2026) | `MEDICI_SERVIZI`, `AMBULATORI` |
| Consumo di suolo (ISPRA) | ISPRA, serie 2006-2024 | `SUOLO_COMUNI`, `SUOLO_PROVINCE`, `SUOLO_REGIONE`, `SUOLO_DIZIONARIO` |
| Impianti fotovoltaici e agrivoltaici | Registro regionale AUE (servizio WFS della Regione) | `ENERGIA_AUE`, `ENERGIA_COMUNI`, `ENERGIA_VERTICI` |
| Copertura della rete internet (AGCOM) | AGCOM, indicatori DESI per provincia, quarto trimestre 2025 | `AGCOM_PROVINCE`, `AGCOM_DEFINIZIONI` |
| Valori immobiliari (OMI) | Agenzia delle entrate, Osservatorio del mercato immobiliare, secondo semestre 2025 | `OMI_COMUNI_FONTE`, `OMI_ZONE`, `OMI_QUOTAZIONI`, `OMI_CONTROLLI` |
| Appalti pubblici (ANAC) | ANAC tramite Open Contracting Partnership, inizio gara 2018-2024, enti con sede in regione | `APP_ENTI`, `APP_PROCEDURE`, `APP_LOTTI`, `APP_AGGIUDICAZIONI`, `APP_FORNITORI`, `APP_CONTRATTI`, `APP_TAPPE`, `APP_ESTRAZIONE` |
| Opere pubbliche: monitoraggio BDAP-MOP | Ragioneria generale dello Stato | `MOP_PROGETTI`, `MOP_PAGAMENTI`, `MOP_COSTI`, `MOP_LOCALIZZAZIONI` |
| Incassi e pagamenti dei comuni (SIOPE) | Copia della Ragioneria (importi cumulati, 2024-2026) e Banca d'Italia (importi mensili in centesimi, con colonna in euro calcolata; licenza CC BY-NC 4.0) | `SIOPE_ENTRATE_*`, `SIOPE_SPESE_*`, `SIOPE_BI_*` |
| Rendiconti dei comuni 2018 … 2025 (OpenBDAP) | OpenBDAP, prospetti dei rendiconti e piano degli indicatori (2024 e 2025); nel 2025 mancano Drenchia e Roveredo in Piano | `BD18_S01` … `BD25_I07` (363 fogli; il nome leggibile viene dal foglio `CATALOGO_INTEGRAZIONI`) |
| Rendiconto 2025 di Drenchia | Documenti del rendiconto approvato dal Consiglio comunale (delibera n. 6 del 2026), estrazione automatica | `DRENCHIA25_PAGINE`, `DRENCHIA25_TABELLE`, `DRENCHIA25_ENTRATE`, `DRENCHIA25_SPESE` |
| Associazioni | Protezione civile della Regione, copia conservata della pagina ufficiale (data non dichiarata) | `PC_ASSOCIAZIONI` |

Non acquisiti dalla raccolta e quindi assenti: copertura internet comunale di AGCOM (il collegamento ufficiale restituiva
un errore), impianti del GSE (sito non raggiungibile), rendiconto 2025 di Roveredo in Piano. Colonne tolte: telefono e
posta elettronica dei nidi, telefono degli ambulatori, codice fiscale dei fornitori negli appalti. Le condizioni di
riutilizzo delle fonti senza licenza dichiarata (fra cui le quotazioni OMI) sono da verificare presso il titolare.

## Fonti e data

I dati vengono dal file «Database Friuli Venezia Giulia», acquisito il 5 ottobre 2026 da
fonti pubbliche: Annuario statistico regionale 2026, portale dei dati aperti della Regione
FVG, anagrafe regionale degli amministratori locali, elenco RUNTS (Registro unico nazionale
del Terzo settore), ISTAT (Istituto nazionale di statistica) e altre. Ogni foglio, nella
pagina, riporta la propria fonte e la data di consultazione. L'archivio statistico è una raccolta
di dati con date di riferimento diverse. Arrivi degli autobus e bollettini di allerta vengono
consultati al momento; i dati sulla qualità dell'aria sono medie giornaliere validate, pubblicate
con ritardo.

## Altre fonti aggiunte il 6 ottobre 2026

| Contenuto | Fonte | Fogli |
|---|---|---|
| Rischio idrogeologico per comune: frane (2024) e alluvioni (2020), con residenti, famiglie, edifici, imprese e beni culturali esposti | ISPRA, piattaforma IdroGEO | `Rischio_idrogeologico_ISPRA` |
| Rendiconti comunali 2018-2023: spese per missione, programma e titolo; entrate per titolo e tipologia (84 comuni) | Portale dei dati aperti della Regione FVG | `Bilanci_rendiconto_spese`, `Bilanci_rendiconto_entrate`, `Bilanci_comunali_sintesi` |
| Elezioni regionali 2023: liste, presidente, affluenza | Portale dei dati aperti della Regione FVG | `Elezioni_regionali_2023_*` |
| Elezioni europee 2024 e Camera 2022 per comune | Ministero dell'interno, Eligendo | `Elezioni_europee_2024`, `Elezioni_camera_2022` |
| Radon nelle scuole e in altri luoghi (1.394 punti, stato del radon per ciascuno), parchi e giardini del patrimonio culturale (226), rifugi alpini escursionistici (44, senza gli indirizzi di posta elettronica). Aggiunti l'8 ottobre 2026, licenza IODL (Italian Open Data License) | Portale dei dati aperti della Regione FVG (ARPA FVG, SIRPAC, Direzione attività produttive) | `Radon_scuole_ARPA`, `Parchi_e_giardini`, `Rifugi_alpini` |

I tre fogli dell'8 ottobre si aggiornano con la rotazione settimanale (gruppi 1, 4 e 2). Si può aggiornare un solo foglio, o più separati da virgola, con `python scripts/aggiorna_dati.py --foglio Nome1,Nome2` (con `--prova` non scrive nulla). Prova: `node prove/fogli.js`.

Nei rendiconti alcune viste regionali ripetono le stesse righe (una, intitolata a Ragogna, contiene i dati di
Roveredo in Piano): i doppioni sono tolti tenendo una riga per anno, comune e voce di bilancio.

## Qualità dei dati e registro degli errori (fase 2)

- **Fonti e accesso**: ogni integrazione nuova dichiara la fonte ufficiale, come si legge (esportazione CSV, pagine, dataset), la copertura, la frequenza e i limiti, nella pagina stessa, in Metodo e fonti e in questo file.
- **Controlli**: i finanziamenti controllano duplicati (chiave della riga), importi non numerici, date non valide, estremi mancanti ed esportazioni senza intestazione, e tengono un registro degli errori nell'indice (`dati/finanziamenti_indice.json`, `controlli` ed `errori`), con l'elenco delle finestre di date che il portale non ha servito e dei mesi senza dati. I bandi scartano le voci duplicate, validano le date e segnalano le pagine non lette. Le opere raggruppano le righe per CUP. I servizi riportano le scuole senza posizione.
- **Ultima versione valida**: ogni flusso lascia i dati di prima quando la fonte non risponde o il risultato sembra incompleto (bandi: meno di 20 voci o meno del 40% di prima; finanziamenti: nessuna esportazione valida; opere: meno di 20.000 progetti; dati aperti: meno della metà delle righe).
- **Dati non aggiornati**: la pagina «Cosa è cambiato» ha la tabella «Stato dei flussi automatici» con l'ultima lettura di ogni servizio e l'avviso «dati forse non aggiornati» quando la lettura è più vecchia del previsto; la pagina dei finanziamenti elenca i mesi senza dati.
- **Nessun dato dimostrativo**: tutte le pagine leggono file prodotti dalle fonti; quando una fonte non è accessibile la pagina lo dice e rimanda alla fonte. Nessuna chiave o credenziale è nel codice (i flussi usano solo il `GITHUB_TOKEN` fornito da GitHub).
- **Controllo del rilascio**: `scripts/controlla_rilascio.py` verifica anche i file nuovi (`bandi.json`, `aggiornamenti.json`, `opere_meta.json`, `comuni_slug.json`, `finanziamenti_indice.json`, `servizi.json`).

## Autobus

Linee e fermate vengono dai dati GTFS (formato aperto per gli orari del trasporto pubblico) di TPL FVG,
redistribuiti gratuitamente per usi non commerciali da [BusOne](https://busone.app); la data della versione in uso
compare sotto la mappa.
Per ogni linea e direzione è disegnato il percorso più frequente. Gli arrivi alla fermata e la posizione dei mezzi
sono letti dal browser di chi visita la pagina, al momento, dal flusso in tempo reale di TPL FVG tramite BusOne:
compaiono solo le corse già partite dal capolinea. Gli orari completi delle linee sono nella pagina
[Orari](https://atlantefvg.it/orari/), descritta più sotto; i treni non sono compresi.

Ingrandendo la mappa degli autobus compare sotto le linee la mappa delle vie di
[OpenStreetMap](https://www.openstreetmap.org/copyright) (© contributori di OpenStreetMap), scaricata dal browser di
chi visita la pagina. Ogni riquadro della mappa è agganciato al disegno con le stesse coordinate delle fermate.

## Orari degli autobus

La pagina `orari/` mostra l'orario programmato di ogni linea TPL FVG: si sceglie la linea, la direzione, il giorno e la
fermata e si leggono le partenze, con la prossima evidenziata e il dettaglio di ogni corsa fermata per fermata.
La fermata di partenza si sceglie dalla tendina oppure toccandola sulla mappa del percorso (Leaflet con lo sfondo di
OpenStreetMap, caricati solo quando si sceglie una linea; sul telefono la mappa si muove con due dita, un dito scorre la
pagina). Dalla pagina Autobus ci si arriva con «Orari delle linee», con «Orari di questa linea» per la linea scelta e, dal
pannello di una fermata toccata sulla mappa, con «Orari delle partenze da qui»: la pagina Orari elenca allora le linee che
passano da quella fermata. Nell'indirizzo la fermata è indicata con il suo codice (`?fermata=01001`), lo stesso della rete
degli autobus.

I dati vengono dallo stesso GTFS di TPL FVG distribuito da BusOne. `scripts/aggiorna_orari.py` lo scarica ogni lunedì
insieme alla rete degli autobus e scrive `dati/orari/indice.txt` (validità, calendario dei servizi giorno per giorno,
fermate con il loro comune, linee) e un file per percorso in `dati/orari/`, chiamato con il codice del percorso; riscrive
solo i file cambiati e toglie quelli dei percorsi soppressi. Se il download fallisce o il GTFS sembra incompleto (meno di
100 linee o di 10.000 corse), gli orari restano quelli di prima. La fonte ripete alcune corse identiche: se ne tiene una.
Nella versione del 6 ottobre 2026 gli orari valgono dal 5 ottobre 2026 al 31 gennaio 2027. Per i giorni fuori da questo
periodo la pagina non mostra orari e rimanda a [tplfvg.it](https://tplfvg.it).

## Bandi e contributi del Friuli Venezia Giulia

La pagina `bandi/` mostra i bandi, gli avvisi e gli atti pubblicati nella sezione «Bandi e avvisi» della Regione Autonoma Friuli Venezia Giulia. Per ogni voce si leggono l'elenco ufficiale e la pagina del bando (`scripts/aggiorna_bandi.py`, ogni mattina con `.github/workflows/aggiorna-bandi.yml`): titolo, struttura e servizio, date, testo, campi con etichetta scritti dalla struttura (destinatari, attività finanziabile, requisiti, spese ammissibili, dotazione, contributo, modalità e termini, riferimenti normativi), allegati con formato, data di ultima verifica. Le etichette variano da bando a bando e molti non ne hanno: la scheda lo dice («non riportato in forma strutturata nella pagina ufficiale: vedi il bando») e rimanda al bando e agli allegati, dove fanno fede requisiti e importi.

- **Filtri**: parola chiave (titolo, testo, campi), settore (dalla struttura regionale), struttura, stato (aperti e in apertura, solo aperti, solo in apertura, solo scaduti, tutti), tipo (si presenta domanda; atti ed esiti: graduatorie, elenchi di beneficiari, riparti, concessioni già deliberate; altri avvisi), scadenza (entro 7, 30, 90 giorni), territorio (comune nominato nel titolo o nei destinatari), destinatari (Comuni, altri enti pubblici, associazioni e Terzo settore, imprese, cittadini), misure contributive (indicazione della Regione), preferiti, Centri per l'impiego e Collocamento mirato. Lo stato è nell'indirizzo.
- **Classificazioni dell'Atlante**, dichiarate nella pagina come indicative: destinatari dal campo della pagina o da parole chiave del titolo (`DESTINATARI` nello script); settore dalla struttura (`SETTORI`); tipo da parole del titolo (`classifica`); «in apertura» quando il testo indica una data di avvio delle domande successiva a oggi; comune collegato solo se nominato espressamente, mai dedotto dalla sede della struttura. Un bando «si presenta domanda» è distinto da un atto che assegna contributi già deliberati.
- **Preferiti** salvati sul dispositivo (`localStorage`, chiave `atlante-fvg:bandi-preferiti`) con filtro dedicato; **calendario ICS** per il singolo bando e per tutte le scadenze visibili (eventi di un giorno alla scadenza, con il collegamento alla pagina ufficiale).
- **Scheda del comune**: collegamento «Bandi che nominano il comune». L'elenco dei comuni con nome e slug per le pagine autonome è `dati/comuni_slug.json`.
- **Limiti**: solo l'elenco della Regione (niente Stato, Unione europea, PNRR, GAL, fondazioni); le voci che rimandano al portale `bandiformazione.regione.fvg.it` non hanno il dettaglio; dotazione e contributo massimo compaiono solo se la pagina li scrive con un'etichetta. Se la lettura fallisce o l'elenco sembra incompleto restano i dati di prima; le pagine non lette sono segnalate.
- **Prova**: `node prove/bandi.js`.

## Osservatorio delle opere pubbliche

La pagina `opere/` mostra i lavori pubblici con CUP localizzati in Friuli Venezia Giulia dai dati OpenCUP già presenti nell'archivio (`dati/Opere_pubbliche_OpenCUP_*.txt`, letti nel browser; `dati/opere_meta.json` con data dei dati, colonne e file, scritto da `scripts/aggiorna_opere.py`). Una scheda per CUP (le righe per progetto e comune sono raggruppate: la stessa opera non si conta due volte) con descrizione, comuni, ente responsabile, settore e categoria, costo e finanziamento previsti, fonti di copertura dichiarate, stato amministrativo del CUP, anno della decisione e data del CUP, fonte e data dell'ultimo aggiornamento, collegamento all'archivio dei finanziamenti con lo stesso CUP. Ricerca per descrizione, CUP o ente, comune, anno, stato, settore, solo opere in un comune; totali con il criterio di conteggio (si sommano solo le opere in un solo comune con costo noto); CSV.

Avvertenze scritte nella pagina: lo stato del CUP non dice se i lavori sono iniziati o finiti e l'Atlante non lo deduce; date previste ed effettive di inizio e fine lavori non sono nella fonte; il costo è quello previsto alla decisione. Collegamento dalla scheda del comune («Schede delle opere di…»). Prova: `node prove/opere.js`.

## Finanziamenti regionali (atti di concessione)

La pagina `finanziamenti/` è l'archivio dei vantaggi economici concessi dalla Regione e dagli enti che pubblicano nella sua Amministrazione trasparente (Comuni, aziende sanitarie, ERSA, FVG Plus, Consiglio regionale e altri), sezione «Concessione e attribuzione di vantaggi economici» (articoli 26 e 27 del decreto legislativo 33/2013; articolo 7 della legge regionale 7/2014). `scripts/aggiorna_finanziamenti.py` esporta il CSV ufficiale a finestre di dieci giorni (il server rifiuta gli intervalli lunghi e spesso risponde 502 o 503: si riprova, si spezza a cinque giorni, e le finestre non scaricate restano elencate nell'indice), scrive un file per mese di pubblicazione in `dati/fin/AAAA-MM.txt` (stesso formato compresso degli altri fogli) e l'indice `dati/finanziamenti_indice.json` (mesi, totali, enti, settori, controlli, registro degli errori, esito dell'ultima lettura). Il flusso `.github/workflows/aggiorna-finanziamenti.yml` lo esegue ogni mercoledì sugli ultimi quaranta giorni; con `--da` si ricarica un periodo.

- **Una riga = un beneficiario in un atto**; gli atti con più beneficiari sono collegati dalla chiave (ente, anno, numero) e contati una volta. Le righe identiche esportate due volte sono scartate e contate nei controlli.
- **Fasi**: la fonte pubblica importo concesso ed erogato; stanziamenti e impegni non sono pubblicati e non si deducono. I totali sommano solo importi dello stesso tipo sulle righe filtrate e il criterio è scritto nella pagina.
- **Territorio** solo con criterio documentato, mostrato accanto al valore: ente concedente = Comune; CUP localizzato in OpenCUP (se in più comuni, importo non ripartito); comune nominato nell'oggetto. Mai dalla sede del beneficiario. Gli atti regionali senza comune restano «ambito regionale o non indicato».
- **Persone fisiche**: nome e codice fiscale non ripubblicati (restano ente, finalità, importo). **Settore**: classificazione indicativa da parole chiave (`SETTORI`).
- **Collegamenti**: ricerca sul portale per numero e anno dell'atto, atto di concessione e bando quando la fonte dà il collegamento, scheda dell'opera per i CUP presenti in OpenCUP.
- **Controlli**: righe lette, duplicati scartati, importi non numerici, date mancanti, estremi assenti; tutto nell'indice e in fondo alla pagina. Se il portale non risponde restano i dati di prima e la pagina lo dice.
- Prova: `node prove/finanziamenti_pagina.js`.

## Servizi sul territorio

La pagina `servizi/` mette su una sola mappa (Leaflet, tessere OpenStreetMap) i punti con coordinate già nell'archivio: farmacie (con telefono e orari del dataset regionale), parafarmacie, guardie mediche, residenze per anziani, scuole statali (sedi degli istituti 2026/27, posizione ricavata dall'indirizzo con Nominatim e dichiarata «da verificare»: `scripts/geocodifica_scuole.py`, `dati/scuole_coord.json`) e fermate degli autobus (rete TPL FVG, con il collegamento agli orari). `scripts/prepara_servizi.py` costruisce `dati/servizi.json` con fonte e data di consultazione per categoria e il centro di ogni comune; gira ogni lunedì con i dati aperti. Gli impianti sportivi del registro CONI non hanno indirizzo e restano fuori.

Si parte da un comune, da un indirizzo (Photon, limitato alla regione), da un punto toccato sulla mappa o dalla posizione del dispositivo, chiesta solo premendo il pulsante e mai inviata all'Atlante né messa nell'indirizzo della pagina. L'elenco a fianco dà i servizi più vicini con la distanza **in linea d'aria**: percorsi stradali e tempi di viaggio non sono mostrati perché non c'è un servizio di calcolo integrato, e la pagina lo scrive. Lo stato (categorie, punto, comune) è nell'indirizzo. Prova: `node prove/servizi.js`.

## Stradario

La pagina `stradario/` è la versione regionale della «Mappa di Roveredo in Piano» di costalonga.org: mappa stradale
(OpenStreetMap) e satellitare (Esri) di tutto il Friuli Venezia Giulia, ricerca di vie, piazze e luoghi con il
geocodificatore Photon (dati OpenStreetMap, limitato ai confini della regione, senza le fermate dell'autobus), scelta
rapida di uno dei 215 comuni, posizione del telefono e collegamento condivisibile. Aperta con `?comune=<nome>` parte già
centrata sul comune con il segnaposto e il cartellino; un punto scelto resta nell'indirizzo come `#latitudine,longitudine,zoom`.
`scripts/genera_stradario.py` la genera prendendo i comuni, con le coordinate, dalla pagina Meteo. Mappa e ricerca sono
scaricate dal browser di chi visita la pagina; la posizione, se richiesta, resta sul dispositivo.

## Meteo e Catasto

Due applicazioni già pubblicate su costalonga.org sono portate nell'Atlante con la sua grafica; contenuti, fonti e
funzioni restano quelli dell'originale.

| Pagina | Origine | Come si aggiorna |
|---|---|---|
| `meteo/`: previsioni dei 215 comuni, collegata dalla scheda di ogni comune e dalla pagina delle allerte | repository `GuidoCostalonga/meteo` | `python scripts/porta_meteo.py <index.html della pagina Meteo FVG>` |
| `catasto/`: foglio e particella sulla mappa, con la cartografia dell'Agenzia delle Entrate | repository `GuidoCostalonga/catasto-map` (solo la parte che gira nel browser) | `python scripts/porta_catasto.py <cartella del repository catasto-map>` |

I due programmi sostituiscono intestazione, colori e caratteri, cambiano indirizzi e anteprime in atlantefvg.it e
si fermano con un errore se l'originale cambia nei punti da adattare. Il catasto passa dal proxy Cloudflare
`catasto-map-proxy`, che deve avere `https://atlantefvg.it` fra le origini ammesse (`ALLOWED_ORIGINS`): senza, la mappa
si vede ma l'identificazione della particella non risponde.

## Opere pubbliche

Dai dati aperti [OpenCUP](https://www.opencup.gov.it) (Presidenza del Consiglio dei ministri, DIPE, licenza CC BY 4.0),
archivio del Nord Est aggiornato ogni mese. `scripts/aggiorna_opere.py` lo scarica (circa 900 MB), lo legge senza estrarlo
e tiene solo i lavori pubblici (natura 03) localizzati in Friuli Venezia Giulia. Produce il foglio `Opere_pubbliche_OpenCUP`
(una riga per progetto e comune) e, per ogni comune in `const EXTRA`, il riepilogo della scheda e della mappa: progetti decisi
negli ultimi cinque anni, costo previsto e costo per abitante (solo progetti localizzati nel solo comune), i sei più grandi.
Il flusso `.github/workflows/aggiorna-opere.yml` lo esegue il 4 di ogni mese. **Chi finanzia le opere.** Dagli stessi dati si ricavano, per i progetti decisi negli ultimi cinque anni e localizzati in un solo
comune, la quota del costo previsto che sta in progetti con la Regione, lo Stato o l'Unione europea fra le fonti di copertura, e
la quota coperta dal solo comune (campi `finReg`, `finSta`, `finUE`, `finCom` di `const EXTRA`; riquadro nella scheda del comune,
righe del confronto, indicatori delle mappe). Una copertura può avere più fonti insieme e OpenCUP non dice quanto dà ciascuna:
le quote non si sommano a cento e non sono importi versati dagli enti. Si ricalcolano senza scaricare nulla con
`python scripts/aggiorna_opere.py --da-foglio`; con l'aggiornamento mensile si aggiornano da soli. Prova: `node prove/finanziamenti.js`.
**Serie storiche nella scheda del comune.** Due grafici nuovi: «Conti del comune negli anni» (spesa corrente e investimenti impegnati per abitante, dal foglio `Bilanci_comunali_sintesi`, letto quando si apre la scheda; compare con almeno due anni) e «Opere pubbliche decise ogni anno» (campo `opAnni` di `const EXTRA`: progetti e costo previsto per anno della decisione, ultimi dieci anni, solo progetti nel solo comune; l'anno in corso è parziale). Ogni grafico ha il testo alternativo con tutti i valori.
Non sono stati usati OpenCoesione (rifiuta gli accessi dall'estero, come Italia Domani) né il portale dati regionale, che non ha elenchi di contributi.
I dati non distinguono i progetti PNRR: il
portale Italia Domani non è raggiungibile dai server dell'aggiornamento automatico, che sono fuori dall'Italia.

## Allerte meteo e qualità dell'aria

Sono lette al momento dal browser di chi visita la pagina, senza passare dal repository.

| Contenuto | Fonte | Aggiornamento |
|---|---|---|
| Allerta di oggi e di domani per le quattro zone del Friuli Venezia Giulia (idrogeologica, idraulica, temporali) | Bollettino di criticità nazionale del Dipartimento della Protezione civile, [pcm-dpc/DPC-Bollettini-Criticita-Idrogeologica-Idraulica](https://github.com/pcm-dpc/DPC-Bollettini-Criticita-Idrogeologica-Idraulica), file `files/all/latest_all.zip` (licenza CC BY 4.0) | Ogni giorno verso le 16 |
| PM10, PM2,5, biossido di azoto e ozono per centralina | ARPA FVG sul portale dei dati aperti della Regione (dataset `qp5k-6pvm`, `d63p-pqpr`, `ke9b-p6z2`, `7vnx-28uy`) | Dati validati, circa una settimana di ritardo |

Dal bollettino la pagina scarica solo l'indice dell'archivio e le due tabelle delle zone (poche decine di KB) con richieste
parziali; se il browser non le permette, scarica l'archivio intero (4,6 MB). La zona d'allerta di ogni comune è fissata
nella pagina (`ZONA_COM`) secondo gli elenchi dei comuni del bollettino del 6 ottobre 2026: 45 comuni nella zona A,
61 nella B, 102 nella C, 7 nella D.

## Aggiornamento automatico

Ogni lunedì il flusso «Aggiorna i dati» aggiorna **un quarto delle fonti a rotazione**: in quattro settimane tutto ciò
che si può riscaricare in automatico è aggiornato. Il gruppo lo sceglie `scripts/aggiorna_dati.py`, contando le
settimane da lunedì 5 gennaio 2026 (`--quale-gruppo` lo stampa; `--gruppo N`, `--tutti` e `--prova` per le prove).

| Gruppo | Fonti |
|---|---|
| 1 | Anagrafe regionale degli amministratori (amministratori, enti locali, elezioni; nel registro sindaco, data di aggiornamento, prossime elezioni, incarichi), farmacie, parafarmacie, guardie mediche, residenze per anziani, accessi a internet, siti inquinati, protezione civile, elezioni comunali 2024, 2025 e 2026, patrimonio regionale, partecipate |
| 2 | Turismo comunale (con arrivi, presenze e serie per anno del registro e della scheda), strutture ricettive, agriturismi, fattorie didattiche, operatori biologici |
| 3 | Commercio di 13 comuni, centri commerciali, commercio ambulante, redditi IRPEF, lavoro, scambi con l'estero, veicoli |
| 4 | Rifiuti, stazioni e sensori meteo, ciclovie, piste ciclabili, rete viaria, opere pubbliche OpenCUP e controllo delle fonti da aggiornare a mano |

- 55 fogli del portale dei dati aperti della Regione e 3 dell'anagrafe degli amministratori: lo script tiene solo le
  colonne già pubblicate, così i contatti dei privati restano fuori anche se la fonte li aggiunge; ricollega le righe ai
  comuni (anche quelli fusi o scritti in forma abbreviata), ricalcola conteggi, totali del registro e punti della mappa.
  Prova del 6 ottobre 2026: tutti i 58 fogli si ricostruiscono identici dalla fonte, salvo 10 righe che ora risultano
  collegate al loro comune.
- La rete degli autobus (`scripts/aggiorna_autobus.py`) si controlla ogni lunedì, perché gli orari cambiano in date
  precise; il file si riscrive solo se cambiano fermate o percorsi.
- Fonti da aggiornare a mano (Annuario statistico, scuole, ISTAT, ISPRA, CONI, RUNTS, FIDAL, Consiglio regionale):
  `scripts/controlla_fonti.py`, nel gruppo 4, confronta data e versione dichiarate dal sito con quelle salvate in
  `dati/fonti_manuali.json` e, se sono cambiate, apre o aggiorna su GitHub la segnalazione «Fonti da aggiornare a mano».
  RUNTS, FIDAL e Consiglio regionale non dichiarano né data né versione: vanno controllati a vista.
- Si pubblica solo se qualcosa è cambiato. Se un foglio non si scarica o cambia struttura resta com'è e l'esito lo
  segnala. Si può avviare a mano da Actions, «Aggiorna i dati», «Run workflow», scegliendo il gruppo o «tutti».

## Dati personali

Dall'archivio sono tolti telefoni, email, PEC, siti, indirizzi, partite IVA e nomi dei rappresentanti legali di
associazioni, imprese e strutture ricettive. Restano i nomi di enti e imprese come iscritti nei registri pubblici e
i dati di amministratori, uffici e servizi pubblici.

## Seconda fonte: «Regione FVG Dati»

Dalla banca dati «Regione FVG Dati» (versione 5 del 16 settembre 2026, file fornito
dall'autore) sono stati aggiunti solo i contenuti assenti dal database:

| Contenuto | Fogli |
|---|---|
| Integrazioni ISTAT: età, stranieri, bilancio demografico 2025, serie 2002-2026, previsioni al 2050, cittadinanze | `RC26_Int_19_1` … `RC26_Int_19_6` |
| Redditi IRPEF 2024 per comune (Dipartimento delle Finanze) | `RC26_Int_13_1` |
| Piano economico finanziario dei rifiuti e servizio idrico (AUSIR) | `RC26_Int_2_1`, `RC26_Int_2_2`, `RC26_Int_4_1` |
| Terzo settore, sport e cultura per comune | `RC26_Int_16_1`, `RC26_Int_18_1`, `RC26_Int_18_2` |
| Società sportive del Registro CONI 2.0 (1.537) | `Sport_CONI_2026` |
| Associazioni culturali censite (178) | `Associazioni_culturali_2026` |
| Dati di dettaglio del RUNTS (volontari, dipendenti, PEC, forma giuridica) e 18 enti in più | `RUNTS_dettagli_set_2026` |
| Tre tavole dell'Annuario assenti dai fogli C26 | `RC26_Tav_4_4_completa`, `RC26_Tav_4_5_bis`, `RC26_Tav_7_3_bis` |
| Cartine dell'Annuario trascritte per comune e per regione | `Cartine_comunali_2026`, `Cartine_regionali_2026` |
| Glossario e presentazione dei capitoli | `Glossario_Annuario_2026`, `Annuario_2026_capitoli` |

Le altre 293 tavole e grafici dell'Annuario erano già nei fogli C26 e non sono stati
duplicati. Le classi delle cartine sono state lette dall'immagine pubblicata.

## Avvertenze

- Totale dei residenti al 31 dicembre 2025: 1.193.496, uguale nel volume «Regione in cifre 2026»
  (tavole 1.1 e 19.2), nella somma dei 215 comuni e nel bilancio demografico mensile ISTAT 2025
  (dato provvisorio, letto il 6 ottobre 2026 su https://demo.istat.it/app/?i=D7B&l=it). Il 1.194.496 compare
  solo nella «Sintesi dei dati» di cinque pagine del 21 settembre 2026 e non trova riscontro.
- Nel foglio Rifiuti_comunali del file originale l'anno è memorizzato come decimale
  (1,998 al posto di 1998; 2 al posto di 2000): la pagina lo mostra come anno intero.
- Le righe intestate a comuni poi fusi sono attribuite al comune attuale; quelle intestate a
  frazioni, a voci «NON DEFINITO» o a località fuori regione restano senza comune.
- Nei fogli senza colonna del comune il filtro cerca il nome del comune nel testo.

Realizzato da Guido Costalonga.

## Revisione dell'8 ottobre 2026: criticità di lettura su computer e telefono

- **Confronto**: i sei selettori portano il testo breve «Comune 1…6»; i comandi (Azzera, Comuni di taglia simile) compaiono solo
  dopo la scelta e le azioni secondarie stanno nel menu «Condividi e scarica» (link, condivisione, copia per Excel, CSV, Excel);
  senza comuni resta un messaggio compatto al posto della tabella, senza altezza minima; se il filtro territoriale ha un comune,
  l'avvio propone «X e i comuni di taglia simile».
- **Pagina iniziale**: «Il mio Comune» e il filtro territoriale sono un solo blocco con un solo selettore; i servizi aggiornati
  sono raggruppati per tema (Trasporti e strade, Meteo e ambiente, Risorse pubbliche, Territorio), ogni gruppo su una riga.
- **Mappe**: legenda nella colonna a lato su desktop, così non copre il Tarvisiano; un solo campo «Indicatore» con ricerca ed elenco
  a tendina (`#cercaInd` con ruolo combobox, `#listaInd`; il `select` nascosto resta il portatore dello stato); etichette allineate;
  sul telefono il riquadro segue le proporzioni della regione (10/9) e i nomi dei capoluoghi sono più grandi; «Servizi sulla
  mappa» con la descrizione sotto il titolo nelle colonne strette; esportazioni nel menu «Scarica l'immagine».
- **Archivio**: righe su una sola riga (valori troncati con il testo completo al passaggio e nel dettaglio della riga), ombra sui
  bordi e avviso «la tabella continua a destra» quando serve (classe `scorri-x`, usata anche nel confronto); la fonte è mostrata
  con un nome leggibile (`descriviFonte`, titoli del portale dei dati aperti letti dal foglio `Catalogo_OpenData`); i nomi dei
  fogli nell'elenco laterale vanno a capo.
- **Autobus**: «Linee con più corse» spiega che il riquadro colorato è il numero della linea e mostra a destra le corse
  programmate; sotto la mappa sono elencate le linee che proseguono fuori regione (`tpLineeFuori`, tracciato oltre il riquadro
  delle fermate regionali).
- **Filtro territoriale compatto** nelle pagine Metodo, Autobus e Allerte e aria: una riga con lo stato e il pulsante «Scegli un
  comune» / «Cambia» che apre i campi (`FILTRO_COMPATTO`).

## Colori delle liste nelle mappe elettorali (8 ottobre 2026)

Le tre mappe «Lista più votata» (regionali 2023, europee 2024, politiche 2022) e l'elenco «Come ha votato» nella scheda del
comune usano colori vicini a quelli consueti dei partiti (`COLORI_LISTE`, `coloreLista`): blu scuro Fratelli d'Italia, verde Lega,
azzurro Forza Italia, azzurro chiaro per le civiche del centrodestra (Fedriga Presidente, Autonomia Responsabile), rosso Partito
Democratico, rosa e cremisi per Alleanza Verdi e Sinistra e Open Sinistra, giallo Movimento 5 Stelle, magenta Azione e Italia Viva,
giallo scuro Patto per l'Autonomia, arancione tenue per le civiche del centrosinistra, arancione Slovenska Skupnost, grigio SVP. Riferimento: i codici del modulo
«Partiti/Configurazione» di Wikipedia in italiano, letti l'8 ottobre 2026; le liste non riconosciute prendono i colori neutri della
tavolozza `CAT`. L'indicatore «Anno delle prossime elezioni comunali» resta con la tavolozza neutra.

## Sezione riservata «Elezioni regionali e comunali» (8 ottobre 2026)

La pagina `elezioni/` ospita il cruscotto delle elezioni regionali (2008, 2013, 2018, 2023) e comunali nei 215 comuni, con
intestazione, piè di pagina, colori e caratteri dell'Atlante. I contenuti non stanno in chiaro nel repository: il file
`elezioni/contenuto.json` è il frammento HTML (stile, dati, codice) compresso con gzip e cifrato con AES-GCM a 256 bit; la chiave
deriva dalla parola d'ordine con PBKDF2 (SHA-256, 300.000 giri, sale casuale). La pagina scarica il file, deriva la chiave nel
browser con WebCrypto, decifra, decomprime e inserisce il frammento; la parola d'ordine non viene mai trasmessa. La chiave resta in
`sessionStorage` (`atlante-fvg:elezioni-chiave`) finché la scheda è aperta; «Chiudi la sezione riservata» la cancella.
La pagina è `noindex`, non è nella sitemap ed è raggiungibile dalla pagina iniziale (gruppo «Voto») e dal menu «Altro».

Come aggiornare il contenuto (il file sorgente in chiaro non va mai pubblicato):
```
python3 -I scripts/prepara_elezioni.py <cruscotto.html> /tmp/frammento.html
PAROLA='…' node scripts/cifra_pagina.js /tmp/frammento.html elezioni/contenuto.json
```
Due funzioni sono state aggiunte dall'Atlante al cruscotto (`scripts/prefliste.js`, innestato da `prepara_elezioni.py`): nella lente della mappa
«Preferenze di un candidato» un filtro per lista e un campo di ricerca per nome accanto all'elenco (con avviso quando nessun candidato corrisponde); nella «Classifica dei candidati consiglieri» un filtro per circoscrizione (posizioni e quote ricalcolate nella circoscrizione; se il territorio scelto in alto è già una circoscrizione o un comune il filtro lo segue e resta bloccato); la sezione «Le preferenze di una lista, comune per comune»
(circoscrizione e lista a scelta: per ogni comune i voti alla lista, le preferenze a ciascun candidato e i totali di riga e di colonna, con
scarico in CSV; per il 2013 e il 2008 solo i totali di circoscrizione, come pubblica la fonte).
Nella vista «Comunali» i filtri sparsi nelle singole sezioni (anno, partito e ricerca nella tabella dei comuni; partito e ricerca nella
classifica dei consiglieri) sono stati sostituiti da un solo pannello «Filtri delle comunali» (`scripts/filtricom.js`), subito sotto gli
indicatori: elezione (ultima, penultima o terzultima di ogni comune, oppure un anno dal 2011 al 2026, con i soli comuni al voto quell'anno),
partito nel nome di una lista, dimensione del comune (quattro fasce di elettori alle regionali 2023), esito (candidato unico, più
candidati, ballottaggio, sindaco sostenuto da una lista di partito) e una ricerca per comune, sindaco o consigliere che agisce sulle
tabelle. I filtri valgono insieme per la mappa (i comuni esclusi restano in grigio, con il conteggio in legenda), per gli indicatori, la
sintesi, le liste di partito, il calendario, la classifica dei consiglieri e la tabella dei comuni; una riga di riepilogo dice quanti
comuni restano e con quali scelte, e «Azzera i filtri» riporta tutto all'ultima elezione. Aprendo un comune, la scheda parte dall'elezione
scelta nei filtri. Nella stessa revisione è stata corretta la regola di stile che nascondeva le sezioni delle regionali nella vista
«Comunali»: un commento davanti al selettore `body[data-vista]` ne impediva la riscrittura su `#elezioni`, e le due viste comparivano sovrapposte.
`prepara_elezioni.py` confina lo stile sotto `#elezioni`, lo porta alla tavolozza dell'Atlante (le variabili di base sono quelle di
`pagine.css`), rinomina le classi che si scontrano con lo stile comune (`campo`, `nota`), toglie intestazione propria, tema scuro
e scarico della pagina, e corregge i riferimenti al documento. Limite: una parola d'ordine breve resiste poco a un attacco a forza
bruta condotto fuori dal browser; la protezione serve a tenere la sezione fuori dalla consultazione pubblica, non a custodire segreti.

## Sezione riservata «Legge di stabilità 2027 e Legge collegata» (29 dicembre 2026)

La pagina `stabilita2027/` ospita il cruscotto delle leggi regionali 28 dicembre 2026, n. 15 (Legge collegata alla manovra di
bilancio 2027-2029) e n. 16 (Legge di stabilità 2027), costruito sui testi dei supplementi ordinari n. 35 e n. 36 al Bollettino
ufficiale della Regione (BUR) del 29 dicembre 2026: articolato completo, analisi di ogni comma, contributi e trasferimenti con importi
e scadenze, tabelle N e O Comune per Comune. Come per `elezioni/`, il contenuto non sta in chiaro nel repository:
`stabilita2027/contenuto.json` è il cruscotto compresso e cifrato con `scripts/cifra_pagina.js`. A differenza di `elezioni/`, il
cruscotto è una pagina completa con un suo stile: dopo la decifratura viene mostrato in un riquadro isolato (`iframe` su indirizzo
`blob:`), senza toccare lo stile dell'Atlante. La chiave resta in `sessionStorage` (`atlante-fvg:stabilita2027-chiave`) finché la
scheda è aperta. La pagina è `noindex`, non è nella sitemap e non è collegata dai menu: si raggiunge solo dall'indirizzo.

Come aggiornare il contenuto (il file sorgente in chiaro non va mai pubblicato):
```
PAROLA='…' node scripts/cifra_pagina.js <cruscotto.html> stabilita2027/contenuto.json
```
Vale lo stesso limite delle altre sezioni riservate: una parola d'ordine breve tiene la sezione fuori dalla consultazione pubblica,
ma non resiste a un attacco a forza bruta condotto fuori dal browser.

## Sezione riservata «Monitor della percezione pubblica» (10 ottobre 2026)

La pagina `monitor/` ospita il cruscotto che misura il tono di testate e social su politici, partiti e temi del Friuli Venezia
Giulia: indice netto da −100 a +100, menzioni all'ora, volatilità, sarcasmo, emozioni, temi caldi, fonti, flusso delle menzioni
e allerte di crisi o di consenso, con la casella «Politico o partito da monitorare» che filtra tutto su un nome (fino a cinque
varianti separate da virgola). Mostra solo dati reali: finché il servizio non è collegato la pagina resta vuota e lo dice
in un avviso.

Funziona come la sezione Elezioni: `monitor/contenuto.json` è il frammento (stile, struttura, Chart.js 4.4.1 e programma)
compresso e cifrato con AES-GCM; la chiave deriva dalla parola d'ordine con PBKDF2 e si calcola solo nel browser, resta in
`sessionStorage` (`atlante-fvg:monitor-chiave`) finché la scheda è aperta. La parola d'ordine non distingue maiuscole e minuscole:
si cifra e si verifica in maiuscolo. Chart.js viaggia dentro il frammento, quindi la pagina non scarica librerie da siti esterni.
La pagina è `noindex`, non è nella sitemap ed è raggiungibile dal menu di ogni pagina («Monitor percezione (riservata)»), dalla
pagina iniziale (gruppo «Voto») e dalla ricerca per argomento.

La grafica sta in `scripts/monitor_frammento.html` (tavolozza e caratteri di `pagine.css`, stile confinato sotto `#monitor`); il
programma è `app.js` del progetto sentiment-fvg di costalonga.org, che contiene anche il servizio Python di raccolta e analisi.
Per collegare il servizio si scrive il suo indirizzo in `data-servizio` di `#monitor` nel modello. Come aggiornare:
```
python3 -I scripts/prepara_monitor.py <sentiment-fvg/app.js> <chart.umd.min.js 4.4.1> /tmp/frammento.html
MANTIENI_SALE=1 PAROLA='…' node scripts/cifra_pagina.js /tmp/frammento.html monitor/contenuto.json
```
`prepara_monitor.py` controlla l'impronta SHA-384 di Chart.js prima di inserirla. Stesso limite della sezione Elezioni: una
parola d'ordine breve tiene la sezione fuori dalla consultazione pubblica, ma non resiste a un attacco a forza bruta condotto
fuori dal browser.

### Raccolta automatica dei dati reali (10 ottobre 2026)

Il cruscotto mostra solo dati reali, prodotti ogni 30 minuti da `.github/workflows/monitor.yml` con
`scripts/monitor_raccolta.py`:

1. legge le fonti di `scripts/monitor_fonti.json` (indirizzi verificati il 10 ottobre 2026): il sito della Regione
   (notizie dalla Giunta), ANSA Friuli Venezia Giulia, Il Gazzettino Nordest, Il Friuli, Telefriuli, Friuli Oggi,
   UdineToday, TriestePrima, Nordest24, Il Popolo (settimanale di Pordenone); tramite Google News, che ne riporta solo titolo e testata, Messaggero Veneto,
   Il Piccolo, Tribuna di Treviso, La Nuova Venezia e dodici quotidiani nazionali (Corriere della Sera, la Repubblica,
   La Stampa, Il Sole 24 Ore, il Giornale, Libero, Il Fatto Quotidiano, Il Messaggero, Avvenire, Il Tempo, Il Foglio,
   La Verità). Si tengono solo le notizie con un termine istituzionale o politico; per le testate venete e nazionali
   anche un riferimento al Friuli Venezia Giulia, ai capoluoghi o a un nome seguito. Messaggero Veneto e Il Piccolo non
   pubblicano un flusso proprio; Pordenone Today lo nega ai programmi automatici (risposta 403) ed è escluso;
2. cerca in più su Google News (e su Bluesky, se configurato) i nomi del segreto `MONITOR_NOMI`. Una persona o un luogo
   con nome e cognome («Luca Ciriani», «Roveredo in Piano») si segue ovunque, anche sulle testate nazionali; un partito o
   una parola sola («FdI», «Nadal») si tiene solo se il titolo cita il Friuli Venezia Giulia, un capoluogo o una persona
   seguita, altrimenti le notizie nazionali del partito (o del tennista) riempirebbero il giro;
3. analizza fino a 60 menzioni nuove per giro, prima quelle che citano un nome seguito e poi le più recenti
   (`MONITOR_MAX_PER_GIRO`, al massimo 20 minuti: le altre passano al giro
   dopo) con un modello linguistico **aperto e gratuito**, Qwen3 4B (licenza Apache 2.0, file GGUF quantizzato Q4_K_M,
   revisione `bc640142` di Hugging Face, impronta SHA-256 verificata a ogni giro), eseguito con llama-cpp-python sul
   computer di GitHub: nessun servizio a pagamento e nessun testo inviato a fornitori di analisi. Per ogni menzione:
   tono (positivo, neutro, negativo) e sua intensità, sarcasmo, emozione prevalente, un tema da un elenco fisso, persone
   e partiti citati, una motivazione breve. Circa 15 secondi a menzione. Limiti dichiarati: la sicurezza del giudizio è
   fissa (0,8), l'ostilità non è misurata (l'etichetta «Toni ostili» non compare), le varietà linguistiche sono lette ma non
   indicate; il sarcasmo è riconosciuto nei casi evidenti. Il modello e la libreria, compilata al primo giro, restano
   nella cache di Actions (circa 2,5 GB);
4. calcola le allerte (almeno 6 menzioni nelle ultime 2 ore, confronto con le 24 ore precedenti, pausa di 6 ore fra
   due allerte uguali) e le manda su Telegram se il bot è configurato;
5. pubblica lo stato **cifrato** nel ramo `monitor-dati` (un solo file, `dati.json`, riscritto a ogni giro senza
   storia): la chiave è la stessa della pagina (parola d'ordine con PBKDF2 sul sale di `monitor/contenuto.json`),
   quindi il cruscotto la usa senza chiedere altro e legge il file da raw.githubusercontent.com ogni 5 minuti.
   Restano 72 ore di menzioni e allerte e 30 giorni di impronte dei contenuti già visti.

**Cadenza.** La programmazione di GitHub parte spesso con ore di ritardo o salta (succede anche agli altri flussi
dell'Atlante), quindi ogni giro, finito il lavoro, attende che siano passati circa 30 minuti dal suo inizio e avvia da sé
il giro successivo. Il cron `11,41 * * * *` serve solo a riavviare la catena se si interrompe; `concurrency` tiene in coda
un solo giro. Per fermare la raccolta: annullare il giro in corso e togliere il segreto `MONITOR_PAROLA` (o disattivare
il flusso in Actions).

**Segreti** (Settings → Secrets and variables → Actions): `MONITOR_PAROLA` (la parola d'ordine della sezione)
obbligatorio; `MONITOR_NOMI` (nomi di politici e partiti separati da virgola: stanno nei segreti perché il
repository è pubblico), `BLUESKY_UTENTE` con `BLUESKY_PASSWORD_APP`, `TELEGRAM_BOT_TOKEN` con `TELEGRAM_CHAT_STAFF`
facoltativi. Senza `MONITOR_PAROLA` il lavoro termina subito, senza scaricare nulla e senza errori. Rigenerare `monitor/contenuto.json`
senza `MANTIENI_SALE=1` cambia il sale e quindi la chiave: il giro successivo non legge più lo stato precedente e riparte da zero.

Prova in locale: con il file del modello in `modelli/` (o indicato in `MONITOR_MODELLO_FILE`) e llama-cpp-python
installato, `MONITOR_PAROLA=… python scripts/monitor_raccolta.py stato.json nuovo.json`; per le parole da filtrare
via (per esempio «Lega Basket») c'è l'elenco «escludi» di `scripts/monitor_fonti.json`; i grafici del cruscotto usano l'ora di pubblicazione e, in questa modalità, 24 ore a intervalli di un'ora.

## Consiglio regionale: mozioni e ordini del giorno (10 ottobre 2026)

La banca dati degli atti di indirizzo del Consiglio regionale non offre dati aperti ed è un'applicazione a «postback»: la raccolta
avviene con un browser automatico (`scripts/consiglio/`, vedi `LEGGIMI.md`): per ogni atto della XIII legislatura l'indirizzo della
scheda, poi la scheda stessa (titolo, data di presentazione, proponenti, assessore competente, testo depositato), lo stato dai filtri
di ricerca (presentato in attesa di esame, esaminato e approvato, esaminato e non approvato, ritirato) e la composizione attuale dei
gruppi consiliari. `scripts/aggiorna_consiglio.py` unisce tutto in `dati/consiglio_atti.json`. La pagina `consiglio/` mostra gli atti
con ricerca per testo, tipo, gruppo del primo firmatario, stato, consigliere e assessore, i totali per stato e per gruppo, il
collegamento al testo depositato e alla scheda ufficiale, con scarico CSV. Raccolta del 10 ottobre 2026: 235 mozioni e 887 ordini del giorno. Interpellanze e interrogazioni non sono comprese.

## Bilancio della Regione (10 ottobre 2026)

`scripts/aggiorna_bilancio_regionale.py` legge i PDF dei rendiconti generali pubblicati nella pagina «Bilancio» della Regione
(conto del bilancio: gestione delle spese per missione e programma, gestione delle entrate per titolo), li converte in testo con
`pdftotext` (poppler) ed estrae le righe «TOTALE MISSIONE», «TOTALE PROGRAMMA» e «TOTALE TITOLO» con le colonne stampate nel
documento: previsioni definitive di competenza, impegni, pagamenti di competenza e totali per le spese; previsioni, accertamenti e
riscossioni di competenza per le entrate. Ogni anno è controllato contro il totale generale stampato nel documento e viene scritto
solo se torna al centesimo: i rendiconti dal 2021 al 2025 passano il controllo, il 2019 e il 2020 hanno un'impaginazione diversa
e restano esclusi. Scrive `dati/bilancio_regionale.json` (con la legge regionale di approvazione di ogni rendiconto). La pagina
`bilancio-regionale/` mostra, per l'anno scelto, i quattro valori di sintesi (totale delle missioni, peso della sanità, entrate
accertate, legge di approvazione), la tabella delle missioni con quota, pagato su impegnato e variazione sull'anno precedente,
i programmi della missione scelta, il confronto fra gli anni e le entrate per titolo; le partite di giro (missione 99 e titolo 9)
sono escluse dai totali salvo scelta diversa. Scarico CSV di tutti gli anni. Uso: `python3 scripts/aggiorna_bilancio_regionale.py`
(scarica circa 150 MB di PDF) oppure `--cartella` con i PDF o i testi già estratti.

## PNRR in Friuli Venezia Giulia (10 ottobre 2026)

`scripts/aggiorna_pnrr.py` legge gli open data di OpenPNRR (Fondazione Openpolis, licenza CC BY 4.0), che ripubblicano i dati
ufficiali di Italia Domani e del sistema ReGiS (il portale ufficiale rifiuta gli accessi dall'estero): `progetti.csv` (un progetto
per CUP con i finanziamenti) e `progetti_territori.csv` (localizzazione per comune con codice ISTAT). Tiene i progetti con almeno
un comune della regione fra i territori (5.044 al 13 giugno 2026) e scrive: i fogli `dati/pnrr/progetti_N.txt` (CUP, titolo,
missione e componente, misura, soggetto attuatore, finanziamento PNRR e totale, comuni, territori in Italia, codice locale),
`dati/pnrr_meta.json`, `dati/pnrr_cup.json` (i CUP, per il contrassegno nella pagina delle opere) e, in `const EXTRA`, per ogni
comune `pnN` (progetti localizzati nel comune), `pnSolo` (nel solo comune), `pnFin` e `pnFinAb` (finanziamento PNRR dei progetti
nel solo comune, totale e per abitante) e `pnTop` (i sei più finanziati). I progetti su più comuni o nazionali contano in ogni
comune ma non sono ripartiti; i pagamenti non sono usati perché nel file non sono riconducibili con certezza a importi cumulati
per progetto. Pagina `pnrr/` (ricerca per testo, comune, missione e soggetto attuatore, totali, scheda per CUP, CSV), gruppo «PNRR»
delle mappe, riquadro nella scheda del comune, argomento del dossier, contrassegno «PNRR» e filtro nell'osservatorio delle opere.
Uso: `python3 scripts/aggiorna_pnrr.py --aggiornati AAAA-MM-GG` (scarica circa 140 MB) oppure `--cartella` con i file già scaricati.

## Copertura del trasporto pubblico per comune (10 ottobre 2026)

`scripts/aggiorna_trasporto.py` legge gli orari TPL FVG già scaricati per la pagina `orari/` (`dati/orari/indice.txt` e i file dei
percorsi, dal GTFS pubblicato da BusOne) e calcola per ogni comune le corse di autobus che fermano almeno una volta nel comune in un
giorno (mediana dei giorni feriali, dei sabati e delle domeniche del periodo di validità), le linee con almeno una corsa in un giorno
feriale e le fermate con sede nel comune; scrive il campo `tp` in `const EXTRA` (`fer`, `sab`, `dom`, `linee`, `ferm`, `v`, `da`, `a`).
Ne derivano il gruppo «Trasporto pubblico» delle mappe (corse feriali, corse per 1.000 abitanti, sabato, domenica, linee, fermate),
la voce nel menù, il riquadro «Autobus: copertura del servizio» nella scheda del comune e l'argomento «Trasporto pubblico» del
dossier. Una corsa che attraversa più comuni conta in ciascuno; le 204 fermate senza comune noto non entrano nel conto. Si rilancia
dopo ogni aggiornamento degli orari (`--prova` non scrive nulla).

## Comunità linguistiche tutelate (10 ottobre 2026)

`scripts/aggiorna_lingue.py` legge la tavola 21.1 dell'Annuario statistico regionale 2026 («Comuni con presenza di comunità
linguistiche», situazione al 31 dicembre 2025, fonte ISTAT, ARLeF e Regione), già nell'archivio in `dati/C26_21_comunitalinguistich_0.txt`,
e scrive in `const EXTRA` per ogni comune il campo `ling` con il nome ufficiale nelle lingue tutelate (`f` friulano, `s` sloveno,
`t` tedesco): 173 comuni nel territorio di tutela del friulano, 32 della minoranza slovena, 6 germanofoni (a Paluzza solo Timau).
Ne derivano l'indicatore categoriale «Comunità linguistiche tutelate» (gruppo Comunità delle mappe, voce nel menù, argomento
«Comunità linguistiche» del dossier con i nomi ufficiali) e il riquadro «Comunità linguistiche» nella scheda del comune.
La cartina 21.1 dell'Annuario, letta dall'immagine, resta disponibile a parte. Si rigenera con `python3 scripts/aggiorna_lingue.py`
(con `--prova` non scrive nulla).

## Strutture ricettive (14 ottobre 2026)

La pagina `strutture/` è l'archivio delle strutture ricettive del Friuli Venezia Giulia: 3.184 strutture del portale ufficiale
PromoTurismoFVG e 1.013 voci presenti nel solo registro regionale (dati aperti), con la provenienza sempre visibile. Base: il file
«Strutture ricettive FVG 2026» (dati estratti il 14 ottobre 2026), convertito in `dati/strutture_ricettive.json` (record compatti,
testi ripetuti in un dizionario; note di metodo, parametri dei prezzi e verifica dei collegamenti del file).

- **Pagina**: mappa per comune (Leaflet, OpenStreetMap; un cerchio per comune con il numero di strutture filtrate, raggruppati quando
  sono vicini; la posizione è il centro del comune, coordinate da Wikidata per codice ISTAT), ricerca libera, filtri a scelta multipla
  (provenienza, provincia, comune, tipologia, zona e base del prezzo, riscontro nel registro, stato del sito web), presenza di telefono,
  posta elettronica, sito, CIN e scheda ufficiale, intervalli numerici (posti letto, camere, bagni, posti letto per camera, prezzi),
  filtri attivi rimovibili, ordinamento, elenco o tabella, scheda di dettaglio con collegamento alla scheda del comune nell'Atlante,
  esportazione CSV e stampa. `?comune=<slug>` apre la pagina già filtrata sul comune.
- **Prezzi**: sempre «prezzi medi stimati» di zona, calcolati con le formule e i parametri del file; mai prezzi ufficiali.
- **Aggiornamento mensile**: `.github/workflows/aggiorna-strutture.yml` parte ogni lunedì e prosegue solo se il giorno del mese è
  fra 1 e 7 (il primo lunedì del mese); si avvia anche a mano da Actions. `scripts/aggiorna_strutture.py` rilegge l'elenco ufficiale
  per tipologia del portale (con più ordinamenti, perché il portale a volte restituisce pagine vuote, fino al totale dichiarato),
  ogni scheda e i nove elenchi aperti della Regione, e cambia un dato solo se la fonte lo dice in modo esplicito: le regole sono
  nell'intestazione dello script. Le copie degli elenchi aperti usate come riferimento sono in `dati/strutture_ricettive_fonti.json`.
  I casi dubbi finiscono nell'elenco «da verificare» della pagina («Fonti, metodo e limiti»); se le fonti rispondono in modo anomalo
  il flusso si ferma senza cambiare nulla. Prova senza scrivere: `python scripts/aggiorna_strutture.py --prova`.

## Barra in alto ridotta al solo «Menù» (8 ottobre 2026)

Su computer la barra in alto non elenca più le pagine: resta il pulsante «Menù» (già «Argomenti»), che apre il pannello con la riga
«Vai a» (le sezioni della pagina principale), la riga «Altre pagine» (le pagine autonome: Orari, Meteo, Bandi, Opere, Finanziamenti,
Servizi, Stradario, Catasto, Elezioni) e i temi. Nel tema «Amministrazione ed elezioni» la prima voce «Dati elezioni» porta alla
sezione riservata `elezioni/` (voce di tipo `p`, collegamento a una pagina). Sul telefono la barra in basso (Inizio, Mappe, Confronto,
Comuni, Altro) resta com'era. Anche le pagine autonome (Orari, Meteo, Bandi, Opere, Finanziamenti, Servizi, Stradario, Cosa è cambiato,
Elezioni) hanno in alto solo il marchio e il pulsante «Menù», con l'elenco completo delle pagine su due colonne; Catasto non aveva una barra.

## Sezione riservata «Osservatorio sondaggi» (13 ottobre 2026)

Pagina `sondaggi/`, protetta come le altre sezioni riservate: la parola d'ordine deriva nel browser la chiave
(PBKDF2, 300.000 giri) che decifra il frammento `contenuto.json` e, con la stessa chiave, l'archivio dei dati
pubblicato cifrato nel ramo `sondaggi-dati`. Nessun dato in chiaro nei file pubblici; la chiave resta in
`sessionStorage` (`atlante-fvg:sondaggi-chiave`) finché la scheda è aperta. La pagina è `noindex`, fuori
dalla sitemap, raggiungibile dal menu di ogni pagina («Osservatorio sondaggi (riservata)») e dagli strumenti
della pagina iniziale.

Che cosa contiene: le rilevazioni demoscopiche pubblicamente reperibili (intenzioni di voto per partito e
coalizione, scenari e candidati, fiducia in leader, Governo e istituzioni, problemi prioritari, economia,
servizi, temi di attualità), separate fra Italia e Friuli Venezia Giulia (solo rilevazioni dichiarate dalla
fonte come regionali o locali: i dati nazionali e del Nord Est non sono attribuiti alla regione), per
istituto, con la scheda di ogni rilevazione (istituto, committente, editore, date delle interviste, campione,
metodo, nota metodologica, testo originale delle domande, valori, fonti cliccabili, limiti) e lo stato degli
aggiornamenti (ultimo tentativo, ultimo riuscito, ultima rilevazione disponibile).

Viste: Panoramica, Italia, Friuli Venezia Giulia, Istituti (elenco ricercabile con pagina per istituto),
Percezioni (per argomento), Archivio (tabella con ricerca, filtri e ordinamento, esportazione CSV ed Excel
con provenienza e note), Gestione (coda «da verificare», fonti, caricamento di documenti, correzioni con
cronologia, istituti e alias, serie dichiarate a mano, esecuzioni ed errori, «Aggiorna adesso»). I grafici
sono in SVG: una linea per soggetto, legenda selezionabile, intervalli di 6 mesi, 1 anno, 3 anni, tutto o
personalizzato, ingrandimento per trascinamento, tabella accessibile, esportazione SVG e PNG con titolo,
periodo, istituto e fonte. Nessuna media fra istituti, nessuna interpolazione; le fasce gialle segnalano oltre
sei mesi senza rilevazioni; i punti vuoti usano la data di pubblicazione quando la fine delle interviste non
è nota; le variazioni sono in punti percentuali rispetto alla rilevazione comparabile precedente dello stesso
istituto. Una sola osservazione viene mostrata come barre, non come andamento.

Aggiornamento: flusso `.github/workflows/sondaggi.yml`, ogni giorno alle 6 (Europe/Rome) e a richiesta dal
pannello (workflow_dispatch) in modalità incrementale, storico (recupero a lotti, riprendibile) o
ricontrollo. Un errore di una fonte non tocca le altre né i dati esistenti. Le estrazioni che non superano i
controlli di coerenza finiscono nella coda «da verificare», esclusa dai grafici; le correzioni manuali sono
protette dagli aggiornamenti successivi. Fonti, raggiungibilità, modello dei dati, regole di importazione e
limiti di protezione sono descritti in `scripts/sondaggi/LEGGIMI.md`. Prove: `prove/sondaggi.js`.

Restrizioni: `dati/sondaggi/restrizioni.json` applica il divieto di diffusione dei quindici giorni precedenti
le votazioni (legge 22 febbraio 2000, n. 28, articolo 8) nascondendo grafici, tabelle ed esportazioni delle
intenzioni di voto per la consultazione e il territorio interessati; l'archivio conserva i dati.
