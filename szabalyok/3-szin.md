> A brandbook 0.21 vázlat szövege (2026-12-01). Generált, kézzel ne szerkeszd.
> **Függőben:** az „asztalos” szó és a „Kertész és asztalos” mondat itt áll, de új anyagba nem írható.

# 3 Szín

Egy közös, meleg paletta, egy skálából. A Kertet a zöld, a Műhelyt a barna vezeti. Két mód van, azonos szerepnevekkel: világos (Kert és Műhely) és sötét (Műhely).

## 3.1 Skála

**Szabály:** Minden szín egy skálából jön: zöld, barna, semleges és hiba; a nevesített színek (Zöld, Barna, Papír, Föld…) a skála egy-egy lépései.

semleges

- 0 `#F7F3EA` · L 0,965 · **Papír**
- 50 `#EFE8DA` · L 0,933 · **Papír-2**
- 100 `#DDD4C3` · L 0,873 · **Kavics**
- 200 `#C5B8A7` · L 0,789
- 300 `#AD9B89` · L 0,700
- 400 `#937F6D` · L 0,610
- 500 `#786452` · L 0,518 · **Kéreg-világos**
- 600 `#594433` · L 0,404 · **Kéreg**
- 900 `#231912` · L 0,224 · **Föld**

zold

- 50 `#EDF6EE` · L 0,964
- 100 `#CEE5D2` · L 0,900
- 200 `#A4CDAB` · L 0,809
- 300 `#78B685` · L 0,721 · **Zöld-világos**
- 400 `#5A9A68` · L 0,629
- 500 `#3F7F4F` · L 0,541
- 600 `#236436` · L 0,449 · **Zöld**
- 700 `#134924` · L 0,360 · **Zöld-sötét**
- 800 `#0C2E16` · L 0,269
- 900 `#041608` · L 0,179

barna

- 50 `#FAF1EC` · L 0,964
- 100 `#EFD9CC` · L 0,900
- 200 `#DFB8A1` · L 0,811
- 300 `#CB9879` · L 0,721 · **Barna-világos**
- 400 `#B57955` · L 0,630
- 500 `#9C5C33` · L 0,539
- 600 `#804318` · L 0,451 · **Barna**
- 700 `#5F2E09` · L 0,361 · **Barna-sötét**
- 800 `#3D1D06` · L 0,271
- 850 `#281104` · L 0,209 · **Gesztenye**
- 900 `#1E0D04` · L 0,182

hiba

- 300 `#DF7E82` · L 0,700 · **Hiba-világos**
- 500 `#A51C34` · L 0,471 · **Hiba**

kek

- 300 `#5B92BF` · L 0,640 · **Link-világos**
- 500 `#2E6C9D` · L 0,514 · **Link**

A félkövér név a nevesített szín, amelyre a szerepek mutatnak. Az L az OKLCH-világosság.

### Értékek

|  |  |
|---|---|
| Zöld, barna | 10 lépés egyenletes világossággal; a 600 a vezető szín, a 300 a világos párja |
| Semleges | a felület és a szöveg színei; a 200–400 a sötét mód szövegéhez és mezőkeretéhez |
| Gesztenye | barna 850: a sötét Műhely háttere, a Földnél sötétebb, de barna |
| Hiba, kék | 500 világos felületen, 300 sötéten; a kék a linké (3.6) |

### Miért

A lépések OKLCH-ban, egyenletes világosságon állnak, így a világos és a sötét mód ugyanabból a sorból vesz. A sötét háttér a barna családból jön, nem a semlegesből: így barnának olvas, nem szürkének.

## 3.2 Szerepek két módban

**Szabály:** Színt szerep szerint használunk; a szerepnevek a két módban azonosak, a váltás csak értékcsere.

