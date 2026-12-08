"""Komik sosyal medya katmanları (parodi uygulama adları, gerçek logo yok).
Her öğe: dict(type=..., t0=başlangıç sn (sahneye göre), dur=..., ...). draw(ctx, items, t)
Tipler:
  tweet  : user, handle, text, likes        -> "Cıvıldak" kartı
  notif  : app, text                         -> üstten kayan bildirim
  comment: user, text                        -> alttan yükselen yorum balonu (canlı yayın gibi)
  trend  : items[list]                       -> "Gündem" listesi
  chat   : name, msgs[list of (who,text)]    -> aile grubu sohbeti
  likes  : n0, n1                            -> büyüyen kalp sayacı
"""
import math
import cairo
from render_scale import clamp, ease, back_out, text, rrect, stroke_fill, wrap, FONT

W, H = 1080, 1920
APPS = {"tr": dict(tweet="Cıvıldak", notif_ig="Anlıgram", chat="AİLE GRUBU", trend="GÜNDEM", news="SON DAKİKA"),
        "en": dict(tweet="Chirpr", notif_ig="Instaglam", chat="FAMILY GROUP", trend="TRENDING", news="BREAKING")}
APP_COL = {"Cıvıldak": (0.12, 0.62, 0.95), "Chirpr": (0.12, 0.62, 0.95), "Anlıgram": (0.85, 0.25, 0.55), "Instaglam": (0.85, 0.25, 0.55),
           "TıkTık": (0.1, 0.1, 0.12), "TickTock": (0.1, 0.1, 0.12), "Komşu": (0.3, 0.7, 0.35), "Neighbor": (0.3, 0.7, 0.35)}

def _font(ctx, size):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)

def _shadow_card(ctx, x, y, w, h, r=28, fill=(1, 1, 1), a=1.0):
    rrect(ctx, x + 6, y + 10, w, h, r); ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.fill()
    rrect(ctx, x, y, w, h, r); ctx.set_source_rgba(*fill, a); ctx.fill()

def _avatar(ctx, cx, cy, r, seed, a):
    cols = [(0.95, 0.55, 0.2), (0.3, 0.6, 0.95), (0.55, 0.8, 0.35), (0.9, 0.35, 0.5), (0.6, 0.45, 0.85)]
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*cols[seed % len(cols)], a); ctx.fill()
    ctx.arc(cx, cy - r * 0.2, r * 0.38, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.fill()
    ctx.arc(cx, cy + r * 0.75, r * 0.62, math.pi, 2 * math.pi); ctx.fill()

def tweet(ctx, it, lt, lang):
    a = clamp(lt / 0.25) * clamp((it["dur"] - lt) / 0.3)
    if a <= 0:
        return
    sc = back_out(clamp(lt / 0.35))
    y0 = it.get("y", 380)
    _font(ctx, 40)
    lines = wrap(ctx, it["text"], 40, 800)
    h = 240 + 52 * len(lines)
    ctx.save(); ctx.translate(W / 2, y0 + h / 2); ctx.rotate(it.get("rot", -0.02)); ctx.scale(sc, sc); ctx.translate(-W / 2, -(y0 + h / 2))
    _shadow_card(ctx, 90, y0, W - 180, h, 30, a=a)
    _avatar(ctx, 160, y0 + 70, 38, len(it["user"]), a)
    text(ctx, it["user"], 215, y0 + 64, 36, fill=(0.1, 0.1, 0.12), stroke=None, align="left", alpha=a)
    text(ctx, it.get("handle", "@" + it["user"].lower().replace(" ", "")) + " · " + it.get("ago", "1dk" if lang == "tr" else "1m"),
         215, y0 + 106, 28, fill=(0.45, 0.47, 0.52), stroke=None, align="left", alpha=a)
    app = APPS[lang]["tweet"]
    text(ctx, app, W - 120, y0 + 64, 28, fill=APP_COL[app], stroke=None, align="right", alpha=a)
    for k, ln in enumerate(lines):
        text(ctx, ln, 130, y0 + 170 + k * 52, 40, fill=(0.08, 0.08, 0.1), stroke=None, align="left", alpha=a)
    n = int(it.get("likes", 1000) * clamp(lt / max(0.5, it["dur"] * 0.8)) ** 0.5)
    lk = f"{n:,}".replace(",", "." if lang == "tr" else ",")
    ctx.save(); ctx.translate(140, y0 + h - 42); ctx.scale(1.0, 1.0)
    _heart(ctx, 0, 0, 16, (0.95, 0.2, 0.35), a); ctx.restore()
    text(ctx, lk, 170, y0 + h - 28, 32, fill=(0.95, 0.2, 0.35), stroke=None, align="left", alpha=a)
    text(ctx, ("↻ " if False else "") + f"{int(n * 0.21):,}".replace(",", "." if lang == "tr" else ",") + (" yeniden paylaşım" if lang == "tr" else " reposts"),
         420, y0 + h - 28, 30, fill=(0.35, 0.6, 0.4), stroke=None, align="left", alpha=a)
    ctx.restore()

def _heart(ctx, x, y, r, col, a):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, r * 0.9)
    ctx.curve_to(-r * 1.6, -r * 0.2, -r * 0.6, -r * 1.4, 0, -r * 0.5)
    ctx.curve_to(r * 0.6, -r * 1.4, r * 1.6, -r * 0.2, 0, r * 0.9)
    ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill(); ctx.restore()

