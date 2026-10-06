---
name: clichair-prodotti-correlati
description: >-
  Gestisce i prodotti correlati e complementari del catalogo Shopify cliCHair, cioe' i metafield
  related_products e complementary_products dell'app Search & Discovery. Usare questa skill ogni
  volta che si parla di prodotti correlati, complementari, consigli o raccomandazioni di prodotto,
  cross-sell, upsell, related_products, complementary_products o Search & Discovery su cliCHair;
  ogni volta che si aggiunge, pubblica o archivia un prodotto o una shade (Vibrant, Grace, Gems,
  Pure Pigment) e i consigli vanno rigenerati; e ogni volta che qualcuno segnala consigli
  sbagliati, inutili o che portano a prodotti non acquistabili. Usarla anche quando la richiesta
  non nomina i metafield, per esempio quando qualcuno dice che nei correlati di un prodotto c'e'
  un solo articolo, chiede di aggiungere la ciotola fra i complementari, o segnala che certi
  consigli non hanno senso.
---

# Consigli di prodotto cliCHair

Il catalogo cliCHair.ch ha due campi di raccomandazione, popolati dall'app Search & Discovery:

| Metafield | Significato |
|---|---|
| `shopify--discovery--product_recommendation.related_products` | **alternative**: si comprano AL POSTO del prodotto |
| `shopify--discovery--product_recommendation.complementary_products` | **si usano INSIEME** al prodotto |

Entrambi sono di tipo `list.product_reference`.

Tenere separati questi due significati e' l'intera partita. Il catalogo e' arrivato con i due
campi usati in modo intercambiabile: l'igienizzante per le mani aveva come *alternative* ciotole
e pennelli, le 112 shade Vibrant avevano come *alternative* gli strumenti da colorazione.
Il risultato e' che il cliente vedeva consigli che non rispondevano a nessuna domanda: ne'
"cos'altro posso comprare invece di questo", ne' "cosa mi serve insieme a questo".

## Vincolo di progetto: i tag non si toccano

I tag dei prodotti sono **congelati**. Si leggono, non si modificano. Alcuni sembrano doppioni
(`Reconstruction` e `Reconstructive`, `Volume Up` e `Volumizing`) ma alimentano smart collection
diverse: rinominarli o unificarli svuoterebbe quelle collezioni. Lo stesso vale per i tag che
sembrano rumore (`Memo`, `Trend Up`, `Essential`): finche' non e' dimostrato che nessuna regola
li usa, restano.

Gli assi su cui si puo' scrivere sono i due metafield di raccomandazione. Tutto il resto
(tag, collezioni, product type, categoria standard, handle, URL) e' fuori perimetro salvo
richiesta esplicita.

## Filtri non negoziabili

Valgono su ogni lista, sempre. Sono le regole che impediscono i difetti trovati nel catalogo reale.

1. **Solo prodotti ACTIVE.** Mai raccomandare DRAFT o ARCHIVED. Il catalogo conteneva 22 rimandi
   a 6 prodotti non acquistabili: chi ci cliccava arrivava su una pagina dove non poteva comprare.
2. **Mai auto-riferimenti.** Un prodotto non compare fra i propri consigli (succedeva: Xflex
   After Shave 45 citava se stesso).
3. **Mai materiale marketing** (espositori, cataloghi, shopper, campioni, discovery box, carrelli)
   fra i consigli di un prodotto vendibile. Fra loro possono richiamarsi.
4. **Un solo formato per prodotto nei complementari.** Proporre lo stesso shampoo in 300 e 1000 ml
   nella stessa lista spreca uno slot. Nei *correlati* invece i formati diversi sono utili: sono
   una scelta reale per il cliente.
5. **Cap**: 6 correlati, 4-5 complementari. I temi Shopify ne mostrano 3-4, quindi l'ordine conta
   piu' della lunghezza: mettere davanti cio' che serve davvero.

## Le shade colore

Sono il blocco piu' grande (208 shade attive su 434 prodotti) e il piu' facile da sbagliare,
perche' sembrano tutte uguali e la tentazione e' dare a tutte lo stesso set.

### Correlati: vicinanza tonale

Il codice shade nel titolo (`5.22`, `10.1`, `4.07`) contiene già tutto: la cifra prima del punto
e' il **livello** (profondita', 1 nero -> 10/11 biondissimo), quelle dopo il **riflesso**.

