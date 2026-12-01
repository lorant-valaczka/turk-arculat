> A brandbook 0.21 vázlat szövege (2026-12-01). Generált, kézzel ne szerkeszd.

# 1 Jel

Egy jel a két márkára: a polcos fa. A Kertnél zöld, a Műhelynél barna; a rajz ugyanaz.

## 1.1 A jel: nagy és kicsi

**Szabály:** Egy jel, két rajz: 48 px és 20 mm fölött a nagy jel áll, alatta és hímzésen a kicsi. Mindkettő a Kertnél zöld, a Műhelynél barna.

- **Nagy jel** · 48 px és 20 mm fölött
- **Kicsi jel** · alatta, és hímzésen

|  | Nagy jel | Kicsi jel |
|---|---|---|
| Képernyő | 48 px széltől | 48 px alatt: favicon, avatar, menüsor |
| Nyomtatás | 20 mm széltől | 20 mm alatt |
| Hímzés | – | mindig; legalább 30 mm |
| Avatar | – | a márka színű korong (Kert zöld, Műhely barna), Papír színű jel; a Műhelynél sötét módban is barna (8.7) |

### Valódi méretben – mindig a helyes jel

- 16 px · kicsi
- 24 px · kicsi
- 32 px · kicsi
- 48 px · nagy
- 64 px · nagy
- 96 px · nagy

### Értékek

|  |  |
|---|---|
| Méret | a jel mérete a rajz szélessége, a védőtér és a forrásfájl üres széle nélkül |
| Szín, védőtér | mindkettőnél ugyanaz: a Kertnél zöld, a Műhelynél barna (1.3); a védőtér a jelmagasság 25%-a (1.2) |

### Így igen

- ✓ kicsiben a kicsi jel

### Így nem

- ✕ a nagy jel 32 px-en: a levelek tömbbé állnak
- ✕ a kicsi jel nagyban

### Miért

A polcos fa a két márka hídját rajzolja le: a fa (Kert) polcokat tart (Műhely). A finom rajz kicsiben összefolyik, ezért van egy kicsi változata: ugyanaz a fa 21 levéllel (a nagyban 29) és 1,9-szer vastagabb polcokkal; az irány, a súlypont és a forma ugyanaz.

## 1.2 Védőtér

**Szabály:** A jel körül minden oldalon **X** szabad tér marad; X a jel magasságának 25%-a.

X

### Értékek

|  |  |
|---|---|
| X | a jel magasságának 25%-a, minden oldalon; a nagy és a kicsi jelnél, és a jel a névvel együtt is |
| Példa | a 48 px széles jel 40 px magas → X = 10 px; a 20 mm széles jel 16,7 mm magas → X = 4,2 mm |

### Így igen

- ✓ a szöveg és a kép a védőtéren kívül áll

### Így nem

- Kérj bejárást! ✕ a felirat a jelbe lóg

### Miért

A lomb szabálytalan szélű: ha más elem a közelébe kerül, a levelek összeolvadnak vele.

## 1.3 Színváltozatok

**Szabály:** A jel mindig egy színű: a márka színe papíron, a világos párja sötét felületen, egy színben Föld, negatívban Papír.

- Kert, papíron · Zöld a Papír alapon · 6,43 : 1
- Műhely, papíron · Barna a Papír alapon · 6,94 : 1
- Egy szín: Föld · Föld a Papír alapon · 15,55 : 1
- Negatív: Papír a Földön · Papír a Föld alapon · 15,55 : 1
- Kert, sötét felületen · Zöld-világos a Föld alapon · 7,24 : 1
- Műhely, sötét felületen · Barna-világos a Föld alapon · 6,81 : 1
- Negatív: Papír a zöldön · Papír a Zöld alapon · 6,43 : 1
- Negatív: Papír a barnán · Papír a Barna alapon · 6,94 : 1

### Értékek

|  |  |
|---|---|
| Papíron | a márka színe: Kert #236436, Műhely #804318 |
| Sötéten | a világos pár: Kert #78B685, Műhely #CB9879 |
| Egy szín, negatív | Föld #231912, illetve Papír #F7F3EA; a mért kontraszt a kártyákon |

### Így igen

- ✓ sötét felületen a világos pár

### Így nem

- ✕ a vezető zöld a Földön (2,42 : 1)
- ✕ átmenet, több szín, színes levelek

### Miért

Egy szín minden technikán működik (nyomda, hímzés, matrica, gravír). A sötét felületen a vezető szín 2,3 : 1 körül marad, ezért ott a világos pár áll.

## 1.4 A jel és a név

**Szabály:** Mindig a mesterfájl áll, újraszedés nélkül: vízszintesen a név nagybetűje 28 px-től a nagy, alatta a kicsi mester; állóan a név a jel alatt. A név színe nem változik, a jel színe mondja a márkát.

- Kert · vízszintes, nagy mester
- Műhely · vízszintes, nagy mester
- Kert · vízszintes, kicsi mester (a név nagybetűje 28 px alatt)
- Műhely · vízszintes, kicsi mester
- Kert · álló
- Műhely · álló
- Kert · sötét felületen
- Műhely · sötét felületen

### Értékek

|  |  |
|---|---|
| Nagy mester | a nagy jellel; ha a név nagybetűje legalább 28 px magas |
| Kicsi mester | a kicsi jellel; ha a név nagybetűje 28 px-nél kisebb |
| Nyomtatásban | ha a név nagybetűje 11,6 mm-nél kisebb, a kicsi mester: így a nagy jel nem kerül 20 mm alá (1.1). A nyomatpróba módosíthatja |
| Álló | a jel fölül, a név alatta, középre zárva; három mester: nagy, kicsi (a jel 48 px-nél keskenyebb) és hímzés (8.2) |
| A név színe | Föld; sötéten és a színmezőn (8.1) Papír |

### Így igen

- ✓ a Műhely neve a barna jellel

### Így nem

- ✕ zöld jel a Műhely nevével
- ✕ a név is márkaszínű

### Miért

A jel finom, sűrű rajz; a név nyugodt, egy színű szedése tartja egyensúlyban. A mesterfájlban a név optikailag beállítva és görbésítve áll, ezért nem szedjük újra.

## 1.5 Mit nem szabad

**Szabály:** A jel rajzát, arányát, irányát és színét nem változtatjuk; csak egészben, a megadott színváltozatokban áll.

- ✕ nyújtva, torzítva
- ✕ elforgatva
- ✕ tükrözve: a jel jobbra és felfelé tart
- ✕ árnyékkal, effekttel
- ✕ körvonalazva
- ✕ a törzs és a polcok nélkül, részekre bontva
- ✕ idegen színben
- ✕ fotón, kontraszt nélkül

### Értékek

|  |  |
|---|---|
| Tiltott | nyújtás, forgatás, tükrözés, effekt, körvonal, részekre bontás, idegen szín, kontraszt nélküli fotó, a legkisebb méret alá kicsinyítés |
| Fotón | csak nyugodt, egyszínű részen, vagy Papír, Föld, illetve márkaszínű mezőben (8.1) |

### Miért

A jel a mozgását (jobbra, felfelé) és a súlypontját (szándékosan a közép fölött) a rajzból kapja. Bármilyen torzítás ezt viszi el.
