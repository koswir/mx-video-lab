#!/usr/bin/env python3
"""
mixer_lab.py - laboratorium testowe dla miksera wideo (Panasonic WJ-MX10 / WJ-MX30)

Trzy elementy:
  1. PLANSZE  - generator plansz testowych dla SOURCE 1 (A) i SOURCE 2 (B),
                z zakodowanym licznikiem klatek (pomiar opoznienia).
  2. EMULATOR - programowy model efektow miksera (mix, wipe, mosaic, paint,
                negatyw, still) + "zepsucie" toru PAL (rozmyty chroma, szum).
  3. ANALIZA  - z klatki zlapanej grabberem odtwarza co mikser zrobil:
                wspolczynnik miksu, ksztalt i pozycje wipe, mosaic,
                bledy kolorow na paskach, numer klatki (latencja).

Uzycie:
  python3 mixer_lab.py patterns OUTDIR          # zapis plansz PNG
  python3 mixer_lab.py analyze CAPTURE.png      # analiza klatki z grabbera
  python3 mixer_lab.py bars CAPTURE.png         # pomiar paskow kolorow
  python3 mixer_lab.py selftest OUTDIR          # emulator -> analizator, sprawdzenie

Wymaga: numpy, Pillow.
"""
import sys, os, json
import numpy as np
from PIL import Image

W, H = 720, 576          # PAL 576i, tak jak widzi to grabber
LUMA_A, LUMA_B = 0.20, 0.80   # tlo plansz A i B (rozne, zeby dalo sie liczyc alfa)
CNT_BITS = 12                 # licznik klatek: 12 bitow -> 4096 klatek
CNT_Y0, CNT_Y1 = 40, 72       # pasek z licznikiem (wewnatrz obszaru bezpiecznego)
CNT_X0, CNT_X1 = 72, 648
SAFE = (72, 90, 648, 520)     # obszar analizy alfa (bez licznika i overscanu)

# 75% paski EBU (R,G,B) 0..1
BARS = [(.75,.75,.75),(.75,.75,0),(0,.75,.75),(0,.75,0),(.75,0,.75),(.75,0,0),(0,0,.75),(0,0,0)]
BAR_NAMES = ["bialy","zolty","cyjan","zielony","magenta","czerwony","niebieski","czarny"]


# --------------------------------------------------------------------------- plansze
def counter_band(img, n):
    """Wpisuje n jako 12 bialych/czarnych blokow (MSB po lewej)."""
    bw = (CNT_X1 - CNT_X0) // CNT_BITS
    for i in range(CNT_BITS):
        bit = (n >> (CNT_BITS - 1 - i)) & 1
        img[CNT_Y0:CNT_Y1, CNT_X0 + i*bw:CNT_X0 + (i+1)*bw] = 1.0 if bit else 0.0
    return img

def pattern(src, frame=0):
    """Plansza zrodla 'A' lub 'B': jednolite tlo o znanej jasnosci + licznik
    klatek + male znaczniki w rogach (do sprawdzenia geometrii/overscanu)."""
    v = LUMA_A if src == "A" else LUMA_B
    img = np.full((H, W, 3), v, np.float32)
    counter_band(img, frame)
    for (x, y) in [(36, 36), (W-60, 36), (36, H-60), (W-60, H-60)]:
        img[y:y+24, x:x+24] = 1.0 - v
    return img

def bars_pattern():
    img = np.zeros((H, W, 3), np.float32)
    bw = W // 8
    for i, c in enumerate(BARS):
        img[:, i*bw:(i+1)*bw] = c
    return img

def save(img, path):
    Image.fromarray((np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)).save(path)

def load(path):
    im = Image.open(path).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.BILINEAR)
    return np.asarray(im, np.float32) / 255.0


# --------------------------------------------------------------------------- emulator
def luma(img):
    return img[..., 0]*.299 + img[..., 1]*.587 + img[..., 2]*.114

