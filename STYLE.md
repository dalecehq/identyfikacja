# Styl Dalece

Zasady, według których robimy wszystko, co nosi znak Dalece: stronę, dokumenty, posty, prezentacje, naklejki.

## 1. Idea

**Dalece** to po polsku „w dużym stopniu, daleko idąco”. Hasło: **„Poza horyzont.”**

Motyw przewodni to horyzont i dal. Obraz z grubych pikseli rozpada się w papier, a napis rozsypuje się w piksele, jakby znikał w oddali. Wszystko jest jednobitowe: albo tusz, albo papier.

## 2. Logo

![Logo Dalece](logo/dalece-logo.png)

Pikselowy napis **DALECE**. Litery D-A-L-E są pełne, od C zaczynają się rozpadać w szachownicę, a ostatnie E rozsypuje się w pojedyncze piksele w prawo, „w dal”.

| Wersja | Plik | Kiedy |
| --- | --- | --- |
| Podstawowa | `logo/dalece-logo.svg` | tusz na papierze |
| Negatyw | `logo/dalece-logo-negatyw.svg` | papier na tuszu, na ciemnych materiałach |
| Bez tła, ciemne | `logo/dalece-logo-przezroczyste.svg` | na jasnych zdjęciach i tłach |
| Bez tła, jasne | `logo/dalece-logo-jasne-przezroczyste.svg` | na ciemnych zdjęciach i tłach, ciemny motyw |

Każda wersja jest też w PNG obok SVG. Do druku i stron zawsze używaj SVG.

**Zasady:**

- **Pole ochronne:** wokół logo zostaw wolne miejsce co najmniej na pół wysokości liter.
- **Najmniejszy rozmiar:** 120 px szerokości na ekranie, 25 mm w druku. Mniejsze logo zlewa drobne piksele rozpadu w szarą plamę. Poniżej tego rozmiaru używaj ikonki.
- **Jeden kolor:** logo jest zawsze całe w jednym kolorze: w tuszu albo w papierze, a w wariantach kolorystycznych (punkt 4) w kolorze dopasowanym do strony.
- **Nie wolno:** obrysów, cieni, gradientów, poświaty, obracania, rozciągania, zmiany kolejności liter ani „dopieszczania” rozpadu. Rozpad jest częścią znaku i zostaje taki, jaki jest.
- **Nie składaj logo czcionką.** Logo jest rysowane. Czcionka Tiny5 ma podobny charakter, ale to nie te same litery.

Logo powstało z grafiki wygenerowanej w Gemini (`logo/zrodlo/gemini-wariant-1.png`). Skrypt `logo/generuj.py` przenosi ją do SVG pole po polu, 1:1.

## 3. Ikonka

![Ikonka](ikonka/dalece-ikonka-negatyw-180.png)

Litera **D** wycięta prosto z logo, na kwadracie. Podstawowa jest wersja **negatyw** (papier na tuszu), bo jest wyraźna i w jasnym, i w ciemnym otoczeniu.

| Plik | Kiedy |
| --- | --- |
| `ikonka/favicon-negatyw.ico` | karta przeglądarki (16, 32 i 48 px w jednym pliku) |
| `ikonka/dalece-ikonka-negatyw.svg` | ikonka strony w SVG |
| `ikonka/dalece-ikonka-negatyw-180.png` | ekran iPhone'a |
| `ikonka/dalece-ikonka-negatyw-192.png`, `-512.png` | Android, awatary (GitHub, LinkedIn, media społecznościowe) |
| pliki bez „negatyw” | wersja jasna, na ciemne tła |

Każdy rozmiar jest rysowany osobno (`ikonka/generuj.py`), tak żeby piksele litery trafiały w pełne piksele ekranu. Nie skaluj ikonki z innego rozmiaru, tylko weź gotowy plik.

### Obrazek do podglądu linku

![Podgląd linku](udostepnianie/dalece-udostepnianie-1200x630.png)

`udostepnianie/dalece-udostepnianie-1200x630.png`: to, co pokazuje się po wklejeniu linku do strony na LinkedInie, Messengerze, Slacku czy X. Logo i hasło na papierze, z prawej horyzont z tego samego shadera co strona. Ten sam obrazek pasuje jako podgląd repozytoriów na GitHubie (Settings → Social preview).

## 4. Kolory

Tylko dwa kolory (1-bit). Wszystko, łącznie z obrazami, jest albo tuszem, albo papierem.

| Nazwa | HEX | RGB | Rola |
| --- | --- | --- | --- |
| **Tusz** | `#0d0c0a` | 13, 12, 10 | tekst, logo, ciemne piksele |
| **Papier** | `#ece6d6` | 236, 230, 214 | tło, jasne piksele, logo w negatywie |
| Papier 2 | `#e2dbc8` | 226, 219, 200 | tylko do odróżnienia sekcji na tle papieru |

- **Kontrast:** tusz na papierze ma ok. 16:1, czyli z dużym zapasem ponad wymogi dostępności (WCAG AAA).
- **Nie używamy czystej bieli ani czystej czerni.** Ciepły papier sprawia, że Dalece wygląda jak druk, a nie jak ekran.
- **Bez szarości z przezroczystości.** Półtony robimy ditherem (punkt 6).
- **Gotowe pliki:** `kolory/kolory.css` (zmienne CSS i fragment do Tailwind 4) oraz `kolory/kolory.json`.

