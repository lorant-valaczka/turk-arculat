# Árajánlat kitöltése

1. Másold a `tartalom/minta-muhely.json`-t (famunka) vagy a `tartalom/minta-kert.json`-t (kerti munka) új, kis betűs, ékezet nélküli néven, és töltsd ki. A `"minta": true` sort éles ajánlatból vedd ki.
2. Az ajánlatadó adatai a `kiallito.json`-ban állnak. A csomagban `[TBD]` van benne; a skill a saját fájlját másolja a helyére.
3. Ebből a mappából: `python3 -I ajanlat.py tartalom/<nev>.json` → `ki/<nev>.pdf` és `ki/<nev>.html` (hiányzó adatnál `ki/<nev>.VAZLAT.pdf`).
4. Nézd meg a PDF-et képként is (`pdftoppm -r 80 -png ki/<nev>.pdf ki/<nev>`, vagy `gs -q -o ki/<nev>-%d.png -sDEVICE=png16m -r80 ki/<nev>.pdf`), mielőtt átadod.

| Mező | Mi |
|---|---|
| `marka` | `kert` (kerti munka) vagy `muhely` (famunka, bútor-összeszerelés). Vegyes munkánál Lacit kérdezd |
| `szam`, `targy` | az ajánlatszámot Laci mondja; mi készül, egy sorban |
| `kelt`, `ervenyes` | `ÉÉÉÉ-HH-NN`; az érvényesség a keltnél későbbi |
| `megrendelo` | `nev` kötelező; `cim`, `adoszam`, `elerhetoseg` elhagyható |
| `bevezeto` | 1–4 sor: köszönet, mire szól, miből áll; „mi” hangon, megszólítás nélkül vagy úgy, ahogy az ügyfél Lacit szólítja |
| `tetelek` | `nev`, `leiras` (elhagyható), `ar`: egész forint idézőjel és szóköz nélkül, például `150000` |
| `feltetelek` | `cim`, `szoveg`; a szöveg kis kezdőbetűs mondat |
| `afa` | csak ha eltér a `kiallito.json`-étól |

- Árat, határidőt, garanciát, szabványt, fizetési feltételt nem találsz ki. Ami hiányzik, `[TBD: mi]`: ilyenkor a fájl neve `.VAZLAT`, és nem küldhető. Hiányzó árnál az `ar` nem lehet szöveg: hagyd ki a tételt, és sorold fel Lacinak, vagy kérdezz.
- **Érvényesség, ajánlatszám:** kérdezd meg. Ha nincs válasz: `szam`: `[TBD: ajánlatszám]`; az `ervenyes` mezőbe a kelt utáni 30. nap kerül, és a feltételek közé `{"cim": "Érvényesség", "szoveg": "[TBD: Laci erősítse meg]"}`, így a fájl `.VAZLAT` marad.
- Amit Laci szerint nem kell felszámolni („kiszállás nincs”), annak a sorát hagyd el, és ne írj róla ígéretet.
- `feltetelek`: legalább egy sor. Ha Laci nem mondott feltételt: `Fizetés`, `[TBD: Laci feltétele]`.
- Hiányzó árnál a végösszeg sem teljes: legyen a feltételek között `[TBD: a(z) … ára]`.
- A végösszeget a script számolja.
- Az ajánlat mindkét márkán világos.
