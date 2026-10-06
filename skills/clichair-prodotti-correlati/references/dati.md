# Dati di lavoro

Gli script si aspettano due file di input, generati da una lettura del catalogo.

## `shades-active.tsv`

Una riga per shade attiva: `id<TAB>titolo`. Il titolo serve: contiene il codice shade da cui si
leggono livello e riflesso, e il prefisso di linea (Gems, Grace, Vibrant, Pure Pigment,
Liquid Pigment).

```
15014756876669	Grace Color 5.0 Light Natural Brown
14963663700349	Vibrant Color 7.0 Blond
```

Si genera cosi':

```graphql
query C($after: String) {
  products(first: 50, after: $after, sortKey: TITLE, query: "product_type:Colors AND status:active") {
    pageInfo { hasNextPage endCursor }
    nodes { id title }
  }
}
```

## `nc-products.tsv`

Una riga per prodotto attivo non colore: `id<TAB>handle<TAB>productType<TAB>tag separati da virgola`.

```
15876383474045	curly-up-shampoo-300	Wash	Curly,Edelstein,Shampoo,Trending
8164166172894	xflex-spider-hair-wax	Styling	Edelstein,Outlet,Shape,Styling,Trending,Wax,Xflex
```

Si genera cosi' (escludendo il tag `Hair`, che e' su quasi tutto e non discrimina):

```graphql
query NC($after: String) {
  products(first: 50, after: $after, sortKey: TITLE, query: "status:active AND -product_type:Colors") {
    pageInfo { hasNextPage endCursor }
    nodes { id handle productType tags }
  }
}
```

## Backup

Prima di qualsiasi scrittura, salvare lo stato precedente nello stesso formato compatto:
`id<TAB>related<TAB>complementary`, con ID numerici separati da virgola e `-` per i campi assenti.
Shopify non tiene lo storico dei metafield: questo file e' l'unico rollback possibile.