def notif(ctx, it, lt, lang):
    din = ease(clamp(lt / 0.35)); dout = ease(clamp((lt - it["dur"] + 0.35) / 0.35))
    y = -170 + 470 * din - 470 * dout + it.get("dy", 0)
    if dout >= 1:
        return
    _shadow_card(ctx, 60, y, W - 120, 150, 34, fill=(0.97, 0.97, 0.98))
    app = it["app"]
    rrect(ctx, 90, y + 30, 62, 62, 16); ctx.set_source_rgb(*APP_COL.get(app, (0.4, 0.4, 0.45))); ctx.fill()
    text(ctx, app[0], 121, y + 76, 40, stroke=None)
    text(ctx, app.upper(), 175, y + 52, 26, fill=(0.45, 0.45, 0.5), stroke=None, align="left")
    text(ctx, "şimdi" if lang == "tr" else "now", W - 100, y + 52, 26, fill=(0.45, 0.45, 0.5), stroke=None, align="right")
    _font(ctx, 36)
    s = it["text"]; size = 36
    while ctx.text_extents(s).x_advance > 820 and size > 24:
        size -= 1; _font(ctx, size)
    text(ctx, s, 175, y + 104, size, fill=(0.08, 0.08, 0.1), stroke=None, align="left")

def comment(ctx, it, lt, lang):
    """Canlı yayın yorumları: alttan yukarı akan baloncuklar."""
    msgs = it["msgs"]
    gap = it.get("gap", 0.9)
    for k, (user, msg) in enumerate(msgs):
        lk = lt - k * gap
        if lk < 0:
            continue
        a = clamp(lk / 0.25) * clamp((it["dur"] - lt) / 0.3) * clamp(1 - (lk - 4.2) / 0.6)
        if a <= 0:
            continue
        y = it.get("base", 1240) - (len([1 for j in range(len(msgs)) if lt - j * gap >= 0]) - 1 - k) * 92 - 30 * (1 - ease(clamp(lk / 0.3)))
        if y < 700:
            continue
        _font(ctx, 34); tw = ctx.text_extents(user + "  " + msg).x_advance
        rrect(ctx, 50, y - 50, min(W - 100, tw + 120), 74, 37); ctx.set_source_rgba(0, 0, 0, 0.55 * a); ctx.fill()
        _avatar(ctx, 90, y - 13, 24, len(user), a)
        text(ctx, user, 128, y, 30, fill=(1, 0.84, 0.3), stroke=None, align="left", alpha=a)
        _font(ctx, 30); uw = ctx.text_extents(user + "  ").x_advance
        text(ctx, msg, 128 + uw, y, 32, fill=(1, 1, 1), stroke=None, align="left", alpha=a)

def trend(ctx, it, lt, lang):
    a = clamp(lt / 0.3) * clamp((it["dur"] - lt) / 0.3)
    if a <= 0:
        return
    items = it["items"]
    h = 150 + 92 * len(items)
    x0 = 120 + 300 * (1 - ease(clamp(lt / 0.35)))
    Y0 = it.get("y", 360)
    _shadow_card(ctx, x0, Y0, W - 240, h, 30, fill=(0.08, 0.09, 0.12), a=a)
    text(ctx, APPS[lang]["trend"], x0 + 40, Y0 + 80, 40, fill=(1, 1, 1), stroke=None, align="left", alpha=a)
    text(ctx, ("Türkiye" if lang == "tr" else "United States"), W - 160, Y0 + 80, 28, fill=(0.6, 0.6, 0.65), stroke=None, align="right", alpha=a)
    for k, s in enumerate(items):
        ak = a * clamp((lt - 0.3 - k * 0.35) / 0.25)
        y = Y0 + 170 + k * 92
        text(ctx, f"{k + 1}", x0 + 50, y, 34, fill=(0.55, 0.55, 0.6), stroke=None, align="left", alpha=ak)
        text(ctx, s, x0 + 100, y, 40, fill=(0.4, 0.75, 1.0) if s.startswith("#") else (1, 1, 1), stroke=None, align="left", alpha=ak)
        if k == 0:
            text(ctx, "🔥" if False else ("YÜKSELİŞTE" if lang == "tr" else "RISING"), W - 160, y, 24, fill=(1, 0.5, 0.3), stroke=None, align="right", alpha=ak)