def wipe_mask(shape, pos, cx=.5, cy=.5, soft=0.0):
    """Maska wipe 0..1 (1 = obraz A). pos 0..1 to polozenie dzwigni.
    Ksztalty jak w MX10: 'h','v','box','circle' (z pozycjonowaniem joystickiem)."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    x, y = xx / W, yy / H
    if shape == "h":        d = x - pos
    elif shape == "v":      d = y - pos
    elif shape == "box":    d = np.maximum(abs(x-cx), abs(y-cy)*H/W) - pos*.75
    elif shape == "circle": d = np.hypot(x-cx, (y-cy)*H/W) - pos*.9
    else: raise ValueError(shape)
    if soft <= 0:
        return (d > 0).astype(np.float32)
    return np.clip(d / soft + .5, 0, 1)

def mosaic(img, block):
    h, w = H // block * block, W // block * block
    out = img.copy()
    sub = img[:h, :w].reshape(h//block, block, w//block, block, 3).mean((1, 3))
    out[:h, :w] = np.repeat(np.repeat(sub, block, 0), block, 1)
    return out

def paint(img, levels):
    return np.round(img * (levels-1)) / (levels-1)

def pal_path(img, rng, noise=0.01):
    """Przyblizenie toru analogowego: rozmycie chrominancji (~1.3 MHz),
    lekkie rozmycie luminancji, szum."""
    y = luma(img)[..., None]
    c = img - y
    k = np.ones(9, np.float32) / 9
    c = np.apply_along_axis(lambda r: np.convolve(r, k, "same"), 1, c)
    y = np.apply_along_axis(lambda r: np.convolve(r, [.25, .5, .25], "same"), 1, y)
    return np.clip(y + c + rng.normal(0, noise, img.shape), 0, 1).astype(np.float32)

def mixer(A, B, fx, rng):
    """Model jednej klatki miksera. fx: dict efektu."""
    t = fx["type"]
    if t == "mix":
        out = fx["alpha"] * A + (1 - fx["alpha"]) * B
    elif t == "wipe":
        m = wipe_mask(fx["shape"], fx["pos"], fx.get("cx", .5), fx.get("cy", .5), fx.get("soft", 0))[..., None]
        out = m * A + (1 - m) * B
    elif t == "mosaic":
        out = mosaic(A, fx["block"])
    elif t == "paint":
        out = paint(A, fx["levels"])
    elif t == "nega":
        out = 1 - A
    else:
        raise ValueError(t)
    return pal_path(out, rng)


# --------------------------------------------------------------------------- analiza
def read_counter(img):
    y = luma(img)
    bw = (CNT_X1 - CNT_X0) // CNT_BITS
    n, conf = 0, 1.0
    for i in range(CNT_BITS):
        cell = y[CNT_Y0+6:CNT_Y1-6, CNT_X0 + i*bw + 6:CNT_X0 + (i+1)*bw - 6].mean()
        n = (n << 1) | int(cell > .5)
        conf = min(conf, abs(cell - .5) * 2)
    return n, conf

def alpha_map(img):
    """alfa = udzial zrodla A w pikselu (z luminancji)."""
    return np.clip((luma(img) - LUMA_B) / (LUMA_A - LUMA_B), -0.2, 1.2)

def fit_wipe(a):
    """Dopasowuje ksztalt i pozycje wipe do binarnej mapy alfa (metoda IoU)."""
    x0, y0, x1, y1 = SAFE
    target = a[y0:y1, x0:x1] > .5
    best = (0, None, None)
    for shape in ("h", "v", "box", "circle"):
        for pos in np.linspace(0, 1, 101):
            m = wipe_mask(shape, pos)[y0:y1, x0:x1] > .5
            for cand in (m, ~m):
                inter = (cand & target).sum(); uni = (cand | target).sum()
                iou = inter / uni if uni else 1.0
                if iou > best[0]:
                    best = (iou, shape, float(pos))
    return best

def blockiness(img):
    """Wykrywa mosaic: szuka okresu, na ktorym skacze gradient poziomy."""
    g = np.abs(np.diff(luma(img), axis=1)).mean(0)
    scores = {}
    for b in range(4, 33):
        edges = g[b-1::b].mean(); rest = np.delete(g, np.s_[b-1::b]).mean() + 1e-6
        scores[b] = edges / rest
    top = max(scores.values())
    # wielokrotnosci prawdziwego bloku tez "pasuja" - bierzemy najmniejszy okres
    b = min(k for k, v in scores.items() if v > .5 * top)
    return scores[b], b

def analyze(img):
    x0, y0, x1, y1 = SAFE
    a = alpha_map(img)[y0:y1, x0:x1]
    cnt, conf = read_counter(img)
    r = {"licznik_klatek": cnt if conf > .3 else None, "pewnosc_licznika": round(float(conf), 2)}
    mean, std = float(a.mean()), float(a.std())
    frac_a = float((a > .9).mean()); frac_b = float((a < .1).mean())
    ratio, blk = blockiness(img)
    if ratio > 3:
        r.update(efekt="mosaic", blok_px=blk)
    elif std < .06:
        if mean > .93:   r.update(efekt="czyste A (SOURCE 1)")
        elif mean < .07: r.update(efekt="czyste B (SOURCE 2)")
        else:            r.update(efekt="mix", alfa_A=round(mean, 3))
    elif frac_a + frac_b > .9:
        iou, shape, pos = fit_wipe(alpha_map(img))
        r.update(efekt="wipe", ksztalt=shape, pozycja=round(pos, 3), dopasowanie_IoU=round(iou, 3),
                 udzial_A=round(frac_a, 3))
    else:
        r.update(efekt="nieznany / miekki wipe", alfa_srednia=round(mean, 3), alfa_odch=round(std, 3))
    return r

def measure_bars(img):
    bw = W // 8; out = []
    for i, (ref, name) in enumerate(zip(BARS, BAR_NAMES)):
        m = img[150:450, i*bw+12:(i+1)*bw-12].reshape(-1, 3).mean(0)
        err = float(np.abs(m - ref).max())
        out.append({"pasek": name, "zmierzone_RGB": [round(float(v), 3) for v in m],
                    "wzorzec_RGB": list(ref), "max_blad": round(err, 3), "OK": err < .06})
    return out


# --------------------------------------------------------------------------- selftest
def selftest(outdir):
    os.makedirs(outdir, exist_ok=True)
    rng = np.random.default_rng(1)
    cases = [
        {"type": "mix", "alpha": 1.0}, {"type": "mix", "alpha": 0.0},
        {"type": "mix", "alpha": .35}, {"type": "mix", "alpha": .7},
        {"type": "wipe", "shape": "h", "pos": .3}, {"type": "wipe", "shape": "v", "pos": .62},
        {"type": "wipe", "shape": "circle", "pos": .25}, {"type": "wipe", "shape": "box", "pos": .4},
        {"type": "mosaic", "block": 16},
    ]
    ok_all = True
    for i, fx in enumerate(cases):
        frame = 100 + i
        A, B = pattern("A", frame), pattern("B", frame)
        if fx["type"] == "mosaic":       # mosaic na zrodle z trescia
            yy, xx = np.mgrid[0:H, 0:W]
            A = np.stack([(xx % 97) / 97, (yy % 61) / 61, ((xx + yy) % 41) / 41], -1).astype(np.float32)
        out = mixer(A, B, fx, rng)
        save(out, f"{outdir}/sim_{i:02d}_{fx['type']}.png")
        res = analyze(out)
        if fx["type"] == "mix":
            a = fx["alpha"]
            ok = (abs(res.get("alfa_A", a) - a) < .03 and res["efekt"] in
                  ("mix", "czyste A (SOURCE 1)", "czyste B (SOURCE 2)"))
        elif fx["type"] == "wipe":
            ok = res["efekt"] == "wipe" and res["ksztalt"] == fx["shape"] and abs(res["pozycja"] - fx["pos"]) < .03
        else:
            ok = res["efekt"] == "mosaic" and res["blok_px"] == fx["block"]
        if fx["type"] != "mosaic":
            ok = ok and res["licznik_klatek"] == frame
        ok_all &= ok
        print(("OK  " if ok else "BLAD"), json.dumps(fx), "->", json.dumps(res, ensure_ascii=False))
    bars = pal_path(bars_pattern(), rng)
    save(bars, f"{outdir}/sim_bars.png")
    bad = [b["pasek"] for b in measure_bars(bars) if not b["OK"]]
    print(("OK  " if not bad else "BLAD"), "paski kolorow po torze PAL", bad or "")
    print("\nWYNIK:", "wszystko zgodne" if ok_all and not bad else "sa rozbieznosci")
    return ok_all and not bad


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    cmd, arg = sys.argv[1], sys.argv[2]
    if cmd == "patterns":
        os.makedirs(arg, exist_ok=True)
        save(pattern("A"), f"{arg}/source1_A.png"); save(pattern("B"), f"{arg}/source2_B.png")
        save(bars_pattern(), f"{arg}/bars_75.png")
        print("zapisano plansze w", arg)
    elif cmd == "analyze":
        print(json.dumps(analyze(load(arg)), ensure_ascii=False, indent=2))
    elif cmd == "bars":
        print(json.dumps(measure_bars(load(arg)), ensure_ascii=False, indent=2))
    elif cmd == "selftest":
        sys.exit(0 if selftest(arg) else 2)
    else:
        print(__doc__); sys.exit(1)

if __name__ == "__main__":
    main()
