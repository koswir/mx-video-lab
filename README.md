# mx-video-lab

Narzędzia do pracy z analogowymi mikserami wideo **Panasonic WJ-MX10** i **WJ-MX30** (PAL, lata 90.):
emulator analogowego feedbacku, plansze testowe z analizą obrazu z grabbera
oraz szkic sterowania MX10 przez MIDI.

## 1. Emulator feedbacku (`index.html`)

**Uruchom:** https://koswir.github.io/mx-video-lab/ (w Chrome)

Symuluje pętlę **PROGRAM OUT → SOURCE**: każda klatka wraca na wejście i przechodzi przez to,
co w prawdziwym mikserze zmienia obraz w każdym obiegu.

![Podgląd: domyślny, spirala, luma key, paint + mosaic](docs/podglad_presety.jpg)

| Grupa | Parametry |
|---|---|
| Mikser | feedback (dźwignia), tryb mix / luma key / wipe koło, key level LOWER/UPPER, joystick X/Y |
| Tor analogowy | wzmocnienie Y, lift, nasycenie, obrót fazy koloru na klatkę, peaking, opóźnienie chromy, szum |
| Geometria | przesunięcie H/V (timing synchronizacji), skala, obrót (feedback kamerą) |
| Cyfrowy VIDEO 1 (MX10) | Y 512 i chroma 128 próbek na linię (według instrukcji serwisowej), kwantyzacja 8 bit, paint 1–8 bit, mosaic, nega, opóźnienie 1–4 klatek, strobe |

**Czułość suwaków:** geometria (przesunięcie, skala, obrót) i faza koloru mają nieliniowe suwaki.
Koło środka zmiany są bardzo drobne, a duże wartości są dopiero na końcach. Pętla działa raz na klatkę
ekranu (50–60 razy na sekundę), więc nawet skala 1.002 szybko narasta. Dwuklik na suwaku przywraca
wartość domyślną. MIDI CC rusza suwakiem, więc ma tę samą krzywą.

**Wejście:** wbudowany generator, kamera albo grabber (przycisk „Kamera / grabber…”) albo plik wideo.

**MIDI CC:** kliknij kropkę ● przy suwaku, a potem rusz gałką w kontrolerze. Kropka zmieni kolor
na zielony. Przypisania zapamiętują się w przeglądarce. Web MIDI działa w Chrome i Edge, ale nie w Safari.

**Proporcje** (lista pod przyciskami albo klawisz `A`): 4:3 z czarnymi pasami, 16:9 rozciągnięte
(tak jak wysyła VLC), 4:3 przycięte do 16:9, 5:4 (piksele 1:1), rozciągnij na cały ekran.
Obraz liczony jest zawsze w 720×576 (PAL), zmienia się tylko sposób wyświetlania.
Na zewnętrznym monitorze: przeciągnij okno na monitor, ustaw proporcje, potem `F`.

**Skróty:** `F` pełny ekran, `A` proporcje, `R` wyczyść pętlę, `S` freeze, `H` ukryj panel.

Działa też jako plik otwarty lokalnie (dwuklik na `index.html`), bez serwera.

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
