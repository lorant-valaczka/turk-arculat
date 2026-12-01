> A brandbook 0.21 vázlat szövege (2026-12-01). Generált, kézzel ne szerkeszd.

# 6 Minták

Egy minta a két márkára: léc-rács, a közeiben kert- és famunka-elemek. A Kertnél zöld, a Műhelynél barna.

## 6.1 A minta

**Szabály:** A minta keretezi a tartalmat, nem versenyez vele: szöveg alatt csak a finom változat áll, a tinta szöveg nélkül.

- Kert · finom
- Műhely · finom
- Műhely sötéten · finom
- Kert · tinta
- Műhely · tinta
- Műhely sötéten · tinta

### A finom változat szöveg alatt

kertépítés · kertgondozás

A kert is az otthonod. Megépítjük, és utána is rendben tartjuk.

Előbb körbejárjuk a kertet, és megnézzük, mit kér.

kerti famunka · bútor-összeszerelés

Fából, a te kertedre méretezve.

Kedden méretre vágtuk a deszkát, ma összeállt a magaságyás kerete.

### Értékek

|  |  |
|---|---|
| Finom | háttér szöveg alatt: borító, nyitóképernyő, díszített szekció |
| Tinta | szöveg nélkül: tárgy, csomagolás, keskeny sáv, fotó kerete |
| A jel mellett | a minta és a jel ugyanazon a felületen nem áll egyforma súllyal |
| Szín | egy felületen egy szín, a 6.3 párjaiból |
| Hímzés | nem javasolt, nincs kipróbálva |

### Így igen

- Rendszeres kertgondozás ✓ tinta keskeny sávban, a szöveg mellette
- Megépítjük a kerted. ✓ finom szöveg alatt

### Így nem

- Előbb körbejárjuk a kertet, és megnézzük, mit kér. ✕ tinta szöveg alatt
- ✕ elforgatva
- ✕ nyújtva
- ✕ két szín egy felületen
- ✕ a legkisebb méret alatt
- ✕ egy elem a logó mellett

### Miért

A lécek a jel polcait idézik, az elemek a kertből és a műhelyből jönnek: ugyanaz a híd, mint a jelben. Az egyenletes rács és az egyetlen szín tartja nyugodtan.

## 6.2 Elemkészlet

**Szabály:** A minta 16 elemből áll; az elemek csak a mintában állnak, önállóan, jelként vagy a logó mellett nem.

növény

- levél
- levél érrel
- levélpár
- hármas levél
- bimbó nyéllel
- virág
- makk
- fűszál
- ágacska

fa és rögzítés

- rönkszelet
- csavarfej (PZ)
- colostoktag
- mérőszalag

szerszám

- locsolókanna
- metszőolló
- kis ásó

### Értékek

|  |  |
|---|---|
| Állás | a növények dőlnek, a geometrikus elemek és a szerszámok egyenesen állnak |
| Egy csempén | 32 elem |

### Miért

Az elemek a jel nyelvén rajzoltak: tömör foltok, a belső részletük negatívból van.

## 6.3 Méret és szín

**Szabály:** Képernyőn a csempe 374 px, legkisebb 291 px; a finom minta fölött csak elsődleges és másodlagos szöveg áll, harmadlagos és link nem.

| Képernyő | Csempe | Levél | Rés |  |
|---|---|---|---|---|
| ajánlott | 374 px | 18,5 px | 1,6 px | `--minta-csempe` |
| legkisebb | 291 px | 14,4 px | 1,3 px | `--minta-csempe-min` |

### Színpárok

| Márka | Változat | Alap | Minta |
|---|---|---|---|
| Kert | finom | Papír `#F7F3EA` | Zöld 100 `#CEE5D2` |
| Kert | tinta | Papír `#F7F3EA` | Zöld `#236436` |
| Műhely | finom | Papír `#F7F3EA` | Barna 100 `#EFD9CC` |
| Műhely | tinta | Papír `#F7F3EA` | Barna `#804318` |
| Műhely sötéten | finom | Gesztenye `#281104` | Barna 800 `#3D1D06` |
| Műhely sötéten | tinta | Gesztenye `#281104` | Barna-világos `#CB9879` |

### Értékek

|  |  |
|---|---|
| A minta fölött | 4,5 : 1 alatt: harmadlagos (Kert) 4,21; link (Kert) 4,21; harmadlagos (Műhely) 4,13; link (Műhely) 4,13. Ami ilyen, az minta nélküli, sima mezőben áll |
| Nyomtatás | csempe 52 mm, legkisebb 35 mm; nyomatpróba dönti el (nyitott) |
| Nyomtatva | a tinta változat a 3.7 értékeivel; a finom változat CMYK-értéke [TBD] (nyitott) |
| Kert sötéten | nincs: a Kert csak világos módban áll (3.2) |
| Fájlok | minta/: színes csempék SVG-ben, hézag nélkül ismétlődnek |

### Miért

Kicsiben a rések eltömődnek, és a minta zajnak látszik. A finom minta festékén a halvány szöveg és a link a küszöb alá esik.
