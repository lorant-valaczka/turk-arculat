# Posztsablonok kitöltése

Kinek szól: annak a Claude-nak, aki posztképet készít a Türk Kertnek vagy a Türk Műhelynek.

## Menet
1. Válassz sablont a lenti táblából. A kép 1080 × 1350 px, a telefonon kb. 360 px széles.
2. Írj egy JSON-t a `tartalom/` mappába, kis betűs, ékezet nélküli névvel (pl. `kesz-komposztalo.json`).
3. Futtasd ebből a mappából: `python3 -I poszt.py tartalom/<nev>.json`
4. Ha ✖ jön, a kép nem készült el: javítsd a kiírt hibát, rövidíts, és futtasd újra. A sablont, a `poszt.py`-t és a CSS-t ne írd át.
5. Nézd meg a `ki/<nev>.png`-t. Ha `.VAZLAT.png` lett, `[TBD]` van benne: így nem posztolható.
6. A kísérőszöveg a `ki/<nev>.txt`-ben áll (ha adtál `kisero`-t). Posztolni Laci szokott, te nem.

A `minta-*` fájlok példák: az elrendezést mutatják, nem posztok. A szövegük „Minta” jelöléssel áll; ha ebből bármi más nevű fájlban marad, a script hibát ad.


## Amit nem írsz
- Árat, bért, határidőt, véleményt, referenciát, ügyfélnevet, utcát: ha nincs meg Lacitól, `[TBD: mi hiányzik]` kerül a helyére.
- Bútorkészítés, növényvédelem, öntözőrendszer. Bútornál összeszerelés lehet.
- Az „asztalos” szó.
- „Türk Garden and Wood”: csak az új névről szóló posztban, múlt időben.

## Hang
Tegezünk, és „mi” beszélünk, konkrét igével: „Sövényt vágunk, és a nyesedéket el is visszük.” Nincs felkiáltójel-halmozás, nincs jelzőhalmozás, nincs „cégünk”, „szakértő csapatunk”, „forradalmi”. A cím lehet mondat (ponttal) vagy egy tárgy neve (pont nélkül).
Telefonszám mindig: +36 20 446 5640

## A nyolc sablon
A szám a karakterek felső határa szóközzel, * = kötelező. A `marka` értéke `kert` vagy `muhely` (a Műhely képe sötét), az `uj-nev`-nél `kozos`. A pontos korlátok a `sablonok/sablonok.json`-ban.

| `sablon` | Mire | Kép | Mezők |
|---|---|---|---|
| `allashirdetes` | munkatársat keresünk | 0–1 | felirat* 24 · munkakor* 48 · tenyek* 2–4 pár, címke 14, érték 34 · hivas* 22 · telefon* 18 |
| `igy-keszult` | munka lépésről lépésre | 2–4, mindegyikhez felirat 30* | felirat* 24 · cim* 56 · hely 26 |
| `uj-nev` | a névváltás bejelentése, egyszer | nincs | felirat* 24 · cim* 56 · mondat 90 · telefon 18 |
| `kesz-munka` | egy kész munka fotója | 1 | felirat* 24 · cim* 56 · hely 26 |
| `elotte-kesz` | ugyanaz a hely előtte és készen | 2: első az előtte | felirat* 24 · cim* 56 · hely 26 |
| `szolgaltatas` | mit vállalunk | 0–1 | felirat* 24 · cim* 48 · tetelek* 3–6 sor (fotóval 3–4), soronként 34 · hivas* 22 · telefon* 18 |
| `szezon` | most mit és meddig vállalunk | 0–1 | felirat* 24 · cim* 48 · mikor* 34 · hivas* 22 · telefon* 18 |
| `rovid-hir` | egy-két mondat, pl. elmaradó munka | nincs | felirat* 24 · szoveg* 90 · telefon 18 |

Kísérőszöveg: legfeljebb 400 karakter és 3 hashtag.

A `tetelek` sima lista (`["Mulcsolás", "Lombgyűjtés"]`), a `tenyek` címke–érték párok (`[["Hol", "Debrecen és környéke"]]`).

Melyiket válaszd: új vagy állandó munka felsorolva → `szolgaltatas`; időponthoz kötött → `szezon`; egy mondat, kép nélkül → `rovid-hir`.
A `kesz-munka`, `elotte-kesz` és `igy-keszult` képén nincs telefonszám: a hívás a kísérőszövegbe kerül.
`hely`: ha Laci nem mond mást, „Debrecen és környéke”, vagy maradjon ki.

## Szöveg
- Laci üzenete a tény. Amit nem mondott (mit, mikor, mennyit), azt nem teszed hozzá: ha ő „a mi munkánk volt”-ot ír, abból nem lesz „mi nyírtuk”.
- A kész képet és a kísérőszöveget Laci nézi meg, mielőtt kimegy; a jelentésedben sorold fel, mit fogalmaztál te.
- A cím akkor kap pontot, ha mondat vagy mondatként hangzik („Virágláda, a helyén.”); puszta tárgynév végén nincs pont.
- Kísérőszöveg nem kötelező. Ha van: 1–3 rövid mondat, a végén a hívás. Hashtag: `#türkkert` vagy `#türkműhely`, `#debrecen`; más csak Laci kérésére.

## Képek
- A fájl a `kepek/` mappában van; a JSON-ban csak a neve áll. Csak Laci saját fotója. Keresd ki a nevéből, és nyisd is meg: ha több is illik, kérdezd meg Lacit.
- Arc, ember vagy felismerhető ügyfélkert (ház, házszám, egyedi kert) csak az érintett beleegyezésével. Ha nem tudod, megvan-e: vágd ki a képből, vagy állj meg, és kérdezd meg Lacit. Előre körbevágott másolat mehet a `kepek/`-be, új néven.
- A `fokusz` (`"50% 40%"`): első szám vízszintesen, második függőlegesen, 0 % a bal, illetve a felső szél. Csak azon az irányon hat, amerre a kép kilóg a keretből; ami nem esik ki magától, azt előre kell levágni.
- A keret mérete a szöveg hosszától függ. Kb.: `kesz-munka` 1080 × 800–970, `szolgaltatas` és `szezon` fotóval 1080 × 400–740, `elotte-kesz` kétszer 1080 × 420–490, tehát nagyon fekvő.
- Fotó nélkül (`"kepek": []`) az álláshirdetésnél, a szolgáltatásnál és a szezonnál a márka mintája áll a kép helyén.
- Az `elotte-kesz` képei ugyanabból az irányból készültek. Ha nincs ilyen pár, `kesz-munka` legyen belőle.

## Minta
```json
{
  "sablon": "kesz-munka",
  "marka": "muhely",
  "mezok": {
    "felirat": "Kész munka",
    "cim": "Virágláda, a helyén.",
    "hely": "Debrecen és környéke"
  },
  "kepek": [{"fajl": "muhely-3-39.jpg", "fokusz": "50% 55%", "alt": "Piros virágláda a kerítés mellett"}],
  "kisero": {"szoveg": "Ha te is szeretnél valamit fából a kertedbe, hívj minket: +36 20 446 5640", "hashtag": ["#türkműhely", "#debrecen"]}
}
```

## Mintaképek
Minden sablonról van egy kép és a hozzá tartozó JSON: `../../mintakepek/`. A kép példa, nem kitöltendő sablon.