| Riflesso | Significato | Famiglia |
|---|---|---|
| 0 | naturale | neutri |
| 1 | cenere | freddi |
| 2 | viola, iride | freddi |
| 3 | dorato | dorati |
| 4 | rame | caldi |
| 5 | mogano | caldi |
| 6 | rosso | caldi |
| 7 | tabacco, marrone | neutri |
| 8 | beige, perla | dorati |
| 9 | blu, freddo | freddi |

La regola che un colorista applica davanti alla cartella, e che quindi applichiamo noi:

- **stesso riflesso, livelli adiacenti** (fino a 3) -> la stessa tonalita' piu' chiara o piu' scura
- **stesso livello, riflessi vicini** (fino a 3) -> la stessa profondita' in tonalita' diverse

Sempre dentro la stessa linea e solo fra prodotti attivi. Lo script `scripts/build_shade_related.py`
lo fa in automatico, inclusi i casi fuori notazione: shade "intense" (`7.+`) trattate come naturale
rinforzato del proprio livello; serie superbleaching `90.x`, Grace `100`, `11.x`, Silver e Pearl Rose
ricondotte al livello 11; toner Vibrant `01`, `09`, `.COM19` al livello 11 col proprio riflesso.

**Le Gems sono un'eccezione**: shade fashion che non seguono la scala livelli (Lavender, Coral Pink,
Graphite). Si raggruppano per famiglia cromatica esplicita (freddi, viola, rosa, caldi, marroni,
scuri), mappata a mano nello script.

Le cartelle colore si propongono fra loro, non come alternativa a una tinta: nessuno compra una
cartella invece di un colore.

### Complementari: sviluppatore, strumenti del proprio brand, cura post-colore

In quest'ordine, perche' un tema che mostra solo i primi tre deve comunque proporre il necessario
per il servizio:

1. sviluppatore o attivatore della linea (obbligatorio per la miscela)
2. ciotola e pennello applicatore **del brand della shade**
3. cura post-colore (shampoo post-colore, balancer, stabilizzatore per le Gems)

Il vincolo sul brand e' reale e va verificato nel catalogo prima di scrivere: oggi il **mixer
esiste solo in versione NIKA**, Code Zero non ne ha. Quindi il mixer entra sulle linee NIKA e
resta fuori dalle Code Zero: mettere un accessorio NIKA accanto a una tinta Code Zero fa sembrare
il catalogo assemblato male. Se domani entra un mixer Code Zero, si aggiunge.

Gli ID dei prodotti di servizio (sviluppatori, ciotole, pennelli, mixer, cure post-colore) sono in
`references/ancore.md`. Verificarli prima di usarli: i prodotti vengono archiviati e sostituiti.

## I prodotti non colore

226 prodotti attivi, eterogenei. Si classificano su tre assi, letti da product type e tag esistenti:

- **ruolo**: shampoo, balsamo, maschera, leave-in, trattamento, styling, kit, strumento,
  abbigliamento, dopobarba, barba, rasatura, decolorante, sviluppatore, igiene, marketing
- **linea**: la linea commerciale (Fairy Silk, K-Perfection, Liss Komplex, Curly Up, INEJ...)
- **bisogno**: frizz, ricci, volume, riparazione, idratazione, colore, biondo, cute, anti-age...

### Correlati

Nell'ordine: altri formati dello stesso prodotto -> stesso bisogno in altre linee -> resto della
linea -> stesso brand. Il bisogno viene prima della linea: chi guarda uno shampoo anti-forfora
cerca un altro anti-forfora, non il balsamo della stessa linea.

Per lo styling l'ordine parte dal **tipo di prodotto**: gel con gel, cera con cera, spray con
spray. Un fluido leave-in o un termoprotettore sono alternative vere a una crema da brushing,
anche se il product type e' diverso: non fermarsi al tipo quando il bisogno coincide.

### Complementari

Gli step successivi del protocollo **della stessa linea**, in ordine: lavaggio -> balsamo o
maschera -> trattamento -> finish. Poi lo strumento o il mantenimento pertinente.

Attenzione alle **sotto-linee**: INEJ non e' una linea sola ma sette protocolli distinti
(Color Protect, Anti-Age, Dry, Smooth, Loss Control, Dandruff, Oily), e Healthy Scalp ne contiene
tre (Gentle Relief, New Density, Total Balance). Trattarle come un blocco unico fa proporre al
cliente dello shampoo Color Protect il balsamo Anti-Age: coerente col brand, sbagliato col bisogno.