| Szerep | Változó | Kert · világos | Műhely · világos | Műhely · sötét | Megjegyzés |
|---|---|---|---|---|---|
| Felület | `--felulet` | Papír `#F7F3EA` | Papír `#F7F3EA` | Barna 850 `#281104` |  |
| Felület, csendes | `--felulet-2` | Papír-2 `#EFE8DA` | Papír-2 `#EFE8DA` | Barna 800 `#3D1D06` |  |
| Szöveg, elsődleges | `--szoveg-1` | Föld `#231912` | Föld `#231912` | Papír `#F7F3EA` |  |
| Szöveg, másodlagos | `--szoveg-2` | Kéreg `#594433` | Kéreg `#594433` | Semleges 200 `#C5B8A7` |  |
| Szöveg, harmadlagos | `--szoveg-3` | Kéreg-világos `#786452` | Kéreg-világos `#786452` | Semleges 300 `#AD9B89` |  |
| Vonal, dísz | `--vonal` | Kavics `#DDD4C3` | Kavics `#DDD4C3` | Kéreg `#594433` | nem hordoz jelentést |
| Vonal, mezőkeret | `--vonal-mezo` | Kéreg-világos `#786452` | Kéreg-világos `#786452` | Semleges 400 `#937F6D` | űrlapmező, kapcsoló – 3 : 1 kell |
| Fókuszgyűrű | `--fokusz` | Föld `#231912` | Föld `#231912` | Papír `#F7F3EA` | 2 px, 2 px távolsággal |
| Hiba | `--hiba` | Hiba 500 `#A51C34` | Hiba 500 `#A51C34` | Hiba 300 `#DF7E82` |  |
| Sötét sáv | `--felulet-sotet` | Föld `#231912` | Föld `#231912` | Barna 900 `#1E0D04` | lábléc |
| Szöveg a sötét sávon | `--szoveg-sotet` | Papír `#F7F3EA` | Papír `#F7F3EA` | Papír `#F7F3EA` |  |
| Vezető szín | `--vezeto` | Zöld 600 `#236436` | Barna 600 `#804318` | Barna 300 `#CB9879` | jel, leíró, kapcsoló |
| Vezető, lenyomva | `--vezeto-sotet` | Zöld 700 `#134924` | Barna 700 `#5F2E09` | Zöld 200 `#A4CDAB` |  |
| Vezető a sötét sávon | `--vezeto-vilagos` | Zöld 300 `#78B685` | Barna 300 `#CB9879` | Barna 300 `#CB9879` |  |
| Gomb | `--gomb` | Zöld 600 `#236436` | Barna 600 `#804318` | Zöld 300 `#78B685` |  |
| Felirat a gombon | `--gomb-szoveg` | Papír `#F7F3EA` | Papír `#F7F3EA` | Föld `#231912` |  |
| Link | `--link` | Kek 500 `#2E6C9D` | Kek 500 `#2E6C9D` | Kek 300 `#5B92BF` | kék, aláhúzás nélkül; rámutatáskor aláhúzva |

### Értékek

|  |  |
|---|---|
| Váltás | a felület gyökerén: `data-marka="muhely"`, a honlapon és a poszton mindig mellé `data-mod="sotet"` (nélküle a világos, nyomtatványos értékek állnak); a `tokens.css` ezekre cseréli a szerepeket |
| Link | kék, mindkét márkán ugyanaz (3.6) |
| Kert sötéten | nincs: a Kert csak világos módban áll |

### Miért

A honlap egy oldal két állapottal: a szerkezet közös, csak a szín és a név vált. Ha a szerepnév mindkét módban ugyanaz, a sötét Műhely egy attribútummal kapcsolható be vagy ki.

## 3.3 A két márka színhasználata

**Szabály:** Egy felületen egy márka színe áll: a vezető szín a jelen, a leírón, a gombon és a kapcsolón; a szöveg és a felület semleges.

Kert · világos

kertépítés · kertgondozás

A kert is az otthonod. Megépítjük, és utána is rendben tartjuk.

Előbb körbejárjuk a kertet, és megnézzük, mit kér. Nézd meg a munkáinkat.

Telefonszámod

+36 20

E-mail címed

pelda@

Hiányzik a cím vége.

Kertész és asztalos · Debrecen és környéke

+36 20 446 5640

Műhely · világos (nem honlap, nem poszt)

kerti famunka · bútor-összeszerelés

Fából, a te kertedre méretezve.

