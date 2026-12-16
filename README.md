# mx-video-lab

Narzędzia do pracy z analogowymi mikserami wideo **Panasonic WJ-MX10** i **WJ-MX30** (PAL, lata 90.):
emulator analogowego feedbacku, plansze testowe z analizą obrazu z grabbera
oraz szkic sterowania MX10 przez MIDI.

## Mini manual

**Otwórz:** https://koswir.github.io/mx-video-lab/ w Chrome. Nic nie trzeba instalować.

![Panel emulatora](docs/panel.jpg)

### Pierwsze 5 minut

1. Po otwarciu strony pętla już działa. Wejściem jest generator figur, a obraz z wyjścia wraca na wejście w każdej klatce.
2. Ruszaj **Feedback** (zakładka Mikser, sekcja Mikser), **Wzmocnienie Y** i **Faza / hue** (Tor analogowy),
   **Skala** i **Obrót** (Geometria). Feedback blisko 1 z wzmocnieniem trochę powyżej 1 daje klasyczne „tunele”.
3. Nie wiesz, od czego zacząć? Sekcja **Losowanie**: Mikser, Figury, Wipe, Glitche albo 🎲 Wszystko.
4. Coś poszło za daleko: **Ctrl+Z** cofa, **Wyczyść pętlę** (`R`) zeruje obraz, **⟲ reset** przy nagłówku
   przywraca sekcję, a dwuklik na suwaku przywraca jego wartość domyślną.
5. Fajny stan zapisz w **Scenach (cały obraz)**: klik w pusty slot = zapis, klik w zapisany = powrót.

### Jak obsługiwać suwaki

| Akcja | Efekt |
|---|---|
| dwuklik na suwaku | wartość domyślna |
| klik na liczbie po prawej, wpisz, Enter | dokładna wartość z klawiatury (Esc anuluje) |
| Ctrl/Alt + przeciąganie | 10× dokładniej |
| Shift + przeciąganie | 50× dokładniej |
| kółko myszy (w Control layout zawsze, w zwykłym widoku z Ctrl/Alt/Shift) | mały krok |
| ● obok suwaka albo przycisku | MIDI learn: kliknij, potem rusz gałką albo uderz w pad |

### Zakładki

| Zakładka | Do czego |
|---|---|
| **Mikser** | wejście, pętla (wyczyść, freeze, reset, cofnij), losowanie, wyjście i widok, master, sceny, wszystkie parametry pętli |
| **Glitch** | zbendowane urządzenia: circuit bending, sygnał CVBS, oscylator, wejście bez synchro, bufor cyfrowy; sceny glitchy |
| **Kamera** | feedback optyczny: monitor CRT w pętli i kamera (CCD, CMOS, lampy Newvicon i Saticon) |
| **Klipy** | pliki wideo i YouTube jako wejście, skrecz, pętla IN/OUT, sceny klipów; maski wipe |
| **Figury** | edytor figur generatora, tekst jako figura, figury jako kształt wipe |
| **Mod** | LFO i audio (mikrofon, interfejs) ruszają parametrami bez przesuwania suwaków |
| **Makro** | jedno pokrętło rusza kilkoma parametrami, każdym w swoim zakresie (precyzyjne MIDI) |
| **CRT** | wygląd podglądu: monitor CRT, maska, scanlines, wypukłość (nie wraca do pętli) |

### Sceny, morph i transform

- Banki po 8 scen: cały obraz, glitche, modulacja, klipy, maski, figury. Klik w pusty = zapis, klik = przywołanie,
  Shift+klik = nadpisz, prawy klik = wyczyść.
- **Morph [s]**: czas płynnego przejścia przy przywołaniu sceny.
- **Transform**: Alt+klik na scenie ustawia ją jako cel (przerywana ramka). Suwak Transform 0…1 przechodzi ręcznie
  od bieżącej sceny do celu. Zapis w połowie drogi daje nową scenę ze stanem pośrednim.
- **Master 1–8** odpala naraz scenę N we wszystkich bankach z zaznaczonym „sync z masterem”.

### Makra w 30 sekund

Ustaw stan początkowy → **● Learn** → przestaw suwaki do stanu końcowego → **■ Learn**. Suwak makra 0…1 przechodzi
teraz między tymi stanami. Wąski zakres (np. feedback 0,90–0,95) daje 128 kroków MIDI na krótkim odcinku.

### Praca na żywo

- **Control layout**: mały podgląd i wszystkie parametry naraz, bez przewijania. Strona 2 to figury: przyciski, sceny
  i zestawy figur pod podglądem, a karty figur w siatce obok.
  **Wyjście na 2. monitor** (`O`): osobne okno z samym obrazem na projektor albo HDMI.
- **Skórka** (Wyjście i widok): nowoczesna (domyślna), świnki morskie, rack studyjny, fosfor / OSD, Panasonic beż, klasyczna.
- **Nagrywaj** (`N`): zapis obrazu do pliku wideo.
- **Projekt → plik** zapisuje wszystko (suwaki, sceny, figury, modulację, makra, mapę MIDI); **Wczytaj z pliku** przywraca.

![Control layout](docs/control_layout.jpg)

### Klawiatura

| Klawisz | Akcja | Klawisz | Akcja |
|---|---|---|---|
| `Ctrl+Z` / `Ctrl+Shift+Z`, `Ctrl+Y` | cofnij / ponów | `Spacja` | play / pauza klipu |
| `R` | wyczyść pętlę | `←` `→` | klatka wstecz / naprzód (Shift 10, Alt 30) |
| `S` | freeze | `1`–`8` | sceny klipów (Shift = zapis) |
| `M` | losuj mikser | `F` | pełny ekran |
| `G` | losuj figury | `O` | wyjście na 2. monitor |
| `W` | losuj wipe | `A` | następne proporcje obrazu |
| `X` | losuj glitche | `C` | CRT wł/wył |
| `L` | losuj wszystko | `N` | nagrywanie |
| `Z` | następny zestaw figur | `P` | pipeta (kolor chroma key) |
| `H` | ukryj / pokaż panel | `Esc` | przerwij MIDI learn / pipetę |

### MIDI: domyślne pady (nuty)

| Nuty | Bank |
|---|---|
| 36–43 | sceny klipów |
| 44–51 | sceny figur |
| 52–59 | sceny masek |
| 60–67 | sceny całego obrazu |
| 68–75 | master 1–8 |
| 76–83 | sceny modulacji |
| 84–91 | sceny glitchy |

Gałki (CC) przypisujesz przez ● przy suwaku. Mapę MIDI zapiszesz pod nazwą albo do pliku .json (sekcja Mapa MIDI).

Szczegółowy opis wszystkich funkcji jest niżej.

---

## 1. Emulator feedbacku (`index.html`)

**Uruchom:** https://koswir.github.io/mx-video-lab/ (w Chrome)

Symuluje pętlę **PROGRAM OUT → SOURCE**: każda klatka wraca na wejście i przechodzi przez to,
co w prawdziwym mikserze zmienia obraz w każdym obiegu.

![Podgląd: domyślny, spirala, luma key, paint + mosaic](docs/podglad_presety.jpg)

