/*
 * MIDI -> Panasonic WJ-MX10  (szkic, NIETESTOWANY NA SPRZECIE)
 *
 * Zasada: nie ruszamy firmware. "Wciskamy" przyciski elektrycznie, rownolegle
 * do prawdziwych, przez analogowa macierz krzyzowa MT8816 (8x16).
 * Matryca klawiszy z instrukcji serwisowej MX10, str. 18 (KEY SCAN MATRIX,
 * mikrokontroler klawiatury MN15542 na plycie Switch Board):
 *    wyjscia skanujace (kolumny): P20 P21 P22 P23 P30   -> MT8816 X0..X4
 *    wejscia (wiersze):           P00 P01 P02 P03 P10 P11 P12 P13 -> MT8816 Y0..Y7
 * Zamkniecie przelacznika Xc-Yr = wcisniecie klawisza (c,r).
 *
 * Dzwignia WIPE/MIX i joystick to potencjometry -> zamiast suwaka podajemy
 * napiecie z DAC MCP4822 (przelaczane CD4053: oryginal / MIDI).
 * NAJPIERW zmierz multimetrem zakres napiec na suwakach (0..5 V?), zanim
 * podlaczysz DAC.
 *
 * Plytka: Arduino Pro Micro / Leonardo (natywny USB-MIDI, biblioteka MIDIUSB).
 */
#include <MIDIUSB.h>
#include <SPI.h>

// ---- MT8816
const uint8_t PIN_AX[4] = {2, 3, 4, 5};
const uint8_t PIN_AY[3] = {6, 7, 8};
const uint8_t PIN_DATA = 9, PIN_STROBE = 10, PIN_RESET = A0;
// ---- MCP4822 (CS) i przelacznik CD4053 (oryginalne potencjometry / DAC)
const uint8_t PIN_DAC_CS = A1, PIN_POT_SEL = A2;

const uint16_t PRESS_MS = 90;   // dluzej niz jeden pelny cykl skanowania klawiatury

// Nuta MIDI -> (kolumna, wiersz). Kolejnosc jak w tabeli z instrukcji.
// kolumna: 0=P20 1=P21 2=P22 3=P23 4=P30 ; wiersz: 0=P00..3=P03 4=P10..7=P13
struct Key { uint8_t note, col, row; const char *name; };
const Key KEYS[] = {
  {36,0,0,"FAON audio fade"},   {37,0,1,"FCC color fade"},   {38,0,2,"FCW white fade"},
  {39,0,3,"FCB black fade"},    {40,0,4,"OUT V1"},           {41,0,5,"OUT V2"},
  {42,0,6,"OUT EFFECT"},        {43,0,7,"EXT CAM superimp."},
  {44,1,0,"A: VIDEO1"},         {45,1,1,"A: VIDEO2"},        {46,1,2,"A: BACK COLOR"},
  {47,1,3,"B: VIDEO1"},         {48,1,4,"B: VIDEO2"},        {49,1,5,"B: BACK COLOR"},
  {50,1,6,"VIDEO FADE"},        {51,1,7,"TITLE FADE"},
  {52,2,0,"WIPE 1"}, {53,2,1,"WIPE 2"}, {54,2,2,"WIPE 3"}, {55,2,3,"WIPE 4"},
  {56,2,4,"WIPE 5"}, {57,2,5,"WIPE 6"}, {58,2,6,"WIPE ON"}, {59,2,7,"MIX ON"},
  {60,3,0,"SI VIDEO1"},         {61,3,1,"SI VIDEO2"},        {62,3,2,"SUPERIMPOSE ON"},
  {63,3,3,"SI REVERSE"},        {64,3,4,"SI BACK COLOR"},    {65,3,5,"SI WHITE"},
  {66,3,6,"TITLE EFFECT"},      {67,3,7,"PAINT"},
  {68,4,0,"INPUT NORMAL"},      {69,4,1,"INPUT REVERSE"},    {70,4,2,"INPUT MASTER1"},
  {71,4,3,"INPUT MASTER2"},     {72,4,4,"FRAME SYNC"},       {73,4,5,"FREEZE"},
  {74,4,6,"STROBE"},            {75,4,7,"MOSAIC"},
};

// CC: 1 = dzwignia WIPE/MIX, 16 = joystick X, 17 = joystick Y, 64 = przejecie (>=64 DAC)
void mt8816(uint8_t x, uint8_t y, bool on) {
  for (uint8_t i = 0; i < 4; i++) digitalWrite(PIN_AX[i], (x >> i) & 1);
  for (uint8_t i = 0; i < 3; i++) digitalWrite(PIN_AY[i], (y >> i) & 1);
  digitalWrite(PIN_DATA, on);
  digitalWrite(PIN_STROBE, HIGH); delayMicroseconds(2); digitalWrite(PIN_STROBE, LOW);
}

void dac(uint8_t ch, uint16_t v12) {           // MCP4822, gain x2 -> 0..4.095 V
  uint16_t w = (ch ? 0x8000 : 0) | 0x1000 | (v12 & 0x0FFF);
  digitalWrite(PIN_DAC_CS, LOW); SPI.transfer16(w); digitalWrite(PIN_DAC_CS, HIGH);
}

struct Pending { int8_t idx; uint32_t until; } pending[4] = {{-1,0},{-1,0},{-1,0},{-1,0}};

void press(int idx) {
  for (auto &p : pending) if (p.idx < 0) {
    mt8816(KEYS[idx].col, KEYS[idx].row, true);
    p.idx = idx; p.until = millis() + PRESS_MS; return;
  }
}

void setup() {
  for (uint8_t p : PIN_AX) pinMode(p, OUTPUT);
  for (uint8_t p : PIN_AY) pinMode(p, OUTPUT);
  pinMode(PIN_DATA, OUTPUT); pinMode(PIN_STROBE, OUTPUT); pinMode(PIN_RESET, OUTPUT);
  pinMode(PIN_DAC_CS, OUTPUT); pinMode(PIN_POT_SEL, OUTPUT);
  digitalWrite(PIN_DAC_CS, HIGH); digitalWrite(PIN_POT_SEL, LOW);   // start: oryginalne potencjometry
  digitalWrite(PIN_RESET, HIGH); delay(1); digitalWrite(PIN_RESET, LOW); // wszystkie przelaczniki otwarte
  SPI.begin();
}

void loop() {
  midiEventPacket_t ev = MidiUSB.read();
  uint8_t type = ev.header & 0x0F;
  if (type == 0x09 && ev.byte3 > 0) {                       // Note On
    for (unsigned i = 0; i < sizeof(KEYS)/sizeof(KEYS[0]); i++)
      if (KEYS[i].note == ev.byte2) press(i);
  } else if (type == 0x0B) {                                 // Control Change
    uint16_t v = (uint16_t)ev.byte3 * 4095 / 127;
    if (ev.byte2 == 1)  dac(0, v);
    if (ev.byte2 == 16) dac(1, v);       // drugi MCP4822 dla Y - dopisz drugi CS
    if (ev.byte2 == 64) digitalWrite(PIN_POT_SEL, ev.byte3 >= 64);
  }
  for (auto &p : pending)
    if (p.idx >= 0 && (int32_t)(millis() - p.until) >= 0) {
      mt8816(KEYS[p.idx].col, KEYS[p.idx].row, false); p.idx = -1;
    }
}