Kedden méretre vágtuk a deszkát, ma összeállt a magaságyás kerete. Nézd meg a munkáinkat.

Telefonszámod

+36 20

E-mail címed

pelda@

Hiányzik a cím vége.

Kertész és asztalos · Debrecen és környéke

+36 20 446 5640

Műhely · sötét (képernyőn ez az alap)

kerti famunka · bútor-összeszerelés

Fából, a te kertedre méretezve.

Kedden méretre vágtuk a deszkát, ma összeállt a magaságyás kerete. Nézd meg a munkáinkat.

Telefonszámod

+36 20

E-mail címed

pelda@

Hiányzik a cím vége.

Kertész és asztalos · Debrecen és környéke

+36 20 446 5640

A Műhely képernyőn sötét: a honlapon és a posztokon. Nyomtatvány, dokumentum és e-mail mindkét márkán világos.

### Értékek

|  |  |
|---|---|
| A Műhely módja | honlap és poszt: sötét; nyomtatvány, dokumentum, e-mail: világos. A Kert mindenhol világos |
| Vezető szín helye | jel, leíró, gomb, kapcsoló, vékony sáv |
| Nem | törzsszöveg, cím, nagy háttérfelület; megnevezett kivétel a színmező (8.1), a profilkép korongja (8.7) és a munkaruha (8.2) |
| Sötét Műhely | háttér Gesztenye (barna 850), emelt felület barna 800, sáv barna 900; a vezető szín a barna 300 |
| Kivétel | a sötét Műhely CTA-ja (gomb) világos zöld (zöld 300), Föld felirattal; lenyomva zöld 200; ez az egyetlen hely, ahol a Műhely felületén zöld áll |
| Közös | a szerkezet, a betű, a hibaszín szerepe; a fókuszgyűrű világosban Föld, sötétben Papír |

### Így igen

- Kérj ajánlatot ✓ sötét Műhelyen a CTA világos zöld, sötét felirattal (kivétel)

### Így nem

- Kérj ajánlatot ✕ a barna 600 gomb a sötét felületen (2,33 : 1)
- Kérj ajánlatot ✕ zöld gomb a világos Műhely felületén

### Miért

Ha csak a szín vált, a két állapot egy oldalnak látszik, és a kapcsoló egyértelmű. Sötéten a vezető barna elvész, ezért ott a világos párja vezet. A zöld CTA a sötét barnán a legerősebb pont a felületen.

## 3.4 Kontraszt

**Szabály:** Minden használt szerep-pár mindkét módban eléri a WCAG 2.2 AA küszöbét; ami nem, az abban a szerepben nem használható.

### Nem használt párok

|  |  |  |  |  |
|---|---|---|---|---|
| Zöld a Földön | Zöld `#236436` / Föld `#231912` | **2,42 : 1** | ≥ 3,0 | a sötét sávon a világos pár áll |
| Barna a Földön | Barna `#804318` / Föld `#231912` | **2,24 : 1** | ≥ 3,0 | a sötét sávon a világos pár áll |
| Barna 600 a sötét Műhely felületén | Barna 600 `#804318` / Gesztenye `#281104` | **2,33 : 1** | ≥ 3,0 | sötét módban a vezető szín a barna 300 |

Minden használt pár, mérve (19 szerep-pár × 3 környezet)