Regole dedicate per famiglia:

| Famiglia | Complementari |
|---|---|
| strumenti colore (ciotole, pennelli, mixer) | sviluppatori e decoloranti |
| spazzole e pettini | leave-in e districanti |
| spazzola massaggiante | trattamenti per la cute |
| mantelle, camici, coprispalle | strumenti colore |
| dopobarba | creme e gel da rasatura, atomizzatore |
| decoloranti | sviluppatore, bond protector, anti-giallo |
| kit | i singoli prodotti del protocollo |
| campioni | il prodotto in formato pieno |
| igienizzante mani | mantelle monouso, coprispalle (non gli smacchiatori: sono un'altra cosa) |

`scripts/build_nc_reco.py` implementa tutto questo. Leggerlo prima di modificarlo: le regole per
famiglia sono funzioni separate e si estendono senza toccare il resto.

## Eseguire gli script

Entrambi leggono e scrivono in una cartella dati, `catalog/data` per default, sovrascrivibile
con la variabile `CLICHAIR_DATA`. I formati dei file di input sono in `references/dati.md`.

```bash
CLICHAIR_DATA=./dati python3 scripts/build_shade_related.py
CLICHAIR_DATA=./dati python3 scripts/build_nc_reco.py
```

Passando dei titoli come argomenti, `build_shade_related.py` stampa i correlati calcolati per
quelle shade: utile per controllare la regola tonale su un caso concreto prima di scrivere.

```bash
python3 scripts/build_shade_related.py "Grace Color 6.44" "Gems 22"
```

## Procedura operativa

L'ordine conta: il backup e' l'unica rete di sicurezza, perche' Shopify non tiene lo storico dei
metafield.

1. **Scaricare lo stato attuale** dei metafield dei prodotti interessati e salvarlo su file
   (`id<TAB>related<TAB>complementary`, ID numerici separati da virgola). Senza questo, un
   ripensamento costa una ricostruzione a mano.
2. **Generare il piano** con lo script pertinente.
3. **Validare offline** prima di scrivere: nessun riferimento a prodotti non attivi, nessun
   auto-riferimento, nessun marketing fra i consigli dei vendibili, copertura completa.
4. **Scrivere a batch** con `metafieldsSet`, massimo 25 metafield per chiamata. Per ridurre le
   chiamate si possono usare piu' alias nello stesso documento GraphQL
   (`a: metafieldsSet(...) b: metafieldsSet(...)`). Quando molti prodotti condividono lo stesso
   valore, passarlo come variabile GraphQL e ripetere solo `ownerId`: dimezza il payload.
5. **Verificare sul negozio** dopo la scrittura, richiedendo `references` con `status` per
   controllare che tutti i riferimenti siano ACTIVE. Non fidarsi dell'assenza di `userErrors`:
   Shopify accetta un riferimento a un prodotto archiviato senza protestare.

Esempio di scrittura:

```graphql
mutation Set($metafields: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $metafields) {
    userErrors { field message code }
  }
}
```

Esempio di verifica:

```graphql
query V {
  products(first: 5, query: "handle:xyz") {
    nodes {
      handle
      rel: metafield(namespace: "shopify--discovery--product_recommendation", key: "related_products") {
        references(first: 6) { nodes { ... on Product { title status } } }
      }
    }
  }
}
```

## Errori gia' trovati e corretti

Utile sapere com'era, per riconoscere il ritorno del problema:

- tutte le 112 shade Vibrant e Pure Pigment avevano gli stessi 4 "correlati": ciotola, pennello,
  mixer e un kit in DRAFT
- le 21 Gems condividevano le stesse 5 shade fisse come correlati
- le Grace avevano la cartella colore in prima posizione su ogni pagina
- l'igienizzante per le mani proponeva ciotole come alternative
- `defrizzit`, archiviato, era ancora raccomandato da `flexion-l-brush`
- gli shampoo INEJ proponevano balsami di un'altra sotto-linea INEJ

Quando si aggiunge una shade o un prodotto, rigenerare con lo script e riapplicare: le liste sono
bidirezionali di fatto (se A e' alternativa di B, il cliente si aspetta il contrario) e una
aggiunta a mano su un solo lato si nota.
