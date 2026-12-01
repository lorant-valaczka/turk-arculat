# Türk Kert és Türk Műhely – logócsomag

A fájlok a mesterfájlokból készültek; a név mindenhol görbésítve áll, betűt nem kell telepíteni. A használat szabályai a brandbookban: 1. Jel, 3.7 Nyomtatás, 8. Alkalmazások.

## Melyiket mire

| Mire | Mappa | Megjegyzés |
|---|---|---|
| Weboldal, prezentáció, közösségi média | `svg/`, `png/` | az SVG bármekkorára nagyítható; a PNG átlátszó hátterű, a logók 2400, a jelek 1200 px szélesek |
| Nyomda: fényes vagy selyemfényű papír | `pdf-fenyes/` | vektoros PDF, CMYK, Coated FOGRA39 értékekkel |
| Nyomda: matt, ofszet papír | `pdf-matt/` | vektoros PDF, CMYK, Uncoated FOGRA29 értékekkel |
| Böngészőfül, telefon kezdőképernyője | `favicon/kert/`, `favicon/muhely/` | lásd lent |

## A fájlnevek

`turk-<márka>-<forma>-<szín>` · a jel önmagában: `turk-jel-<nagy|kicsi>-<szín>`

- **Forma:** `vizszintes-nagy` (a név nagybetűje legalább 28 px, illetve nagy méret) · `vizszintes-kicsi` (ez alatt) · `allo-nagy` · `allo-kicsi` · `allo-himzes` (a kicsi jel, vastagabb névvel: csak hímzésre).
- **Szín:** `szines` (a jel a márka színében, a név Föld) · `sotet-alapon` (a világos pár és Papír: sötét képernyős felületre; nyomdai változata nincs) · `fold` (egy szín) · `papir` (negatív, sötét vagy márkaszínű alapra).
- **Nagy vagy kicsi jel:** képernyőn 48 px, nyomtatásban 20 mm szélesség alatt a kicsi áll; hímzésen mindig a kicsi.

## Színek

| | Képernyő | CMYK fényes | CMYK matt |
|---|---|---|---|
| Zöld (Kert) | #236436 | 90 35 100 30 | 100 41 96 36 |
| Barna (Műhely) | #804318 | 32 74 100 42 | 45 82 93 47 |
| Föld | #231912 | 83 77 63 96 | 98 70 44 88 |
| Papír | #F7F3EA | 4 4 10 0 | 4 4 8 0 |

12 pt alatti szöveg a Föld helyett 100% K. Pantone és hímzőcérna: [TBD], a nyomdával és a hímzővel választandó. A végső színt a nyomda proofja dönti el.

## Favicon

Márkánként: `favicon.ico` (16, 32, 48 px), `favicon.svg`, `favicon-16/32/48.png` – a márka színű korong, rajta a Papír színű kicsi jel. `apple-touch-icon.png` (180), `icon-192.png`, `icon-512.png` – négyzet, mert a telefon maga kerekíti le.

```html
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
```