| Grupa | Parametry |
|---|---|
| Mikser | feedback (dźwignia), tryb mix / luma key / wipe koło, key level LOWER/UPPER, joystick X/Y |
| Tor analogowy | wzmocnienie Y, lift, nasycenie, obrót fazy koloru na klatkę, peaking (domyślnie 0, czyli bez wyostrzania), opóźnienie chromy, szum |
| Geometria | przesunięcie H/V (timing synchronizacji), skala, obrót, pochylenie i skręt kamery z ogniskową (perspektywa) |
| Cyfrowy VIDEO 1 (MX10) | Y 512 i chroma 128 próbek na linię (według instrukcji serwisowej), kwantyzacja 8 bit, paint 1–8 bit, mosaic, nega, opóźnienie 1–4 klatek, strobe |

**Czułość suwaków:** geometria (przesunięcie, skala, obrót) i faza koloru mają nieliniowe suwaki.
Koło środka zmiany są bardzo drobne, a duże wartości są dopiero na końcach. Pętla działa raz na klatkę
ekranu (50–60 razy na sekundę), więc nawet skala 1.002 szybko narasta. Dwuklik na suwaku przywraca
wartość domyślną. MIDI CC rusza suwakiem, więc ma tę samą krzywą.

**Wejście:** wbudowany generator, kamera albo grabber (przycisk „Kamera / grabber…”), plik wideo albo YouTube.
Obraz z wejścia wypełnia kadr bez rozciągania (nadmiar jest ucinany).

**Generator** rysuje losowy zestaw 3–6 figur (koła, pierścienie, prostokąty, paski, trójkąty, wielokąty,
gwiazdy, krzyże) z losowymi kolorami, ruchem, obrotem i pulsowaniem. Przy każdym uruchomieniu strony
zestaw jest inny. Nowy wylosujesz przyciskiem „Losuj figury”, klawiszem `G` albo padem MIDI
(kropka ● obok przycisku). Tło zostaje czarne, żeby luma key miał co wycinać.

**Zakładka „Figury”** (przełącznik na górze panelu) to edytor figur generatora:
- przy każdej figurze: kształt, kolor, rozmiar, środek X/Y, zasięg ruchu X/Y, tempo, obrót, puls,
  zmiana koloru w czasie, jasność, kontur i jego grubość,
- **⏸** zatrzymuje jedną figurę w miejscu (pozostałe dalej się ruszają), **✕** ją usuwa,
- **+ Dodaj figurę** (nowa stoi na środku, ruch ustawisz suwakami), **Zatrzymaj / Wznów wszystkie**,
  **Losuj figury**.

