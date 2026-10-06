# Prodotti di servizio: ID di riferimento

Verificati sul negozio il 2 settembre 2026. **Ricontrollarli prima di usarli**: i prodotti
vengono archiviati, duplicati e sostituiti, e un ID stantio significa raccomandare merce
non acquistabile.

Query di verifica:

```graphql
query A {
  products(first: 25, query: "handle:oxidizer OR handle:nika-activator OR handle:bowl-color-code-zero OR handle:brush-color OR handle:nika-bowl-black OR handle:nk-application-brush OR handle:nika-color-mixer OR handle:colorfixx-1000 OR handle:balancer-1000 OR handle:stabilizer") {
    nodes { id handle title vendor status }
  }
}
```

## Sviluppatori e attivatori

| Handle | Titolo | Vendor | ID |
|---|---|---|---|
| `oxidizer` | Oxidizer | CODE ZERO | 4740189978762 |
| `nika-activator` | Activators | NIKA | 4530961809546 |

## Strumenti colore

Il **mixer esiste solo in versione NIKA**. Code Zero non ne ha: non sostituirlo con quello NIKA
sulle tinte Code Zero.

| Handle | Titolo | Vendor | ID |
|---|---|---|---|
| `bowl-color-code-zero` | Bowl Black | CODE ZERO | 4716677398666 |
| `brush-color` | Application Brush | CODE ZERO | 4859764048010 |
| `small-brush-color` | Small Brush | CODE ZERO | 4778845208714 |
| `tech-brush-color` | Tech Brush | CODE ZERO | 4778555932810 |
| `nika-bowl-black` | Nika Bowl Black | NIKA | 4778252664970 |
| `nika-bowl` | Nika Bowl | NIKA | 16009492332925 |
| `nk-application-brush` | Nika Application Brush | NIKA | 4778175692938 |
| `nika-color-mixer` | Nika Mixer | NIKA | 4782908407946 |

## Cura post-colore e correzione

| Handle | Titolo | Vendor | ID | Uso |
|---|---|---|---|---|
| `colorfixx-1000` | Color Fixx pH 5.5 | CODE ZERO | 6626588262550 | shampoo post-colore |
| `balancer-1000` | Balancer pH 2.5 | CODE ZERO | 6626600059030 | balsamo post-colore |
| `stabilizer` | Stabilizer pH 3.5 | CODE ZERO | 4787039174794 | stabilizzatore, protocollo Gems |
| `gems-clears` | Gems C Clear | CODE ZERO | 8318625874142 | diluente Gems |
| `remov-up` | Remov Up | EDELSTEIN | 7965850927326 | smacchiatore pelle |
| `remover` | Stain Remover | EDELSTEIN | 4860515123338 | smacchiatore pelle |
| `pure-verve-molecular-kit` | Pure Verve Molecular Kit | CODE ZERO | 15827419234685 | bond protector |
| `no-glow-yellow-shampoo-300` | No Glow Yellow Shampoo 300 | CODE ZERO | 15875402465661 | anti-giallo |
| `diamonds` | Diamonds Blonde | NIKA | 7696894492894 | anti-giallo spray |

## Finish e protezione termica

Usati come complementari dei prodotti styling, scelti per brand.

| Handle | Titolo | Brand | ID |
|---|---|---|---|
| `all-brushing-fast` | All Brushing Fast | Edelstein | 15292143501693 |
| `xflex-power-spray` | Xflex Power Spray | Xflex | 8164178198750 |
| `nika-hair-spray` | Nika Hair Spray | Nika | 8339286589662 |
| `finish-up` | Finish UP | Code Zero | 8340562575582 |
| `beat-up-hold` | Beat Up Hold Hairspray | Edelstein | 8475364720862 |

## Rasatura e dopobarba

| Handle | Titolo | ID |
|---|---|---|
| `xflex-shave-cream` | Xflex Shave Cream | 8164795875550 |
| `xflex-shave-gel` | Xflex Shave Gel | 8164783325406 |
| `xflex-atomizer` | Xflex Atomizer | 8165164024030 |
| `xflex-beard-oil` | Xflex Beard Oil | 8164805705950 |
