<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="logo/dalece-logo-jasne-przezroczyste.svg">
    <img src="logo/dalece-logo-przezroczyste.svg" alt="Dalece" width="70%">
  </picture>
</p>

# Identyfikacja wizualna Dalece

Logo, ikonka, kolory i zasady stylu. Wszystko, czego potrzeba, żeby materiały Dalece wyglądały spójnie.

**Zasady są w [STYLE.md](STYLE.md).** Tu jest tylko spis i najczęstsze rzeczy.

## Najczęściej potrzebne

| Potrzebuję… | Plik |
| --- | --- |
| logo na jasne tło | [logo/dalece-logo-przezroczyste.svg](logo/dalece-logo-przezroczyste.svg) |
| logo na ciemne tło | [logo/dalece-logo-jasne-przezroczyste.svg](logo/dalece-logo-jasne-przezroczyste.svg) |
| logo z tłem (np. do maila, dokumentu) | [logo/dalece-logo.png](logo/dalece-logo.png) |
| awatar (GitHub, LinkedIn, social media) | [ikonka/dalece-ikonka-negatyw-512.png](ikonka/dalece-ikonka-negatyw-512.png) |
| ikonkę strony | [ikonka/favicon-negatyw.ico](ikonka/favicon-negatyw.ico), [ikonka/dalece-ikonka-negatyw.svg](ikonka/dalece-ikonka-negatyw.svg) |
| obrazek do podglądu linku (1200×630) | [udostepnianie/dalece-udostepnianie-1200x630.png](udostepnianie/dalece-udostepnianie-1200x630.png) |
| kolory do kodu | [kolory/kolory.css](kolory/kolory.css), [kolory/kolory.json](kolory/kolory.json) |

## Kolory

| | HEX |
| --- | --- |
| **Tusz** | `#0d0c0a` |
| **Papier** | `#ece6d6` |
| Papier 2 (pomocniczy) | `#e2dbc8` |

## Czcionki

**Tiny5** (pikselowa, duże napisy) i **Host Grotesk** (hasła, nagłówki, tekst). Na zapas: **Inter** do dłuższych tekstów i **JetBrains Mono** do etykiet. Wszystkie darmowe, z Google Fonts. Szczegóły w [STYLE.md](STYLE.md#5-czcionki).

## Co gdzie jest

```
identyfikacja/
├── STYLE.md          zasady: logo, ikonka, kolory, czcionki, obraz, ruch, język
├── logo/             logo w SVG i PNG (4 wersje)
│   ├── zrodlo/       grafika źródłowa z Gemini
│   └── generuj.py    odtwarza logo z grafiki źródłowej
├── ikonka/           litera D: SVG, PNG 16–512 px, favicon.ico
│   └── generuj.py    odtwarza ikonkę z logo
├── kolory/           kolory jako CSS i JSON
└── udostepnianie/    obrazek do podglądu linku 1200×630
    └── generuj.html  odtwarza go shaderem strony (otwórz w Chrome i zrób zrzut 1200×630)
```

Skrypty wymagają Pythona i biblioteki Pillow (`pip install pillow`). Najpierw `logo/generuj.py`, potem `ikonka/generuj.py`.

## Gdzie to jest używane

- Strona: [dalecehq/dalecehq.github.io](https://github.com/dalecehq/dalecehq.github.io), https://dalecehq.github.io
- Wizytówka organizacji na GitHubie: [dalecehq/.github](https://github.com/dalecehq/.github)

---

© 2026 Dalece. Logo i ikonka są znakami Dalece: wszelkie prawa zastrzeżone. Czcionki należą do ich autorów i są na licencji SIL Open Font License.
