# cliCHair "Fatti guidare da clichAIr" (ex Hair Quiz): documento fonte

Memoria tecnica del blocco guidato della homepage di clichair.ch (fino al 28.11.2026 si chiamava Hair Quiz). Va letto prima di ogni modifica e aggiornato alla fine (versioni, errori risolti, idee aperte).

Aggiornato al 28.11.2026, versione v7 (sulla bozza v3 r4.5.0.10, non ancora pubblicata).

## 0. Stato al 28.11.2026 (leggere per primo)

- **Codice in uso sulla bozza:** v7, 34.392 byte, file consegnato `2611281254_clichair-guida-clichair-v7.txt`. Incollato da Francesco alle 12:57 nel tema bozza **v3 r4.5.0.10** (`gid://shopify/OnlineStoreTheme/191284871549`), verificato identico al file (34.391 byte nel template, senza l'a capo finale).
- **Sul tema MAIN v3 r4.5.0.09** (`190848336253`) c'è ancora la v5 e la sezione QUIZ è **disattivata** (`"disabled": true` su `section_THkzdp`): il quiz è nascosto dalla homepage da settembre 2026. Nella bozza .10 la sezione è attiva: pubblicando la bozza il blocco torna visibile.
- **Black Week:** dal 27.11 al 30.11.2026 alle 23:30 il sito mostra ai visitatori il tema "v3 r4.5.0.09 (BFCM26)" (`190927241597`) tramite Shopify Rollouts, anche se il ruolo MAIN resta alla .09 (verificato il 28.11 alle 13:10: `Shopify.theme.name` = "v3 r4.5.0.09 (BFCM26)", nessun quiz). Regola di Francesco del 12.11.2026: le bozze si pubblicano solo dopo il periodo BFCM26. Quindi la .10 va pubblicata dal 1.12.2026 (oppure, se la vuole prima, il codice va incollato anche nel tema BFCM26, decisione sua).
- **La bozza .10 è stata ricreata il 28.11.2026 alle 12:27** (duplicato del live). La vecchia bozza .10 (`190927208829`) è stata cancellata: il lavoro del 23.11.2026 sulla pagina Contattaci (`templates/page.support.json`, commit `de387f9`) stava solo lì ed è andato perso. **Rifatto lo stesso giorno alle 13:20 sulla nuova .10** (commit del tema `dcfdb46`, 18 traduzioni, verificato in anteprima in IT, DE e FR): dettagli in `claude/2611281309_clichair-guida-clichair-v7-chiusura-sessione.md` §3.
- **Da fare prima o subito dopo la pubblicazione (Francesco):** un giro completo dal suo iPhone (Safari) con invio della richiesta; 2-3 profili nella chat, uno in tedesco, per leggere le risposte di clichAIr.
- **Non ancora fatto:** pixel personalizzato per leggere gli eventi in GA4; conferma del supporto Zipchat su `Zipchat.open`; decisione sul lato dell'icona di Zipchat sul telefono.

## 1. Cosa fa

- Blocco pieghevole in homepage. Chiuso: titolo "FATTI GUIDARE DA CLICHAIR", sottotitolo "Non sai cosa chiedere? 7 tocchi e clichAIr ti consiglia la routine", pulsante bordato rosso "INIZIA". A metà percorso, da chiuso: "RIPRENDI DA DOVE ERI / Domanda 3 di 7 / RIPRENDI".
- Aperto: percorso in 3 passi ("Rispondi a 7 domande", "Invia la richiesta a clichAIr", "clichAIr ti consiglia la routine"), 7 domande, schermata finale con riepilogo a chip, frase guida, due pulsanti ("CHIEDI A CLICHAIR" rosso pieno, "RICOMINCIA" bordato) e link "Mostra il messaggio per clichAIr".
- "Chiedi a clichAIr" apre la chat di Zipchat con la richiesta già scritta nel campo del messaggio (non inviata): il cliente controlla e invia. La richiesta viene anche copiata negli appunti come rete di sicurezza.
- Il blocco non dice mai che la routine è pronta: la consiglia clichAIr in chat.
- Lingue: EN, IT, DE, FR (da `request.locale.iso_code`, altrimenti inglese). Anche la richiesta è nella lingua del cliente.
- La parola "quiz" non compare più nei testi per il cliente (controllo nel patch v7). Restano invariati i nomi interni: `cq_state_v3`, classi `cq2`, evento `clichair_hair_quiz`, `source:'hair_quiz'`, blocco "Liquid Quiz", sezione "QUIZ".

### Titoli (chiave `tit`) e testi nuovi della v7

| Chiave | IT | EN | DE | FR |
|---|---|---|---|---|
| `tit` | Fatti guidare da clichAIr | Let clichAIr guide you | Lassen Sie sich von clichAIr beraten | Laissez-vous guider par clichAIr |
| `ask2` | Non sai cosa chiedere? 7 tocchi e clichAIr ti consiglia la routine | Not sure what to ask? 7 taps and clichAIr recommends your routine | Nicht sicher, was Sie fragen sollen? 7 Klicks und clichAIr empfiehlt Ihnen Ihre Routine | Vous ne savez pas quoi demander ? 7 clics et clichAIr vous conseille votre routine |
| `cont` | Riprendi da dove eri | Continue where you left off | Dort weitermachen, wo Sie waren | Reprenez où vous en étiez |
| `cta` | Inizia | Start | Starten | Commencer |

Regola di Francesco (28.11.2026): titoli, titoli delle domande e pulsanti tutti in maiuscolo, marchio compreso (CLICHAIR). Nelle frasi normali resta "clichAIr".

## 2. Principio fondamentale: il blocco raccoglie, clichAIr sceglie

Deciso da Francesco: il blocco NON nomina prodotti, gamme o marchi e non contiene regole che possono diventare obsolete. Raccoglie e formatta i dati, più istruzioni di metodo. La scelta dei prodotti spetta solo a clichAIr, guidato dal paragrafo HAIR QUIZ BRIEF (sezione 7). Ribadito il 28.11.2026: alla domanda "le domande indirizzano verso prodotti idonei?" ha scelto di lasciare tutto com'è per ora (sezione 14).

## 3. Dove vive

- Tema Horizon, `templates/index.json`, sezione `section_THkzdp` "QUIZ" (tipo `section`) > gruppo `group_mjBGHr` > blocco Custom Liquid `custom_liquid_aUwCDP` "Liquid Quiz", impostazione `custom_liquid`. Per ritrovarlo: cercare il blocco il cui `custom_liquid` contiene `cq2-root`.
- Il codice sta dentro il blocco, non in uno snippet: le impostazioni dei template sopravvivono agli aggiornamenti di Horizon, i file aggiunti no.
- Il blocco usa `--color-foreground` e `--color-background` di Horizon (oggi #333333 su #ffffff).
- Repository GitHub `fralati/main`, **branch `claude/clichair-ch-kfhmgz`** (il branch predefinito non contiene la cartella), cartella `shopify/`:
  - `snippets/clichair-hair-quiz.liquid`: il blocco pronto da incollare (compresso);
  - `src/clichair-hair-quiz.src.liquid`: sorgente leggibile, si modifica sempre questa;
  - `src/build.js`: comprime il sorgente (terser + csso);
  - `src/tests/`: `make_pages7.py`, `t6.js`, `shots7.js` (pagine simulate, batteria di test, screenshot);
  - `clichair-hair-quiz-reference.md`: copia di questo documento.

## 4. Limite di dimensione (importante)

Il limite documentato di un'impostazione Liquid è 50 KB, ma l'editor ha rifiutato 43.060 byte. Accettati: 34.886 (v4), 34.319 (v5), **34.500 (v6, 28.11.2026)**, 34.392 (v7). Regola: restare sotto 34.500 byte.

Come si resta sotto: CSS con variabili corte (mappa in `build.js`: `ink:i, bg:b, acc:a, line:l, soft:s, muted:m, pn:n, r:r, g:p`) e regole condivise, testi delle opzioni in array nell'ordine di QS, messaggi composti da pezzi, chiavi dei testi accorciate da terser (regex `mangle.properties` in `build.js`: ogni chiave nuova letta come `L.chiave` va aggiunta lì; mai nomi che esistono nel DOM come `open`, `close`). Una variabile CSS nuova non presente nella mappa fa fallire il build (`Error: var <nome>`).

Blocco unico sempre: Francesco non si fida della divisione in due blocchi.

## 5. Struttura del codice

- `<style>` con classi `cq2`. Markup minimo: `#cq2-root` (con `data-lang`), `#cq2-toggle`, `#cq2-body`, `#cq2-path`, `#cq2-stage`. Il resto lo genera lo script.
- Stato in localStorage, chiave `cq_state_v3` (risposte, `_step`, `_t`). Scade dopo 30 giorni; uno stato malformato viene scartato; se le risposte salvate non sono più valide si riparte dalla domanda 1.
- `#cq2-body` ha `inert` quando il blocco è chiuso (i controlli nascosti non si raggiungono con Tab).

### Le 7 domande (chiavi fisse)

| # | Chiave | Tipo | Opzioni |
|---|---|---|---|
| 1 | tex | una risposta, avanza da sola | straight, wavy, curly, coily |
| 2 | hair | una risposta, avanza da sola | fineflat, average, thickfull |
| 3 | colhist | più risposte; `natural` esclude solo le risposte sul colore (colored, greycover, lightened, bleached) | natural, colored, greycover, lightened, bleached, keratin, perm, heat |
| 4 | cond | più risposte, `healthy` esclusiva | healthy, dry, frizz, damaged, split, dull |
| 5 | scalp | più risposte, `normal` esclusiva, oily e dryscalp si escludono | normal, oily, dryscalp, dandruff, sensitive, thin |
| 6 | goal | massimo 2 (la terza viene rifiutata con un segnale visivo), smooth e curl si escludono | repair, hydrate, smooth, curl, colorprotect, antiyellow, volume, scalpbal, loss, shine |
| 7 | budget | una risposta, NON avanza da sola (è l'ultima) | essential (2 prodotti), complete (3-4), full (5 o più) |

Avanzamento automatico: 420 ms dopo il tocco, solo domande 1 e 2, non da tastiera, non con movimento ridotto; blocco di 350 ms contro il doppio tocco.

Testi nel sorgente: per ogni lingua `q` = array [titolo, domanda], `o` = array piatto delle 40 etichette nell'ordine di QS, `p.L` = le 7 etichette della richiesta. Aggiungere o spostare un'opzione richiede di aggiornare QS e gli array in tutte e 4 le lingue.

### La richiesta per clichAIr (IT, v7)

```
Ciao clichAIr! Ho risposto alle 7 domande su cliCHair.ch. Ecco il mio profilo: analizzalo e consigliami la routine giusta per me.

IL MIO PROFILO CAPELLI
- Texture naturale: ...
- Tipo di capello: ...
- Colore e trattamenti: ...; ...
- Stato dei capelli: ...
- Cute: ...

OBIETTIVO PRINCIPALE: ...
AMPIEZZA DELLA ROUTINE: Minima (2 prodotti)

COSA TI CHIEDO
1. Analizza gli INCI ... 2. Costruisci una routine di esattamente 2 prodotti ... 3. Dimmi cosa evitare ... 4. Rispondi in italiano ...
```

- L'intestazione "IL MIO PROFILO CAPELLI" / "MY HAIR PROFILE" / "MEIN HAARPROFIL" / "MON PROFIL CAPILLAIRE" non va cambiata: è il segnale che clichAIr riconosce.
- Più risposte alla stessa domanda sono unite con "; ". Saluto: IT "Ciao clichAIr!", EN "Hi clichAIr!", DE "Guten Tag clichAIr!", FR "Bonjour clichAIr !".
- Dalla v6 la richiesta in tedesco usa il "Sie" (come i testi dell'interfaccia). Francese e tedesco formali, italiano con il "tu". Niente trattini lunghi, niente "ß".

## 6. Passaggio alla chat (Zipchat)

- **Scoperta del 28.11.2026:** il widget di Zipchat su clichair.ch espone `window.Zipchat.open(opzioni)`. `{prefillMessage:testo}` apre la chat e scrive il testo nel campo (non lo invia); `{prefillMessage, submit:true}` o `{searchQuery}` lo inviano; `{open:true}` apre soltanto. Restituisce subito true/false. **Non è nella documentazione pubblica di Zipchat**: va chiesta conferma al supporto; se sparisse, resta il ripiego.
- Il blocco chiama `Zipchat.open({prefillMessage:txt,source:'hair_quiz'})` e in più copia la richiesta negli appunti. Ripiego se `Zipchat.open` non c'è: copia + clic sull'icona (`[data-zipchat="bubble-icon"],#bubble-icon`, anche dentro `#zipchat-shadow-host`), ma non se la chat è già aperta (l'icona è un interruttore: la chiuderebbe). Se anche la copia fallisce si apre il riquadro con il messaggio già selezionato.
- Onestà: il testo sotto il pulsante dice "Abbiamo aperto la chat con la tua richiesta già scritta: inviala. Se il campo è vuoto, incollala: l'abbiamo anche copiata."
- Icona di Zipchat: fissa in basso a sinistra (left 20 px, bottom 80 px, 48 px). Sul telefono copre la casella di una risposta o il bordo dei pulsanti; la riga resta toccabile. Spostarla a destra si fa dalle impostazioni di Zipchat e vale per tutto il sito (decisione di Francesco, aperta).
- Zipchat è agganciato anche alla barra di ricerca della home (blocco `ai_gen_block_ff365c3`): non va toccato.
- **Misura dell'uso:** `Shopify.analytics.publish('clichair_hair_quiz',{step:'open'|'done'|'ask'})`. Finché non esiste un pixel personalizzato che ascolta l'evento, i dati non arrivano da nessuna parte.

## 7. Paragrafo HAIR QUIZ BRIEF nel prompt di clichAIr

Sta nelle Additional Instructions (regola 475 del pannello Zipchat, v4.4.12, 9.988 caratteri su 10.000). Fonte del testo attuale: `claude/2611272330_clichair-additional-instructions-v4-4-12.txt` e `claude/clichair-zipchat-stato-attuale.md`. Non si tocca senza l'ok esplicito di Francesco, mostrando prima e dopo.

Contenuto in breve: un messaggio con l'intestazione "MY HAIR PROFILE" (in qualsiasi lingua) viene dal sito, la diagnosi è fatta, non fare domande; rispondere alle richieste numerate; rispettare esattamente l'ampiezza della routine; coprire ogni problema partendo dalla cute (sensibile o che prude non è forfora né grassa: linea lenitiva); controllare l'INCI sulla scheda prima di nominare un prodotto; chiudere con l'aggiunta al carrello.

Proposta non approvata: togliere la frase sulle PREFERENCE (il blocco non le invia più dalla v5), circa 100 caratteri liberi.

Motivo del paragrafo: in un test clichAIr aveva consigliato Clear Tonic (cute grassa/forfora) a una cute sensibile, invece di Gentle Relief Treatment.

## 8. Design approvato (v7, 28.11.2026)

Allineato ai valori misurati sulla homepage reale: pulsante PRO dell'hero (raggio 10 px, #a20000, 12 px/700, spaziatura .05em, maiuscolo, ombra `rgba(162,0,0,.35) 0 6px 18px`), schede recensioni (bianche, raggio 14 px, bordo 1 px), contenuto di pagina da x=40 a x=984 su 1024 px, font Inter.

- Radice `.cq2` = pannello grigio chiaro (`--cq-pn`: inchiostro al 5% sullo sfondo), raggio 14 px, padding 0 24 px (telefono 0 16 px). `.group-block:has(.cq2){padding-inline:0!important}` lo allinea al contenuto della pagina (stessi bordi dei pilastri).
- Intestazione senza linee; da aperto una linea sottile sotto. Pulsante "INIZIA" bordato rosso su bianco con leggera pulsazione.
- Risposte in schede bianche piene (tolto il vetro con blur), selezione con bordo scuro, tinta rossa leggera e spunta rossa.
- Pulsanti: raggio 10 px, 700, .78rem, spaziatura .05em, altezza minima 46 px. "AVANTI" rosso pieno con ombra; disabilitato = grigio pieno.
- Titoli delle domande in maiuscolo, `clamp(1.2rem,2.2vw,1.5rem)`.
- Telefono: una colonna; "AVANTI" resta fisso a 12 px dal fondo (`position:sticky`, `.cq2-nav{display:contents}`, `overflow:clip`), con un anello del colore del pannello.
- Accessibilità: focus visibile solo da tastiera, `aria-pressed`, semantica radio sulle domande a una risposta, `prefers-reduced-motion` rispettato, "Ricomincia" con conferma.

## 9. Test

- **Pagine simulate + Playwright** (Chromium preinstallato): `python3 make_pages7.py <file-compresso> <cartella>` (pagine IT/EN/DE/FR, sfondo bianco, finto `Shopify.analytics`, pagine `zc_<lingua>.html` con finto `window.Zipchat.open`, icona nella posizione reale), poi `node t6.js <cartella>`: deve finire con `ERRORS []`. Screenshot con `shots7.js`.
- **Anteprima reale:** `https://clichair.ch/it?preview_theme_id=<id bozza>` nel browser integrato (funziona con la sessione di Francesco). `theme_screenshot` di Shopify ha mostrato una pagina vecchia: non usarlo per giudicare l'aspetto.
- Scorrimento reale del tema: da 990 px in su scorre `.page-wrapper` (altezza 100dvh), sotto 990 px scorre la finestra; nessun antenato con overflow tra il blocco e lo scroller, quindi `position:sticky` funziona.
- Verificato sul reale il 28.11.2026 (bozza .10 con v7): desktop 1024 px (blocco da x=40 a x=984, titoli in maiuscolo, nessun errore), telefono 375x812 (una colonna, nessuno scorrimento laterale, "Avanti" a 12 px dal fondo); con la v6: clic reale su "Chiedi a clichAIr" con chat aperta e richiesta scritta nel campo, niente inviato, eventi open/done/ask partiti.
- Non verificabile da Claude: copia negli appunti in un browser normale, Safari su iPhone, risposte di clichAIr alla nuova richiesta. Nessun messaggio va inviato a clichAIr per conto di Francesco durante i test.

## 10. Consegna a Francesco

- Codice come file `.txt` (mai incollato in chat).
- Istruzioni: tema bozza > **Personalizza** (non "Modifica codice") > sezione QUIZ > blocco "Liquid Quiz" > campo "Codice Liquid" > sostituire tutto > Salva. La pubblicazione la fa lui.
- Dopo che ha incollato: rileggere `templates/index.json` e confrontare il `custom_liquid` con il file; guardare l'anteprima reale su computer e telefono.
- Prima di dire "puoi pubblicare": controllare nel registro (`claude/clichair-changelog.md`) se c'è un tema a tempo (Black Week, Rollouts) o una regola sulle pubblicazioni, e cosa mostra davvero il sito (`Shopify.theme.name` sulla pagina live).

## 11. Cronologia versioni

| Versione | Commit | Dimensione | Note |
|---|---|---|---|
| v1-v2 | | circa 47 KB | avatar SVG e ciocca che cambiavano con le risposte; poi semplificato |
| v3 | 78f8273 | | pulsante "Inizia il quiz" bordato rosso |
| v4 | d1d0afc | 34.886 byte | copia + apertura Zipchat, richiesta senza prodotti, regola dei 2 prodotti |
| v5 | 2798d72 | 43.060 byte | rifinitura completa; RIFIUTATA dall'editor |
| v5 blocco unico | 7f406c1 | 34.319 byte | pubblicata con Horizon 4.2.0.05 (26.09.2026); poi sezione nascosta da Francesco |
| v6 | non in git (sostituita dalla v7 lo stesso giorno) | 34.501 byte | 28.11.2026: chat aperta con la richiesta già scritta (`Zipchat.open`), copia come ripiego; `natural` esclude solo il colore; massimo 2 obiettivi con segnale; avanzamento automatico domande 1-2; stato con scadenza 30 giorni; eventi di misura; `inert`; tedesco in "Sie"; "Avanti" fisso su telefono |
| v7 | 419b67e | 34.392 byte | 28.11.2026: nome "Fatti guidare da clichAIr", titoli e pulsanti tutti in maiuscolo, grafica allineata alla homepage (pannello, schede bianche, pulsanti come l'hero), meno spazio vuoto. Sulla bozza .10 |

## 12. Errori già risolti

- (v5) Titolo "Riprendi" anche a blocco aperto; passo attivo che andava a capo; conferma con ruolo sbagliato; francese "de exactement"; codice da 43 KB rifiutato.
- (v6) Avanzamento automatico sull'ultima domanda senza modo di tornare indietro: l'ultima è manuale. Doppio tocco lento che rispondeva alla domanda successiva: semantica radio + blocco di 350 ms. Chat aperta ma copia fallita senza via d'uscita: si apre il riquadro del messaggio. Controlli nascosti raggiungibili con Tab: `inert`. `_step` non intero che mandava in errore: arrotondato e validato. Spazi francesi prima di : ? ! resi non separabili.
- (v7) `build.js` in errore per una variabile CSS nuova (`pn`) non in mappa.
- **Incidente del 28.11.2026:** il codice è stato incollato in "Modifica codice" dentro `sections/section.liquid` (file generico delle sezioni) invece che nel campo "Codice Liquid" del blocco; in `index.json` la sezione QUIZ aveva perso gruppo, blocco e impostazioni. Francesco ha risolto cancellando la bozza e duplicando di nuovo il live. Conseguenza: perso il lavoro non pubblicato della vecchia bozza (pagina Contattaci del 23.11.2026). Per il futuro: ripristinare i due file dalla copia del live invece di cancellare la bozza, e prima controllare nel registro cosa contiene la bozza.
- Upload del template via API non praticabile: il template si modifica dall'editor.

## 13. Idee aperte (proposte, non approvate)

1. Pixel personalizzato di Shopify che inoltra a GA4 i tre eventi (open, done, ask).
2. Conferma scritta del supporto Zipchat su `Zipchat.open` e `prefillMessage`.
3. Spostare l'icona di Zipchat a destra sul telefono (impostazioni Zipchat, tutto il sito).
4. Pulizia del paragrafo HAIR QUIZ BRIEF (frase sulle PREFERENCE) e chiusura con la skill "Carrello pronto".
5. Tabella di copertura completa (ogni risposta > prodotti acquistabili da un privato) e 10-12 profili di prova da leggere insieme (sezione 14).
6. Scheda "bisogno > linea" nella Knowledge Base di clichAIr.
7. Invio del profilo per email (funzione nuova, strategica).

## 14. Le domande portano ai prodotti giusti? (analisi del 28.11.2026)

Francesco ha chiesto se le domande indirizzano cliente e clichAIr verso prodotti chiaramente idonei. Risposta data: sì per indirizzare, non ancora misurato per garantire. Ha deciso: **"lasciamo per ora così"**.

Collezioni per bisogno su Shopify al 28.11.2026 (tutto il catalogo, prodotti solo PRO compresi; la visibilità ai privati non è stata verificata):

| Risposta | Collezioni | Prodotti |
|---|---|---|
| Forfora | cliCHair Dandruff (Inej Dandruff 2) | 5 |
| Cute grassa | cliCHair Oily Scalp | 3 |
| Cute sensibile | cliCHair Sensitive (Nika Gentle Relief) | 2 |
| Capelli che si diradano | cliCHair Hair Loss (Inej Loss Control 2, Nika New Density 2) | 4 |
| Niente riflessi gialli | cliCHair Blonde Care (No Glow Yellow 6, Frozen Blonde 6) | 14 |
| Colore che dura | cliCHair Color Care | 8 |
| Ricci definiti | cliCHair Curling (Edelstein Curly Up 7) | 11 |
| Volume | cliCHair Volume | 13 |
| Anticrespo e liscio | cliCHair Straightening | 25 |
| Riparare, idratare | Edelstein Reconstructive 7, Pure Verve 5, K-perfection 7, Fairy Silk 11, Inej Dry 3 | - |

Punti deboli noti: copertura sottile su cute sensibile e grassa; nessuna collezione per "cute secca"; più problemi con routine da 2 prodotti; regola del prompt "una gamma o un marchio" contro routine che mescolano marchi; su forfora e diradamento si resta nel cosmetico (nessuna promessa di risultato, UWG).