| Szerep-pár | Küszöb | Kert · világos | Műhely · világos | Műhely · sötét | Hol |
|---|---|---|---|---|---|
| Elsődleges szöveg · `--szoveg-1` / `--felulet` | ≥ 4,5 | Aa **15,55** ✔ | Aa **15,55** ✔ | Aa **16,18** ✔ | törzsszöveg, címek |
| Másodlagos szöveg · `--szoveg-2` / `--felulet` | ≥ 4,5 | Aa **8,25** ✔ | Aa **8,25** ✔ | Aa **9,20** ✔ | leíró, alcím |
| Harmadlagos szöveg · `--szoveg-3` / `--felulet` | ≥ 4,5 | Aa **5,07** ✔ | Aa **5,07** ✔ | Aa **6,68** ✔ | képaláírás, címke |
| Elsődleges szöveg, csendes · `--szoveg-1` / `--felulet-2` | ≥ 4,5 | Aa **14,13** ✔ | Aa **14,13** ✔ | Aa **13,77** ✔ | csendes, emelt szakasz |
| Másodlagos szöveg, csendes · `--szoveg-2` / `--felulet-2` | ≥ 4,5 | Aa **7,49** ✔ | Aa **7,49** ✔ | Aa **7,84** ✔ | csendes, emelt szakasz |
| Harmadlagos szöveg, csendes · `--szoveg-3` / `--felulet-2` | ≥ 4,5 | Aa **4,60** ✔ | Aa **4,60** ✔ | Aa **5,68** ✔ | képaláírás csendes szakaszban |
| Vezető szín mint szöveg · `--vezeto` / `--felulet` | ≥ 4,5 | Aa **6,43** ✔ | Aa **6,94** ✔ | Aa **7,09** ✔ | leíró, kapcsoló |
| Link · `--link` / `--felulet` | ≥ 4,5 | Aa **5,06** ✔ | Aa **5,06** ✔ | Aa **5,38** ✔ | link a szövegben |
| Link a szöveg mellett · `--link` / `--szoveg-1` | ≥ 3,0 | Aa **3,07** ✔ | Aa **3,07** ✔ | Aa **3,01** ✔ | aláhúzás nélkül a szövegtől 3 : 1 kell (WCAG 1.4.1) |
| Link csendes szakaszban · `--link` / `--felulet-2` | ≥ 4,5 | Aa **4,60** ✔ | Aa **4,60** ✔ | Aa **4,58** ✔ | link az idézetben |
| A jel · `--vezeto` / `--felulet` | ≥ 3,0 | Aa **6,43** ✔ | Aa **6,94** ✔ | Aa **7,09** ✔ | a jel a felületen |
| Felirat a gombon · `--gomb-szoveg` / `--gomb` | ≥ 4,5 | Aa **6,43** ✔ | Aa **6,94** ✔ | Aa **7,24** ✔ | gomb, a kapcsoló aktív állása |
| Felirat a lenyomott gombon · `--gomb-szoveg` / `--vezeto-sotet` | ≥ 4,5 | Aa **9,45** ✔ | Aa **10,08** ✔ | Aa **9,76** ✔ | gomb, lenyomva |
| Mezőkeret · `--vonal-mezo` / `--felulet` | ≥ 3,0 | Aa **5,07** ✔ | Aa **5,07** ✔ | Aa **4,69** ✔ | űrlapmező, kapcsoló |
| Fókuszgyűrű · `--fokusz` / `--felulet` | ≥ 3,0 | Aa **15,55** ✔ | Aa **15,55** ✔ | Aa **16,18** ✔ | billentyűs fókusz |
| Hibaüzenet · `--hiba` / `--felulet` | ≥ 4,5 | Aa **6,74** ✔ | Aa **6,74** ✔ | Aa **6,35** ✔ | hibás mező, üzenet |
| Szöveg a sötét sávon · `--szoveg-sotet` / `--felulet-sotet` | ≥ 4,5 | Aa **15,55** ✔ | Aa **15,55** ✔ | Aa **17,01** ✔ | lábléc |
| Jel, link a sötét sávon · `--vezeto-vilagos` / `--felulet-sotet` | ≥ 4,5 | Aa **7,24** ✔ | Aa **6,81** ✔ | Aa **7,45** ✔ | lábléc, avatar |
| Hajszálvonal · `--vonal` / `--felulet` | dísz | Aa **1,33** – | Aa **1,33** – | Aa **1,96** – | dísz, elválasztó |

### Értékek

|  |  |
|---|---|
| Küszöb | szöveg 4,5 : 1; jel, gomb széle, mezőkeret 3 : 1 |
| Küszöb alatt | nincs |

### Miért

A cél a WCAG 2.2 AA, mindhárom környezetben: Kert, Műhely világosan, Műhely sötéten.

## 3.5 Hibaszín

**Szabály:** A hibát egy márkasemleges vörös jelzi, mindig szöveggel együtt; a vezető szín soha nem jelez hibát.