**Sceny figur:** 8 pól, działają jak sceny wideo. Puste pole zapisuje aktualne figury, pełne je wczytuje.
Shift+klik nadpisuje, prawy klik czyści. Pady MIDI: nuty 44–51 (G#1–D#2), czyli zaraz za scenami
wideo (36–43). Kropką ● przypiszesz inną nutę lub CC.

**Zestawy figur:** zapis pod nazwą, wczytanie, usunięcie, **Następny zestaw** (klawisz `Z` albo pad MIDI)
oraz **Eksport / Import** pliku `.json`, żeby wymieniać się zestawami. Sceny i zestawy zapisują się
w przeglądarce, a figury wracają dokładnie w tym miejscu i stanie, w jakim były (zatrzymane też).

![Zakładka Figury](docs/figury.png)

### Tryby miksera, kształty wipe i klucze

Suwak **Tryb**: mix, luma key, wipe, odwrócony luma key, chroma key.

- **Wipe:** 11 kształtów (suwak „Kształt wipe”): koło, kwadrat, romb, gwiazda, krzyż, poziomy, pionowy,
  ukos, żaluzje, zegar i maska z pliku. Do tego miękkość krawędzi i odwrócenie. Joystick przesuwa
  środek kształtu.
  **Losuj wipe** (klawisz `W` albo pad MIDI) losuje kształt, miękkość, odwrócenie i środek, i przełącza
  na tryb wipe. „Losuj mikser” też zawsze losuje wipe, ale trybu nie zmienia.

### Strona główna

Góra zakładki Mikser jest podzielona na sekcje: **Wejście** (źródło, grabber), **Pętla** (wyczyść, freeze,
reset miksera, cofnij/ponów), **Losowanie**, **Wyjście i widok** (pełny ekran, 2. monitor, proporcje, Control layout,
skórka), dalej Master i sceny.

### Przyciski losowania (sekcja Losowanie)

- **Losuj mikser** (klawisz `M`): kolor, ostrość, opóźnienie chromy, przesunięcie, zoom, joystick i wipe.
- **Losuj figury** (`G`), **Losuj wipe** (`W`), **Losuj glitche** (`X`).
- **🎲 Losuj wszystko** (`L`): mikser, wipe, figury i glitche naraz.

Każdy przycisk ma kropkę MIDI learn (●), więc można go przypisać do padu. Losowanie to jeden krok cofania (Ctrl+Z).
- **Maska z pliku** (obraz albo wideo, np. czarno-biały gradient): jasność maski mówi, w jakiej
  kolejności obraz przechodzi w pętlę. Ciemne miejsca przechodzą pierwsze, jasne ostatnie. Wideo maski
  gra w pętli.
- **Odwrócony luma key:** wycina jasne miejsca zamiast ciemnych (te same suwaki LOWER/UPPER).
- **Klucz: dźwignia** (dotyczy luma key, odwróconego luma key i chroma key):
  - `wzmoc.` (domyślnie): dźwignia to wzmocnienie pętli w wyciętym obszarze.
  - `mix` (jak w Panasonicach): w wyciętym obszarze pętla jest zawsze na 100%, a na kluczowanych
    obiektach dźwignia miesza wejście z pętlą. Przy 0 obiekty są pełne, im wyżej, tym bardziej się
    „rozpuszczają” w feedbacku. Pętlę trzymasz w ryzach suwakami toru analogowego (wzmocnienie ≤ 1,
    lift lekko na minus), inaczej z czasem wybieli się.
- **Chroma key:** kliknij **🎯 Pipeta** (albo `P`), potem kliknij w obraz. Kolor jest brany z samego
  wejścia, średnia z 5×5 pikseli, a tryb przełącza się sam. Kolor można też wybrać ręcznie z próbnika.
  Dostrajasz suwakami „Chroma: tolerancja” i „Chroma: miękkość”.

![Kształty wipe](docs/ksztalty_wipe.jpg)

### Korekcja wejścia

Jasność, kontrast, nasycenie, gamma i odcień obrazu wejściowego (plik, kamera, YouTube, generator),
zanim trafi do miksera. Klucze liczą się już na skorygowanym obrazie. Dwuklik na suwaku przywraca
wartość domyślną: neutralną dla wszystkiego oprócz jasności, która domyślnie wynosi 0,207 (neutralna to 0).
Domyślny feedback to 0,947.

### Film: skrecz, prędkość, sceny

Dla pliku wideo i YouTube:

- **Pozycja (skrecz):** suwak, który podąża za filmem. Ruszony ręką albo z MIDI CC przewija film.
  Z pliku przewijanie jest płynne. YouTube przy każdym skoku dociąga dane, więc skrecz jest szarpany.
- **Prędkość:** od 0.125× do 4× (YouTube: 0.25×–2×). Środek suwaka to 1×.
- **8 scen:** każda pamięta klip, miejsce startu i prędkość.
  - Kliknięcie pustej sceny zapisuje aktualne miejsce. Kliknięcie pełnej skacze do niej i odtwarza.
  - Nadpisanie: Shift+klik albo przycisk „✎ Zapisz do sceny”, potem scena. Prawy klik czyści scenę.
  - Pady MIDI: nuty 36–43 (C1–G1) to od razu sceny 1–8. Kropką ● przy scenie przypiszesz inną nutę albo CC.
  - Sceny są wspólne dla całej listy klipów: scena z innego klipu przełącza na niego.
- Kropką ● możesz też przypisać nutę lub CC do: play/pauza, wyczyść pętlę, freeze, zapis sceny, nagrywanie.

![CRT i sceny](docs/crt_i_sceny.jpg)

### YouTube

Przeglądarka nie pozwala stronie czytać pikseli z odtwarzacza YouTube, więc obraz idzie przez
przechwycenie tej karty:

1. Wklej link i kliknij **Załaduj**.
2. Kliknij **Przechwyć YouTube…** i w oknie Chrome wybierz **tę kartę**.
3. Strona wycina z karty sam odtwarzacz i wpuszcza go do pętli.

Działa tylko w Chrome na komputerze i tylko ze strony https (GitHub Pages), nie z pliku otwartego
dwuklikiem ani z claude.ai. Niektóre filmy mają wyłączone osadzanie i nie zagrają. Przechwytywanie
dodaje 1–3 klatki opóźnienia.

Do grania na żywo lepiej pobrać film i wczytać go jako plik. Wtedy skrecz i sceny działają natychmiast:

```bash
yt-dlp -f "bv*[height<=720]" -o "film.%(ext)s" "LINK"
```

### Wyjście na drugi monitor (HDMI)

**🖥 Wyjście na 2. monitor** (albo klawisz `O`) otwiera osobne okno z samym obrazem. Panel i podgląd zostają
w głównym oknie.

1. Podłącz monitor albo projektor przez HDMI jako **rozszerzony** pulpit, nie lustrzany.
2. Kliknij przycisk. Chrome może zapytać o dostęp do zarządzania oknami. Po zgodzie sam przesunie okno
   na drugi ekran, a bez zgody przeciągnij je ręcznie.
3. Kliknij dwa razy w okno wyjścia: pełny ekran na tamtym monitorze. `Esc` wychodzi z pełnego ekranu.
4. Ponowne kliknięcie przycisku (albo `O`) zamyka okno.

Obraz liczony jest w rozdzielczości okna wyjścia, więc scanlines CRT pasują do pikseli projektora.
Proporcje ustawiasz tak samo jak wcześniej, a „rozciągnij na cały ekran” bierze proporcje drugiego monitora.
Jeśli przeglądarka zablokuje okno, zezwól tej stronie na wyskakujące okna.

**Control layout** (przycisk obok) zmniejsza podgląd do miniatury w rogu i pokazuje wszystkie zakładki
w kolumnach, bez przewijania w bok. Pod miniaturą są dwie strony: **1** (Mikser, Klipy, Modulacja, CRT)
i **2** (Figury). Jeśli na mniejszym ekranie strona 1 się nie mieści, Modulacja, CRT, a potem Klipy
przechodzą same na stronę 2; napisy na przyciskach stron pokazują, co gdzie jest. Podgląd zostaje na obu.
Podpowiedzi są wtedy schowane. Ponowne kliknięcie wraca do zwykłego widoku, a ustawienie zapamiętuje się
w przeglądarce.

### Grabber / kamera

**Kamera / grabber…** pokazuje na liście wejść wszystkie urządzenia wideo. Grabber USB (HDMI→USB,
EasyCAP z kompozytu, Cam Link itd.) działa w przeglądarce jak kamera: po zgodzie na dostęp do kamery
pojawia się z nazwą na liście „Wejście”. Strona prosi o 720×576 i 50 kl/s, a grabber daje najbliższy tryb,
jaki ma. Działa tylko ze strony https (GitHub Pages) albo z localhost. Z claude.ai kamera jest zablokowana.

### Nagrywanie

**● Nagrywaj** (albo klawisz `N`) zapisuje wyjście do pliku: MP4 (H.264) w Chrome, WebM w innych
przeglądarkach. Nagrywa to, co widać, w rozdzielczości obrazu na ekranie, razem z efektem CRT, bez dźwięku.
Po zatrzymaniu plik pobiera się sam, a link zostaje też pod przyciskiem. W trakcie nagrywania nie da się
zmienić proporcji.

### Monitor CRT

Emulacja kineskopu: rozmycie jak w PAL, scanlines (około 288 linii, jak półobraz PAL), siatka RGB maski,
wypukłość ekranu, poświata luminoforu i winieta. Włączasz suwakiem „CRT wł/wył” albo klawiszem `C`.
CRT działa tylko na tym, co widzisz i nagrywasz. Nie wraca do pętli feedbacku.

- **Grubość linii** (0,5–4) skaluje rozstaw scanlines. Na ekranie 1920 i większym ustaw 2–3.
- **Przerwa między liniami** (0–1) określa, jak ciemna i ostra jest szczelina między liniami.
- **Wypukłość scanlines** (0–1,5): jak mocno linie wyginają się razem z wypukłością kineskopu.
  0 = proste linie, 1 = dokładnie po krzywiźnie ekranu, powyżej 1 mocniej.
- **Typ maski**: Trinitron (aperture grille, pionowe paski RGB), shadow mask (kropki w trójkach jak
  w zwykłym telewizorze i monitorze komputerowym), slot mask (paski z przerwami, typowe telewizory),
  PVM/BVM (gęsta kratka monitora studyjnego). **Skok maski** (1–4 px) to szerokość jednego paska
  luminoforu: na 1080p dobre jest 1–2, na 4K 2–3. Siłę ustawia „Siatka maski”.
- **Ustawienia monitora**: jasność, kontrast, saturacja i wyostrzenie po rozmyciu PAL.
  Działają też przy wyłączonym CRT.

### Sceny całego obrazu i morph

Sekcja „Sceny (cały obraz)” to 8 presetów wszystkich suwaków (bez pozycji i prędkości filmu i maski).
Klik w puste pole zapisuje, w pełne przywołuje, `Shift`+klik nadpisuje, prawy klik czyści.
**Morph [s]** to czas płynnego przejścia. Przełączniki (tryb, kształt wipe, CRT itd.) zmieniają się od razu,
a reszta suwaków przechodzi płynnie. Ruszenie suwaka w trakcie przejścia przerywa morph tylko dla niego.
Pady MIDI: nuty 60–67.

### Wejście miksera (zapisywane w scenach)

**Wejście miksera** to parametr w sekcji Mikser (lista na górze i suwak „Wejście miksera”, z MIDI learn):
**figury**, **klip / YouTube**, **grabber / kamera** albo **czarne**. Zapisuje się w scenach całego obrazu,
więc scena 1 może mieć figury, scena 2 klip, a scena 3 grabber. Master odpala wejście ze sceny całości.

- Klip gra w tle niezależnie od wejścia, więc scena klipu z mastera ustawia klip i moment bez przełączania wejścia.
- Klik w klip, scenę klipu albo YouTube ręcznie przełącza wejście na klip.
- Klik w scenę figur przełącza wejście na figury, chyba że jakaś figura jest wipe. Z mastera nie przełącza.
- Grabber ma osobny odtwarzacz niż klipy, więc przełączanie klip ↔ grabber jest natychmiastowe.
  Po pierwszej zgodzie na kamerę scena z grabberem otwiera go sama. Przy kilku urządzeniach obok przycisku
  pojawia się lista do wyboru.

### Perspektywa kamery (geometria pętli)

W grupie Geometria: **Pochylenie kamery** (góra–dół), **Skręt kamery** (lewo–prawo) i **Ogniskowa**.
Działa jak kamera ustawiona krzywo do monitora w pętli: każde okrążenie dokłada ten sam kąt, więc obraz
ucieka w głąb jak tunel. Wartości są w stopniach na klatkę, suwak jest bardzo dokładny przy zerze
(dwuklik = 0). Mała ogniskowa to szeroki kąt i mocna perspektywa, duża to prawie płasko.

### Reaction-diffusion (wzór Turinga) w pętli

Przy wysokim feedbacku, wzmocnieniu > 1 i mocnym peakingu pętla sama tworzy wzór reaction-diffusion:
rozmycie działa jak dyfuzja, a peaking jak reakcja, która wzmacnia różnice. Skala wzoru zależy od promienia
tych filtrów. Domyślnie peaking działa na sąsiednich pikselach i tylko poziomo, więc wzór jest drobny,
gęsty i ułożony w poziome prążki.

- **Rozmycie w pętli [px]** (Tor analogowy, 0–12): rozmycie 2D przed peakingiem. Im większe, tym grubsze
  i rzadsze plamy i komórki, a wzór przestaje być poziomy. 0 = dawne zachowanie (dwuklik na suwaku).
  Od 0 do 2 px efekt przechodzi płynnie od zwykłego peakingu, więc małe wartości nie zmieniają nagle obrazu.

- **Peaking: otoczenie (× rozmycie)**: promień, z którym peaking porównuje punkt (1,3–4 × rozmycie).
  Mniejsze daje ostrzejsze, gęstsze komórki, większe szersze odstępy między nimi.

Przykład: feedback 0,97, peaking 1,2, wzmocnienie Y 1,15, lift −0,03, szum 0,03, rozmycie 2,5–9 px.

Sceny całości i projekty zapisane przed dodaniem nowych suwaków (rozmycie, kamera, glitche, negatyw, szum koloru)
ustawiają te brakujące suwaki na wartości domyślne, więc wyglądają tak samo jak wtedy, gdy były zapisane.

### Szum analogowy

W grupie Tor analogowy: **Szum** ma teraz zakres do 0,4 (wcześniej 0,05). Powyżej ok. 0,1 szybko przechodzi
w gęsty „śnieg”. **Szum koloru** dodaje losowy kolor (szum chrominancji). **Szum: długość ziarna [px]**
rozciąga ziarno wzdłuż linii (1 = drobne ziarno, większe = poziome kreski jak w słabym sygnale analogowym).
Szum jest w pętli, więc przy wysokim feedbacku się nawarstwia.

### Negatyw analogowy

W grupie Tor analogowy: **Negatyw (analogowy)** działa płynnie, jak wzmacniacz odwracający.
Przy 0 jest pozytyw, przy 0,5 obraz gaśnie do szarości, przy 1 jest pełny negatyw. W pętli odwrócenie
powtarza się co okrążenie: przy wysokim feedbacku obraz miga pozytyw/negatyw co klatkę, a czarne tło
ustala się na szarości (w trybie mix przy feedbacku 0,5 na ok. 1/3 jasności). **Negatyw: tylko jasność**
odwraca samą luminancję i zostawia kolory (zwykły negatyw odwraca też chrominancję, więc kolory przechodzą
w dopełniające). Cyfrowy „Nega” z toru VIDEO1 zostaje bez zmian (przełącznik, po kwantyzacji).

### Kamera i monitor w pętli (feedback optyczny)

Zakładka **Kamera**. Przełącznik **Kamera i monitor w pętli** wstawia do pętli drugą emulację CRT i kamerę,
która go filmuje: obraz z pętli → monitor w pętli → obiektyw → przetwornik (z pamięcią) → z powrotem do miksera.
Kadr kamery (skala, obrót, pochylenie, skręt, ogniskowa) ustawiasz w Geometrii, tak jak dotąd.

**Monitor w pętli**: scanlines (288 linii), maska RGB, wypukłość, poświata, jasność i kontrast. Ustawienia są
niezależne od CRT podglądu w zakładce CRT. Kamera łapie scanlines i maskę, więc przy zoomie i obrocie
powstaje mora jak przy filmowaniu prawdziwego monitora. Średnia jasność jest wyrównana, żeby pętla nie gasła.

**Kamera w pętli**:
- **Przetwornik**:
  - **CCD**: ostry obraz, jasne punkty dają pionową smugę przez cały kadr (**Smuga pionowa (CCD)**).
  - **CMOS**: ostry obraz, przesuwający się pas migotania, bo kamera nie jest zsynchronizowana z monitorem
    (**Rolling shutter (CMOS)**), i stały szum kolumn.
  - **Newvicon** (lampa): miękki obraz, mocna bezwładność, ruch zostawia smugi, a jasne punkty ogony komet.
  - **Saticon** (lampa): jak Newvicon, ale kolory gasną w różnym tempie (czerwony ciągnie się najdłużej),
    więc smugi są kolorowe.
- **Lag / smużenie (lampa)**: bezwładność lampy, większa w cieniach. W CCD i CMOS działa tylko śladowo.
- **Pamięć / wypalenie (lampa)**: długa pamięć: dawny jasny obraz prześwituje jeszcze długo po zmianie kadru.
- **Ostrość**, **Przysłona / wzmocnienie**, **Balans bieli**, **Winieta**, **Dystorsja obiektywu**
  (beczka/poduszka), **Szum przetwornika** (lampy szumią mocniej w cieniach).

„⟲ Reset kamery” przywraca wartości domyślne; „Wyczyść pętlę” czyści też pamięć przetwornika.
Wszystko da się modulować i zapisuje się w scenach całego obrazu.

### Zakładka Glitch

Wszystkie zakłócenia są w osobnej zakładce **Glitch** (w Control layout też jako osobna sekcja), z przyciskiem
**⟲ Reset glitchy**. Grupy: Circuit bending (enhancer), Sygnał CVBS, Oscylator, Wejście bez synchro,
Bufor cyfrowy i synchro.

### Circuit bending (enhancer)

Grupa naśladuje zbendowane enhancery kompozytowe (Vivanco, Archer, Hama, Vidicraft Detailer).
Zjawiska zależą od jasności obrazu i działają linia po linii, w pętli feedbacku się nawarstwiają.

**Kierunek bendingu**: w prawo (jak prawdziwy raster), w lewo, w górę, w dół albo losowo. Przy „losowo”
suwak **Kierunek losowy: tempo** ustawia, jak często kierunek się zmienia (0,1–20 razy na sekundę, domyślnie ok. 0,6). Obraca ciągnięcie i zrywanie linii, ringing, smugi i ghosting. Osobny **Kierunek zakłóceń** (z własnym tempem)
w grupie bufora obraca pasy synchro, drżenie, rozciąganie, mieszanie adresów i pasy koloru.

- **Jasność ciągnie linie** (−1…1): jasne fragmenty linii przesuwają jej dalszą część w poziomie,
  więc obraz faluje za jasnymi obiektami. Ujemna wartość ciągnie w drugą stronę.
- **Jasność zrywa synchro**: gdy linia przekroczy próg jasności, reszta linii traci synchronizację,
  zawija się i drga (jak enhancer, który „wchodzi” w sygnał synchro).
- **Ringing (zebra krawędzi)** i **Ringing: okres [px]**: krawędzie powtarzają się w gasnącą zebrę
  z czerwono-niebieskim obrzeżem. Drobne zmiany są pomijane (jak „core” w Vidicrafcie), żeby czerń nie dzwoniła.
- **Smugi (w kierunku)**: jasne obiekty ciągną za sobą smugę w kierunku linii.
- **Zawijanie jasności**: jasność przechodzi w pasy konturowe (wavefolding). Czerń zostaje czarna.
- **Jasność → tęcza**: jasność steruje fazą koloru, więc wypełnienia i przejścia dostają tęczowe pasy.

### Sygnał CVBS (bending)

- **Clipping (przester)**: wzmocnienie ponad zakres, przepalone światła, przesterowany kolor.
- **Odcięcie niskich (HPF)**: duże jednolite plamy gasną, zostają zmiany jasności i kontury.
- **Cross-color (luma→kolor)**: drobne detale jasności dekoder bierze za kolor, więc pojawia się tęczowa mora
  (także na czarno-białym obrazie; mocniej z peakingiem).
- **Błąd burstu (kolor)**: pływa odcień, pulsuje nasycenie, kolor co jakiś czas gaśnie.
- **Hanover bars (PAL)**: błąd fazy różny w liniach parzystych i nieparzystych.
- **Echo linii** i **opóźnienie [linie]**: sprzężenie przez linię opóźniającą, kopia obrazu przesunięta o N linii
  (ujemna wartość odwraca kopię).
- **Ghosting (odbicie)** i **odstęp [px]**: odbicie od niedopasowanej impedancji, kopia przesunięta w prawo
  (ujemna wartość = negatywowe odbicie).
- **Magistrala danych** i **Bit magistrali**: bit D0–D7 każdego kanału jest odwrócony, wymuszony na 0 albo na 1
  (posteryzacja, fałszywe kolory, odwrócone fragmenty skali tonalnej).

### Oscylator (wstrzyknięcie sygnału)

Generator dodany do toru wideo, jak generator funkcyjny wpięty w enhancer. Faza liczona jest od czasu
piksela w rastrze PAL (64 µs na linię), więc częstotliwość zamienia się w geometrię:
0,1–10 Hz pulsowanie, ok. 50 Hz wolne poziome pasy (przydźwięk), setki Hz wiele pasów, ok. 15,6 kHz
pasy pionowe i ukośne (dudnienie z częstotliwością linii), setki kHz drobne prążki, MHz-y gęsta struktura.
**Kształt**: sinus, kwadrat, piła, szum S&H. **Dokąd**: jasność, kolor (faza chromy) albo synchro H (linie falują).
Częstotliwość jest w skali logarytmicznej 0,1 Hz – 5 MHz i daje się modulować LFO.

### Wejście bez synchro

Wejście (klip, grabber, figury) zachowuje się jak źródło niezsynchronizowane z mikserem:
**Przewijanie V wejścia** (obraz jedzie w pionie z czarną belką wygaszania), **Ukos H wejścia** (rozjechanie na ukos)
i **Dirty mix**: pętla i wejście są zsumowane zamiast miksowane, a ich podnośne koloru dudnią w poziomych pasach.

### Bufor cyfrowy i synchro

- **Bufor: mieszanie adresów**: w pasach linii bity adresu pamięci są zamienione albo przesunięte,
  więc obraz rozpada się na przetasowane bloki (jak zbendowany bufor AVE3 albo MX-1).
- **Bufor: zamrożone bloki**: część bloków nie jest zapisywana i stoi, reszta obrazu płynie.
- **Utrata synchr. H**: pasy linii przesuwają się, zawijają i rwą na ukos.
- **Drżenie linii**: każda linia lekko drga w poziomie co klatkę.
- **Skok / roll V**: cała ramka czasem podskakuje w pionie.
- **Rozciąganie (S&H)**: obraz w pasach rozciąga się w bloki albo jedna kolumna ciągnie się do końca linii.
- **Pasy koloru**: linie w pasach dostają losowy, mocny kolor.
- **Szum w polach (titler)**: obszar o określonej jasności wypełnia się srebrnym szumem pikseli
  (jak zbendowany generator napisów); zakres jasności zmienia się z tempem zakłóceń.
- **Tempo zakłóceń**: jak często zmienia się układ pasów i bloków (2–30 razy na sekundę).

Wszystko da się modulować LFO albo audio. Przy wysokim feedbacku zacznij od małych wartości.

### Skórki

Domyślna skórka to **nowoczesna**. Wybrana skórka zapamiętuje się w przeglądarce, więc każdy ma swoją i po odświeżeniu strony zostaje. Lista **Skórka** pod przyciskiem Control layout zmienia wygląd panelu (w zwykłym widoku i w Control layout).
Wybór zapamiętuje przeglądarka.

- **klasyczna**: dotychczasowy wygląd.
- **rack studyjny**: grafit, bursztynowe wartości jak wyświetlacze LED, suwaki jak fadery.
- **fosfor / OSD**: zielony monitor, czcionka o stałej szerokości, paski z bloków jak menu ekranowe miksera z lat 80.
- **nowoczesna**: ciemne karty, każda zakładka ma swój kolor (mikser niebieski, glitch różowy, kamera turkusowa, mod fioletowy, makro żółty).
- **Panasonic beż**: beżowy panel jak obudowa WJ-MX10, wartości w zielonkawych okienkach jak wyświetlacz LCD, przyciski jak klawisze.
- **świnki morskie 🐹**: pastelowa i kolorowa jak dla dzieci, świnki zamiast gałek suwaków (w prawej połowie suwaka świnka patrzy w prawo), przy nagłówkach i we wzorze tła,
  tęczowe wypełnienie suwaków, kolorowe zaokrąglone przyciski.

### Wpisywanie wartości z klawiatury

Kliknij liczbę po prawej stronie suwaka, wpisz wartość (przecinek albo kropka) i naciśnij **Enter**. Esc albo klik obok
anuluje. Wartość spoza zakresu zostaje przycięta do zakresu suwaka. Prędkości filmu i maski wpisujesz jako mnożnik (np. 1,5),
tempo kierunku losowego w zmianach na sekundę.

### Cofanie (Ctrl+Z)

**Ctrl+Z** (na Macu Cmd+Z) cofa zmiany suwaków i figur, **Ctrl+Shift+Z** albo **Ctrl+Y** ponawia. To samo robią
przyciski ↶ ↷ obok Freeze. Krokiem jest zmiana, po której przez pół sekundy nic się nie ruszało: całe przeciągnięcie
suwaka, przywołanie sceny, reset sekcji albo losowanie to jeden krok. Historia ma 100 kroków. Nie obejmuje pozycji
i prędkości filmu ani maski, a modulacja (LFO, audio) nie zapisuje się w historii, bo nie przesuwa suwaków.
Inne skróty z Ctrl/Cmd zostają przeglądarce, np. Ctrl+R odświeża stronę zamiast czyścić pętlę.

### Sceny glitchy

W zakładce Glitch jest 8 scen, które pamiętają tylko suwaki glitchy (feedback, kolory i reszta miksera zostają bez zmian).
Klik w pusty slot zapisuje, klik w zapisany przywołuje z czasem morfingu, Shift+klik nadpisuje, prawy klik czyści.
Na przycisku widać liczbę aktywnych efektów. Sceny działają z **sync z masterem**, MIDI learn (●) i domyślnymi padami
na nutach 84–91. Zapisują się w przeglądarce i w pliku projektu.

### Morph i transform scen

Sceny całości, glitchy i modulacji mają każda własny **Morph [s]**: przywołanie sceny przechodzi płynnie przez ten czas.
W scenach modulacji pasujące źródła (ten sam typ na tej samej pozycji) zmieniają płynnie tempo, pasmo i amount celów,
a reszta wygasa albo narasta.

**Transform** to ręczny morph do sceny-celu. **Cel transformu** wybierasz suwakiem (scena 1–8, „brak”) albo
**Alt+klikiem** na scenie (pomarańczowa przerywana ramka). Suwak **Transform** 0…1 przesuwa od bieżącej sceny
(zielone tło) do celu. Przykład: przywołana scena 1, cel 6, Transform 0,5 = połowa drogi z 1 do 6. Po przywołaniu
innej sceny Transform działa od niej. Bez przywołanej sceny punktem wyjścia jest stan z chwili ruszenia suwaka.
Transform da się sterować z MIDI, z LFO/audio (cel modulacji) i z makr.
Zapis sceny w trakcie transformu zapisuje stan pośredni, który widać na ekranie. Nowa scena staje się bieżącą,
a suwak Transform wraca na 0, więc obraz nie skacze. Dalsze ruszanie suwakiem prowadzi od zapisanego stanu do celu.

### Makra (zakładka Makro)

Na start są 2 makra; **+ Dodaj makro** dodaje kolejne (do 16), **✕** usuwa makro, a **wyczyść** usuwa tylko jego cele.
Numery makr są stałe, więc przypisania MIDI nie przeskakują po usunięciu innego makra. Każde makro to suwak 0…1 (z MIDI learn ● jak każdy suwak), który ustawia swoje cele, każdy w zakresie **od–do**.
Wąski zakres daje 128 kroków MIDI na krótkim odcinku, np. feedback 0,90–0,95, więc sterowanie jest precyzyjne.
Jedno makro może też ruszać kilkoma parametrami naraz, każdym w innym kierunku. Zakres idzie w skali suwaka,
więc parametry logarytmiczne zmieniają się równo.

- **Learn** zapamiętuje dwa „zdjęcia” suwaków i robi z nich makro. Przykład: feedback 0,90 i wzmocnienie 1,03 to obraz
  spokojny, a chcesz, żeby makro doprowadzało do mocnego efektu. Klikasz ● Learn (zapamiętany stan spokojny). Przestawiasz
  feedback na 0,95 i wzmocnienie na 1,20. Klikasz ■ Learn. Makro ma teraz dwa cele: feedback 0,90→0,95 i wzmocnienie
  1,03→1,20. Makro na 0 = stan spokojny, na 1 = mocny efekt, w połowie = pół drogi. Suwaki, których nie ruszałeś,
  do makra nie trafiają.
- **+ parametr** dodaje cel ręcznie, a od/do wpisujesz w polach liczbowych. × usuwa cel.
- Makra przesuwają suwaki (widać to i działa z cofaniem). Same makra nie zapisują się w scenach, ale ich
  ustawienia zapisują się w przeglądarce i w projekcie. Makra można też modulować LFO/audio.

### Losowanie glitchy

**🎲 Losuj glitche** (zakładka Glitch, klawisz `X`, z kropką MIDI learn) zeruje glitche i włącza 2–4 losowe
efekty w umiarkowanych ilościach, z losowymi kierunkami i tempem. W komunikacie widać, co zostało wylosowane.
„⟲ Reset glitchy” też ma kropkę MIDI learn.

### Precyzyjne suwaki

- **Ctrl** (albo Alt / Cmd) + przeciąganie: suwak rusza się 10× wolniej, **Shift** + przeciąganie: 50× wolniej.
  Przeciąganie jest wtedy względne, suwak nie skacze pod kursor.
- **Kółko myszy** nad suwakiem: w Control layout zawsze, w zwykłym widoku z Ctrl/Alt/Shift (bez nich kółko przewija panel).
  Krok to 1/200 zakresu, z Ctrl 10× mniejszy, z Shift 50× mniejszy.
- Działa na wszystkich suwakach: miksera, glitchy, CRT, figur i modulacji.

### Resetowanie

- **⟲ reset** w nagłówku każdej sekcji (Mikser, Korekcja wejścia, Tor analogowy, Geometria, Cyfrowy VIDEO1, Circuit bending, Zakłócenia)
  przywraca wartości domyślne tej sekcji.
- **⟲ Reset miksera** (zakładka Mikser, obok „Wyczyść pętlę”) zeruje wszystkie te sekcje naraz.
- **⟲ Reset CRT i monitora** w zakładce CRT.
- Reset nie zmienia wejścia miksera, filmu, maski ani modulacji. Pętlę czyści osobno „Wyczyść pętlę”.

### Tekst jako figura

W figurze wybierz kształt **tekst**. Pojawia się pole tekstu i krój pisma (bezszeryfowy, szeryfowy,
maszynowy, Impact, Courier). Znak `|` to nowa linia. Rozmiar, kolor, ruch, obrót, kąt, kontur,
„w obrazie” i „wipe” działają jak przy innych figurach, więc tekst może być też kształtem wipe.
Losowanie figur tekstu nie dodaje.

### Obrót i kąt figury

- **Obrót [°/s]**: suwak jest bardzo dokładny koło zera, a przy samym środku przyskakuje do 0.
  Dwuklik = 0, figura zatrzymuje się w tym kącie, w jakim jest.
- **Kąt [°]**: ustawia figurę dokładnie pod tym kątem; jeśli się obraca, obraca się od niego.
- **0°** w nagłówku figury: obrót 0 i kąt 0 (wyprostowana).
- Kliknięcie w liczbę obok suwaka pozwala wpisać dokładną wartość (Enter zatwierdza, Esc anuluje).
  Dwuklik na Środku X/Y, Tempie, Pulsie i Zmianie koloru też przywraca wartość wyjściową.

### Figury jako wipe

Każda figura w zakładce Figury ma dwa przełączniki:

- **w obrazie**: figura jest widoczna na wejściu, gdy wejście = figury.
- **wipe**: figura tworzy kształt wipe. Kształt wipe ustawia się wtedy na „figury”, a tryb na wipe.
  W figurze widać wejście, poza nią pętlę.
  - „Wipe (pozycja)” to próg.
  - „Miękkość krawędzi” rozmywa brzeg.
  - „Odwróć wipe” zamienia strony.

Można włączyć jeden albo oba, czyli figura tylko jako wipe, tylko w obrazie albo jedno i drugie.
Figury-wipe ruszają się także wtedy, gdy wejściem jest klip albo grabber, więc można np. wyciąć
klip w ruchomą gwiazdę na tle pętli.

### Zakładki panelu

- **Mikser**: wejście, master, sceny całego obrazu, nagrywanie i wszystkie parametry pętli.
- **Klipy**: lista klipów wideo, YouTube, transport i sceny klipów, lista masek wipe i sceny masek.
- **Figury**: edytor figur generatora i ich sceny.
- **Mod**: źródła modulacji (LFO, audio) i sceny modulacji.
- **CRT**: emulacja kineskopu i ustawienia monitora.

### Modulacja (LFO i audio)

Zakładka **Mod**. **+ LFO** albo **+ Audio** dodaje źródło, każde może mieć kilka celów.

- **LFO**: kształt (sinus, trójkąt, piła, kwadrat, losowy S&H, losowy płynny), tempo 0,01–20 Hz,
  faza i tryb jednobiegunowy (0…1) albo dwubiegunowy (−1…1).
- **Audio** (peak follower): najpierw **🎤 Włącz wejście audio** i wybór urządzenia (mikrofon albo
  interfejs audio). Pasmo wybierasz suwakami **Pasmo od / do [Hz]** (np. 40–150 Hz to stopa).
  **Próg [dB]**: niżej nic nie wchodzi (np. −20 dB = tylko szczyty powyżej −20 dB),
  **Zakres [dB]**: ile ponad progiem daje pełną modulację. **Atak** i **zanik** wygładzają obwiednię.
  Miernik pokazuje poziom.
- **Cele**: dowolny ciągły parametr pętli, maski albo CRT z listy, z **ilością** od −1 do +1
  (ułamek pełnego zakresu suwaka, ujemna odwraca kierunek). Modulacja dodaje się do pozycji suwaka,
  nie zmienia zapisanej wartości. Modulowane wiersze są podświetlone w panelu.
  Na liście są też **figury**: rozmiar, środek X/Y, ruch, tempo, obrót, kąt, puls, jasność i odcień
  każdej figury (cel trzyma numer figury, więc po zmianie zestawu działa na figurę o tym numerze).
- **Sceny modulacji 1–8** jak inne banki (pusty zapisuje, pełny wczytuje, Shift nadpisuje, prawy klik czyści),
  z **sync z masterem**. Pady MIDI: nuty 76–83. Źródła i sceny modulacji zapisują się w projekcie.

### Przewijanie o klatki

Pod Play / pauza są przyciski **◀ 30, ◀ 10, ◀ 1, 1 ▶, 10 ▶, 30 ▶**: skok o 1, 10 albo 30 klatek w tył lub w przód.
Z klawiatury: **← →** to 1 klatka, z **Shift** 10, z **Alt** 30. Działa w pauzie (krok po klatce) i w trakcie odtwarzania.
Liczba klatek na sekundę jest mierzona z odtwarzania klipu i widać ją obok przycisków. Zanim się zmierzy, przyjmowane jest 25.

### Pętla klipu (IN / OUT) z przenikaniem

Pod suwakami pozycji i prędkości w zakładce Klipy:

- **[ IN** ustawia początek pętli na aktualnym miejscu klipu.
- **OUT ]** ustawia koniec pętli i od razu ją włącza.
- **pętla IN–OUT** włącza i wyłącza pętlę. **✕** usuwa punkty.
- **przenikanie** (0–3 s): końcówka pętli płynnie przechodzi w jej początek, a nie skacze.
  Działa dla plików. YouTube zapętla się bez przenikania.

Punkty zapamiętują się osobno dla każdego klipu i wchodzą do pliku projektu. IN, OUT i włącznik pętli
mają kropki MIDI learn. Skrecz i sceny działają dalej normalnie: skok daleko za OUT nie jest zawijany.

### Listy klipów i masek, sceny

W zakładce **Klipy** dodajesz naraz kilka plików wideo (K1, K2…) i kilka masek, obrazów albo wideo (M1, M2…).
Klik na pozycji odpala klip albo włącza maskę w trybie wipe, a × usuwa ją z listy.
Nad transportem klipu i pod listą masek są małe podglądy: surowe wejście (bez efektów pętli) i aktualna maska.
Widać je w zakładce Klipy i w Control layout. Rysują się tylko wtedy, gdy są na ekranie, i kopiują gotową klatkę,
więc praktycznie nie obciążają komputera.

Scena klipu pamięta **który klip**, moment i prędkość. Odpalenie sceny z innego klipu przełącza klip i skacze
w zapisane miejsce. Tak samo scena maski pamięta plik maski, a dla wideo także moment i prędkość.
Sceny zapamiętują się w przeglądarce, ale same pliki nie: po odświeżeniu strony dodaj je ponownie.
Klip rozpoznawany jest po nazwie i rozmiarze, więc sceny znowu zadziałają.
Pady MIDI: sceny klipów 36–43, sceny masek 52–59.

### Master 1–8

Master niczego nie zapisuje. Przycisk **M*n*** odpala pole *n* we wszystkich zestawach, które mają zaznaczone
**sync z masterem**: sceny filmu, figury, sceny maski, sceny całego obrazu. Na przykład przy sync dla filmu
i sceny całości M1 odpala scenę filmu 1 i scenę 1 (z morphem). Pady MIDI: nuty 68–75.

Domyślna mapa nut: 36–43 film, 44–51 figury, 52–59 maska, 60–67 sceny całości, 68–75 master, 76–83 modulacja.

### Preset i projekt w pliku

Sekcja **Preset i projekt (plik)** w zakładce Mikser:

- **Preset → plik**: same suwaki, w pliku `.json`.
- **Projekt → plik**: wszystko naraz:
  - suwaki
  - sceny klipów, masek, figur i całego obrazu
  - figury generatora i zestawy figur
  - sync z masterem
  - kolor klucza
  - mapa MIDI
- **Wczytaj z pliku…**: przyjmuje i preset, i projekt. Jeśli w projekcie jest mapa MIDI, strona zapyta, czy ją też wczytać.
- **Szybki zapis / Szybkie wczytanie**: jeden zapis suwaków w przeglądarce, bez pliku.

Same pliki wideo i masek nie są w projekcie, bo przeglądarka nie może sama otworzyć pliku z dysku.
Projekt zapamiętuje jednak **listy klipów i masek** (nazwy i kolejność). Po wczytaniu brakujące pozycje są na
listach szare, z dopiskiem „brak pliku”, z tymi samymi numerami K1, K2…, M1, M2… Dodaj pliki (można zaznaczyć
wszystkie naraz, w dowolnej kolejności), a wskoczą na swoje miejsca. Sceny i pętle od razu działają.
Plik rozpoznawany jest po nazwie i rozmiarze. Listy pamiętają się też w przeglądarce, więc po odświeżeniu
strony jest tak samo.

### Mapa MIDI (zapis, plik .json)

Sekcja **Mapa MIDI** na dole zakładki Mikser. Mapa to wszystkie przypisania: która nuta albo CC odpala
którą scenę lub przycisk i która gałka (CC) rusza którym suwakiem.

- Bieżąca mapa zapisuje się sama w przeglądarce.
- **Zapisz / Wczytaj / Usuń**: kilka nazwanych map, np. osobno dla każdego kontrolera.
- **Eksport do pliku / Import z pliku**: mapa jako `.json`, do przeniesienia na inny komputer albo do wysłania komuś.
- **Wyczyść mapę** usuwa przypisania. Domyślne nuty 36–83 dalej działają dla nut, które nie są przypisane.
- „Pokaż aktualną mapę” wyświetla listę przypisań.

Plik można też napisać ręcznie:

```json
{
  "name": "Mój kontroler",
  "controls": [
    { "param": "fb",   "cc": 7 },
    { "param": "wipe", "cc": 1, "ch": 2 }
  ],
  "buttons": [
    { "action": "master0", "note": "C2" },
    { "action": "scene3",  "note": 40, "ch": 10 },
    { "action": "rec",     "cc": 64 }
  ]
}
```

- `ch` to kanał 1–16. Bez `ch` wpis działa na każdym kanale.
- `note` to numer (36) albo nazwa (`"C1"`, `"F#2"`; C1 = 36).
- CC jako przycisk odpala akcję, gdy wartość przekroczy 64.
- `param` to klucz suwaka. Najłatwiej je poznać, eksportując mapę: każdy wpis ma też pole `label`,
  które przy imporcie jest pomijane.
- `action`:
  - `scene0`–`scene7`: sceny klipów
  - `fig0`–`fig7`: sceny figur
  - `mask0`–`mask7`: sceny masek
  - `pre0`–`pre7`: sceny całego obrazu
  - `master0`–`master7`: master
  - pozostałe: `play`, `clear`, `freeze`, `rec`, `arm`, `mplay`, `crt`, `wipe`, `gen`, `presNext`

**MIDI CC:** kliknij kropkę ● przy suwaku, a potem rusz gałką w kontrolerze. Kropka zmieni kolor
na zielony. Przypisania zapamiętują się w przeglądarce. Web MIDI działa w Chrome i Edge, ale nie w Safari.

Zmiana przypisania: kliknij zieloną kropkę jeszcze raz. Zacznie migać na pomarańczowo, a wtedy naciśnij
nową nutę albo rusz gałką, a stare przypisanie zostanie zastąpione. Ponowny klik albo `Esc` anuluje.
**Prawy klik na kropce** usuwa przypisanie. Pod zakładkami widać, co się właśnie przypisało.

**Proporcje** (lista pod przyciskami albo klawisz `A`): 4:3 z czarnymi pasami, 16:9 rozciągnięte
(tak jak wysyła VLC), 4:3 przycięte do 16:9, 5:4 (piksele 1:1), rozciągnij na cały ekran.
Obraz liczony jest zawsze w 720×576 (PAL), zmienia się tylko sposób wyświetlania.
Na zewnętrznym monitorze: przeciągnij okno na monitor, ustaw proporcje, potem `F`.

**Skróty:** `Spacja` play/pauza, `1`–`8` sceny (`Shift` = zapis), `N` nagrywanie, `C` CRT, `P` pipeta, `G` losuj figury, `W` losuj wipe, `Z` następny zestaw figur, `F` pełny ekran,
`A` proporcje, `R` wyczyść pętlę, `S` freeze, `H` ukryj panel.

Działa też jako plik otwarty lokalnie (dwuklik na `index.html`), bez serwera. Wyjątek: YouTube.

> Model nie jest jeszcze skalibrowany do konkretnego egzemplarza miksera. Parametry pętli
> (przesunięcie w pikselach i obrót koloru na obieg) można zmierzyć narzędziem z punktu 2.

## 2. Plansze testowe i analiza z grabbera (`tools/mixer_lab.py`)

Tor testowy: generator (np. Raspberry Pi z wyjściem kompozytowym PAL albo konwerter HDMI→CVBS)
→ SOURCE 1 / SOURCE 2 → mikser → PROGRAM OUT → grabber CVBS/S-Video → analiza.

```bash
pip install numpy pillow
```

```bash
python3 tools/mixer_lab.py patterns plansze/      # plansze A, B i paski 75%
```

```bash
python3 tools/mixer_lab.py analyze klatka.png     # efekt, % miksu, kształt/pozycja wipe, mosaic, nr klatki
```

```bash
python3 tools/mixer_lab.py bars klatka.png        # błąd kolorów na paskach
```

```bash
python3 tools/mixer_lab.py selftest wyniki/       # emulator efektów -> analizator
```

Plansze A i B mają różne tło, więc z luminancji każdego piksela wychodzi udział źródła A.
Pasek z 12-bitowym licznikiem klatek służy do pomiaru opóźnienia miksera.
`selftest` przechodzi wszystkie przypadki (mix, wipe h/v/box/circle, mosaic, paski po torze PAL).
Na prawdziwym sprzęcie pewnie trzeba będzie dostroić obszar analizy (`SAFE`) pod overscan grabbera.

![Klatki z emulatora efektów](docs/mixer_lab_podglad.jpg)

## 3. Sterowanie WJ-MX10 przez MIDI (`midi_bridge_mx10/`)

Firmware MX10 jest w masce ROM dwóch 4-bitowych mikrokontrolerów Panasonica
(MN1554CCD1 steruje systemem, MN15542 obsługuje klawiaturę). Nie da się go zmienić,
więc przyciski „wciskamy” elektrycznie, równolegle do prawdziwych.

- Matryca klawiszy: 5 kolumn (P20–P23, P30) × 8 wierszy (P00–P13) = 40 przycisków.
  Mapowanie nut 36–75 jest w szkicu.
- Szkic używa MT8816 (pozwala wcisnąć kilka przycisków naraz). Tańszy wariant to 2× 74HC4051
  z połączonymi wspólnymi pinami: jeden wybiera kolumnę, drugi wiersz (jeden przycisk naraz).
- Dźwignia WIPE/MIX i joystick: cyfrowy potencjometr MCP4251 w miejsce oryginalnego
  potencjometru (sam dopasowuje się do napięcia), z przełącznikiem ręka/MIDI.
- Płytka: Arduino Pro Micro 5 V (natywne USB-MIDI, biblioteka MIDIUSB). Żeby uniknąć brumu
  od pętli masy, lepiej podać MIDI przez DIN z transoptorem 6N138.

> **Nietestowane na sprzęcie.** Przed podłączeniem zmierz napięcia na matrycy i potencjometrach.
> W środku miksera jest zasilacz sieciowy, więc pracuj przy wyjętej wtyczce.

## WJ-MX30: notatki

- RS-232C (DB9) na tylnym panelu. Instrukcja serwisowa (str. 9, punkt 96) mówi tylko
  „Ask your Panasonic Dealer for communication software”. Protokół nie jest opisany.
- Mikrokontroler IC60 `YWH7532F0MX1`: 80 pinów, 10 wejść analogowych (suwaki, joystick), UART na porcie 9.
  Układ pinów pasuje do rodziny Hitachi H8/500 (H8/532), ale to hipoteza do sprawdzenia po nadruku.
  Jeśli to wersja OTP, firmware da się odczytać programatorem i z niego wyciągnąć protokół RS-232.
- IC61 `MC145407` to tylko konwerter poziomów RS-232.

## Źródła

Instrukcje serwisowe WJ-MX10 i WJ-MX30 (skany z freeservicemanuals.info). Nie są dołączone do repo.