### Warianty kolorystyczne materiałów

![Trzy warianty kolorystyczne](kolory/warianty.png)

Do ofert, ulotek i prezentacji mamy trzy warianty w pełnym kolorze. Pierwszy raz użyte w ofercie dla szkół (grudzień 2026). Strona internetowa i podstawowe logo zostają w tuszu i papierze, warianty są tylko do materiałów sprzedażowych.

| Wariant | Tło okładki | Akcent | Logo | Horyzont na dole |
| --- | --- | --- | --- | --- |
| **A. Kobalt** | kobalt `#254edb` | żółty `#ffd84d` („AI.”) | żółte, w środku dokumentu kobaltowe | tak: słońce `#ff5c39`, woda `#a9c3ff` |
| **B. Koral** | koral `#e54826` | biały tytuł, hasło w kolorze tekstu `#151412` | białe, w środku dokumentu koralowe | tak: słońce `#ffd84d`, woda `#254edb` |
| **C. Jasna** | jasny papier `#fcfaf4` | kobalt `#254edb` i koral `#e54826`, pastelowe kafelki | kobaltowe | nie |

- **Okładka i tył w kolorze, środek jasny** (`#fcfaf4`), żeby dłuższy tekst czytało się wygodnie.
- **Proste formy:** karty z zaokrągleniem 4 mm, bez plakietek, numerków i etykiet wersalikami.
- **Horyzont:** pikselowa poświata i woda, a samo słońce gładkie, okrągłe u góry, z pasami w dolnej części. Bez linii horyzontu.
- **Bez gradientów i przezroczystości,** bo część przeglądarek PDF rysuje je źle.
- **Gotowe pliki:** `kolory/warianty.css` (zmienne i klasy `.dalece-kobalt`, `.dalece-koral`, `.dalece-jasna`), `kolory/warianty.json` i podgląd `kolory/warianty.html`.

## 5. Czcionki

Wszystkie z Google Fonts, na licencji SIL Open Font License, czyli darmowe także do użytku komercyjnego.

| Czcionka | Do czego | Ustawienia |
| --- | --- | --- |
| [**Tiny5**](https://fonts.google.com/specimen/Tiny5) | wielkie napisy, liczby, akcenty pikselowe | czcionka zmienna: szerokość (`wdth` 50–200), grubość; na stronie napis DALECE |
| [**Host Grotesk**](https://fonts.google.com/specimen/Host+Grotesk) | hasła, nagłówki, tekst | 600 do haseł i nagłówków, 400 do tekstu ciągłego |
| [**Inter**](https://fonts.google.com/specimen/Inter) | dłuższe teksty, dokumenty | 400–600; na zapas, na stronie dziś nieużywana |
| [**JetBrains Mono**](https://fonts.google.com/specimen/JetBrains+Mono) | etykiety, dane, drobne podpisy wersalikami | 400–700, odstęp liter ok. 0,15 em; na zapas |

- Hasło piszemy z kropką: **„Poza horyzont.”**, czcionką Host Grotesk 600.
- Tiny5 tylko w dużych rozmiarach (od ok. 48 px). Mniejsza zamienia się w mrowie pikseli.
- W dokumentach (Word, Google Docs, prezentacje): nagłówki Host Grotesk, tekst Inter.

## 6. Obraz i piksel

- **1-bit:** każdy piksel to tusz albo papier. Szarości udaje się ditherem: siatką Bayera 8×8 z domieszką szumu, żeby nie było widać regularnej kratki.
- **Gruby piksel:** na stronie piksel obrazu ma 8 px. Pod kursorem lupa powiększa 1,7× i drobi piksel do 3 px („zobacz dalej”).
- **Bez ramek:** obraz nie siedzi w prostokącie, tylko rozpada się pikselami w papier. Na szerokim ekranie z lewej, na wąskim od dołu.
- **Motywy:** linia horyzontu, pół-słońce cięte poziomymi pasami, odbicie w wodzie, ląd na pierwszym planie, daleki statek widoczny dopiero przez lupę.
- **Zdjęcia:** jeśli kiedyś będą, przepuszczamy je przez ten sam dither 1-bit w kolorach tuszu i papieru. Nie wstawiamy kolorowych zdjęć.

## 7. Formy i układ

- Ostre kąty, bez zaokrągleń, bez miękkich cieni i gradientów.
- Jeśli cień, to twardy, przesunięty i w kolorze tuszu (jak piksel obok piksela).
- Linie i obramowania grube (2–3 px), w kolorze tuszu.
- Strona główna: obraz zajmuje ok. 3/4 szerokości. Napis DALECE stoi na linii horyzontu i przechodzi z papieru w obraz: na papierze jest czarny, na obrazie jasny z twardym konturem. Na telefonie napis stoi pod obrazem, na jasnym tle.

## 8. Ruch

- Spokojny i powolny: słońce, chmury, fale.
- Wejścia skokowe, „pikselowe” (`steps()`), a nie płynne rozjaśnianie.
- Przy ustawieniu systemu „ogranicz ruch” wszystko stoi i widać jedną klatkę.

## 9. Język

- Po polsku, krótko i rzeczowo, bez korporacyjnej nowomowy.
- Mówimy, co robimy i jaki to daje efekt, a nie jak bardzo jesteśmy innowacyjni.
- Nazwa zawsze „Dalece” (w logo DALECE). Nie odmieniamy jej w tytułach i hasłach.