E-mail címedpelda@Hiányzik a cím vége.

Mikorra kellene?tegnapEz a nap már elmúlt. Válassz egy későbbit.

### Értékek

|  |  |
|---|---|
| Világos mód | #A51C34 (hiba 500) · papíron 6,74 : 1 |
| Sötét mód | #DF7E82 (hiba 300) · a sötét felületen 6,35 : 1 |
| Távolság a barnától | színezet 34°, telítettség 0,07 |
| Siker, figyelmeztetés | nincs külön szín: szöveggel jelezzük |

### Miért

A Műhely barnája vöröses; ha a hiba is barnás lenne, a látogató nem tudná, mi a márka és mi a hiba. Ezért a hiba hidegebb, telítettebb vörös, és mindig szöveg kíséri.

## 3.6 Link

**Szabály:** A link kék, aláhúzás nélkül, mindkét márkán ugyanaz; rámutatáskor és fókuszban aláhúzott.

Kéthetente jövünk, füvet nyírunk. Nézd meg a munkáinkat, vagy hívj minket.

Kéthetente jövünk, füvet nyírunk. Nézd meg a munkáinkat, vagy hívj minket.

### Értékek

|  |  |
|---|---|
| Világos mód | #2E6C9D (kék 500) · Papíron 5,06, Papír-2-n 4,60, a szövegtől 3,07 |
| Sötét mód | #5B92BF (kék 300) · a Gesztenyén 5,38, a Papír szövegtől 3,01 |
| Állapotok | rámutatás és billentyűs fókusz: aláhúzás; a látogatott link színe nem változik |

### Miért

A link funkció, nem márka: ha a vezető szín lenne, a Műhely barna linkje és a Kert zöld leírója ugyanazt jelentené. A kék mindkét márka mellett harmadik, semleges színként áll. Aláhúzás nélkül a színnek kell elválasztania a szövegtől: 3 : 1 a szöveghez és 4,5 : 1 a felülethez, ezért a kék világossága szűk sávban mozoghat.

## 3.7 Nyomtatás

**Szabály:** Nyomtatásban a színek a papírhoz illő profil CMYK-értékével állnak: fényes papíron Coated FOGRA39, mattan Uncoated FOGRA29 szerint; a végső színt a nyomda proofja dönti el.

| Szín | Képernyő | CMYK, fényes papír | CMYK, matt papír | Lab (D50) |
|---|---|---|---|---|
| Zöld | `#236436` | `90 35 100 30` | `100 41 96 36` | 37,4 / -30,0 / 19,7 |
| Barna | `#804318` | `32 74 100 42` | `45 82 93 47` | 35,8 / 24,5 / 36,7 |
| Föld | `#231912` | `83 77 63 96` | `98 70 44 88` | 9,9 / 4,2 / 6,6 |
| Kéreg | `#594433` | `46 59 73 61` | `80 79 62 73` | 30,8 / 7,4 / 14,0 |
| Kéreg-világos | `#786452` | `42 48 59 40` | `46 63 85 35` | 44,0 / 6,1 / 13,4 |
| Papír | `#F7F3EA` | `4 4 10 0` | `4 4 8 0` | 96,0 / 0,2 / 4,9 |

C M Y K százalékban. Fényes: Coated FOGRA39; matt: Uncoated FOGRA29; relatív kolorimetrikus szándék.

### Értékek

|  |  |
|---|---|
| Apró szöveg | 12 pt alatt a Föld helyett 100% K |
| A Papír | krém színű papír, vagy 4/4/10/0 tónus fehér papíron: [TBD] (nyitott) |
| Pantone | [TBD]: a Lab-érték alapján, nyomtatott Pantone-skálán, a nyomdával (nyitott) |
| Hímzőcérna | [TBD]: a hímző cérnaskáláján, a hímzett mintán (nyitott) |

### Miért

A képernyő hexje a nyomdának nem érték: ugyanahhoz a színhez fényes és matt papíron más festékarány kell. A négyszínes sötét szöveg apró méreten elcsúszik, ezért ott tiszta fekete áll.
