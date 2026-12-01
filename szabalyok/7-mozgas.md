> A brandbook 0.21 vázlat szövege (2026-12-01). Generált, kézzel ne szerkeszd.

# 7 Mozgás

A márka mozgása a logóanimációból indul: ami él, mozog; ami épített, áll.

## 7.1 Alapszabály

**Szabály:** Ami él, mozog (levél, gally); ami épített, áll (törzs, polc, a betűk helye). Egy görbe és három időtartam minden mozgásra; megnevezett kivétel a logóanimáció szele (7.2).

|  | Token | Érték | Mire |
|---|---|---|---|
| görbe | `--mozgas-gorbe` | `cubic-bezier(0.4,0,0.2,1)` | az aláírás-görbe: minden belépés és helyváltás ezzel |
| gyors | `--mozgas-gyors` | 200 ms | visszajelzés: rámutatás, kapcsoló |
| alap | `--mozgas-alap` | 500 ms | belépés: a név a logóanimációban |
| lassu | `--mozgas-lassu` | 1380 ms | nagy helyváltás: a jel csúszása a logóanimációban |

### Értékek

|  |  |
|---|---|
| Csökkentett mozgás | ha a látogató a rendszerében csökkentett mozgást kér, semmi nem mozog magától |
| Önmagától | ami magától mozog, egyszer fut le; végtelen ismétlés nincs |

### Miért

A márka feszültsége mozgásban: a hang (a kert) élő, a forma (a megszerkesztett munka) szilárd. A görbe lassan indul és lágyan érkezik; túllendülés és rugó nincs, mert az a „kedveskedő” felé húz.

## 7.2 Logóanimáció

**Szabály:** A jel középen áll, átfut rajta a szél, a helyére csúszik, és bejön a név; egyszer, kb. 3,7 másodperc alatt.

Kész videó: `alap/negyzet/`. A pontos paraméterek: `tokens-vazlat.json`, `mozgas.logoanimacio`.

### Értékek

|  |  |
|---|---|
| Menet | a jel középen indul, 1,4-szoros méretben → fúj a szél → a jel 1380 ms alatt a helyére csúszik és összehúzódik → a csúszás 45%-ánál bejön a név; összesen kb. 3,7 s |
| Ami áll | a törzs, az ágak a felső polcig, és mind az öt polc |
| Hol | a nyitóoldalon, látogatásonként egyszer; a fejlécben a logó áll |
| Hely | a jel 1,4-szeres kezdő méretének helyét előre le kell foglalni |
| Kicsi jel | nem mozog (egy alakzat) |

### Miért

A csúcspont a szél: a polcos fa egyszerre élő fa és épített polc. A név csak utána jön, hogy ne versenyezzen vele; a csúszás átfedi a lengés végét, így a mozgás egy ív marad, nem két jelenet.