def chat(ctx, it, lt, lang):
    a = clamp(lt / 0.3) * clamp((it["dur"] - lt) / 0.3)
    if a <= 0:
        return
    msgs = it["msgs"]; gap = it.get("gap", 1.0)
    shown = [m for k, m in enumerate(msgs) if lt - 0.3 - k * gap >= 0][-4:]
    w = it.get("w", W - 180)
    x0, y0 = (W - w - 40 if it.get("side") == "right" else 90), it.get("y", 330)
    bw = w - 60
    _font(ctx, 32)
    blocks = []
    for who, msg in shown:
        lines = wrap(ctx, msg, 32, bw - 50)
        blocks.append((who, lines, 58 + 42 * len(lines)))
    hh = 130 + sum(b[2] + 14 for b in blocks)
    _shadow_card(ctx, x0, y0, w, hh, 30, fill=(0.93, 0.9, 0.84), a=a)
    rrect(ctx, x0, y0, w, 96, 30); ctx.set_source_rgba(0.1, 0.5, 0.42, a); ctx.fill()
    ctx.rectangle(x0, y0 + 60, w, 36); ctx.fill()
    text(ctx, it.get("name", APPS[lang]["chat"]), x0 + 34, y0 + 62, 34, fill=(1, 1, 1), stroke=None, align="left", alpha=a)
    y = y0 + 116
    for who, lines, bh in blocks:
        rrect(ctx, x0 + 24, y, bw, bh, 20); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
        text(ctx, who, x0 + 46, y + 34, 25, fill=(0.85, 0.35, 0.3), stroke=None, align="left", alpha=a)
        for k, ln in enumerate(lines):
            text(ctx, ln, x0 + 46, y + 74 + k * 42, 32, fill=(0.1, 0.1, 0.1), stroke=None, align="left", alpha=a)
        y += bh + 14

def likes(ctx, it, lt, lang):
    a = clamp(lt / 0.3) * clamp((it["dur"] - lt) / 0.3)
    if a <= 0:
        return
    p = ease(clamp(lt / max(0.5, it["dur"] - 0.6)))
    n = int(it["n0"] + (it["n1"] - it["n0"]) * p)
    s = f"{n:,}".replace(",", "." if lang == "tr" else ",")
    x, y = W - 200, it.get("y", 1180)
    rrect(ctx, x - 130, y - 70, 300, 110, 55); ctx.set_source_rgba(0, 0, 0, 0.55 * a); ctx.fill()
    pulse = 1 + 0.15 * abs(math.sin(lt * 9))
    ctx.save(); ctx.translate(x - 80, y - 14); ctx.scale(pulse, pulse); _heart(ctx, 0, 0, 22, (1, 0.25, 0.4), a); ctx.restore()
    text(ctx, s, x + 20, y + 2, 44 if len(s) < 8 else 44 * 8 / len(s), fill=(1, 1, 1), stroke=None, alpha=a)
    for k in range(5):            # uçan kalpler
        ph = (lt * 0.8 + k / 5) % 1
        _heart(ctx, x - 60 + math.sin(ph * 7 + k) * 40, y - 80 - ph * 360, 14 + 6 * (k % 2), (1, 0.3 + 0.1 * k, 0.45), a * (1 - ph))

def news(ctx, it, lt, lang):
    a = clamp(lt / 0.25) * clamp((it["dur"] - lt) / 0.3)
    if a <= 0:
        return
    y = 1250
    ctx.rectangle(0, y, W, 90); ctx.set_source_rgba(0.85, 0.08, 0.1, 0.95 * a); ctx.fill()
    ctx.rectangle(0, y + 90, W, 70); ctx.set_source_rgba(1, 1, 1, 0.95 * a); ctx.fill()
    text(ctx, APPS[lang]["news"], 40, y + 62, 46, fill=(1, 1, 1), stroke=None, align="left", alpha=a)
    _font(ctx, 38); tw = ctx.text_extents(it["text"]).x_advance
    off = (lt * 260) % (tw + W) if tw > W - 80 else 0
    ctx.save(); ctx.rectangle(0, y + 90, W, 70); ctx.clip()
    text(ctx, it["text"], 40 - off + (W if tw > W - 80 else 0) * 0, y + 140, 38, fill=(0.08, 0.08, 0.1), stroke=None, align="left", alpha=a)
    ctx.restore()

KIND = dict(tweet=tweet, notif=notif, comment=comment, trend=trend, chat=chat, likes=likes, news=news)

def _clean(v):
    if isinstance(v, str):
        return "".join(ch for ch in v if ord(ch) < 0x2000).replace("  ", " ").strip()
    if isinstance(v, list):
        return [_clean(x) for x in v]
    if isinstance(v, tuple):
        return tuple(_clean(x) for x in v)
    return v

def draw(ctx, items, lt, lang):
    items = [{k: _clean(v) for k, v in it.items()} for it in (items or [])]
    for it in items:
        t0 = it.get("t0", 0.3)
        if lt >= t0:
            KIND[it["type"]](ctx, it, lt - t0, lang)
