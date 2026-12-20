#!/usr/bin/env python3
"""Onaylı fikir #6: Güneş her saniye 5 km yaklaşsaydı? (TR) / What if the Sun got 3 miles closer every second? (EN)
Kullanım: python3 episodes/gen_gunes.py -> episodes/gunes_tr.json, gunes_en.json yazar. render_hero.py (hero "sun") ile render edilir.
Gerçek bilgiler (doğrulama 20 Ara 2026):
 - 1 AU = 149.597.870,7 km (JPL SSD sözlüğü) = 92.955.807 mil.
 - Ay ortalama uzaklığı 384.400 km (238.900 mil).
 - Venüs Güneş'e ort. 108,2 milyon km, Dünya'nın 0,72'si (NASA NSSDC Venus/Earth karşılaştırma).
 - Merkür ort. 58 milyon km (36 milyon mil), gündüz yüzeyi 430 °C (800 °F) (NASA Mercury facts). Kurşun 327 °C'de erir.
 - Güneş ışığı şiddeti 1/d^2, Güneş'in gökteki görünür çapı 1/d (d = AU cinsinden uzaklık).
 - TR: 5 km/sn -> günde 432.000 km. EN: 3 mil/sn -> günde 259.200 mil. Ay = 30 gün.
Son aşama 9. ay; sonuç (11. ay civarı temas) videoda söylenmez."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))
AU_KM, AU_MI = 149_597_870.7, 92_955_807.0

def S(value, amount, label, short, say, cap, pose="point", expr="happy", social=None):
    d = dict(value=value, amount=amount, label=label, short=short, pose=pose, expr=expr, kexpr=expr, say=say, cap=cap)
    if social:
        d["social"] = social
    return d

def ep(id_, lang, title, hook, stages, end, objects, **kw):
    e = dict(id=id_, lang=lang, title=title, music="music/komiku_tension.mp3", hero="sun", voice=0, speed=1.3, fmt="amount",
             hook=hook, stages=stages, end=end, objects=objects, hx=540, base_value=1.0, cam_min=9.0, cam_k=0.01, komur_x=1.6)
    e.update(kw)
    json.dump(e, open(os.path.join(D, id_ + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("yazıldı", id_, len(stages), "aşama")

def table(au, per_day):
    rows = []
    for days in (1, 7, 30, 90, 150, 210, 270):
        rem = au - per_day * days
        d = rem / au
        rows.append((days, rem, 1 / d, 1 / d ** 2))
        print(f"  {days:3d} gün: kalan {rem/1e6:7.2f} M, büyüklük {1/d:4.2f}x, ışık {1/d**2:5.2f}x")
    return rows

print("TR (km):"); TRr = table(AU_KM, 5 * 86400)
print("EN (mi):"); ENr = table(AU_MI, 3 * 86400)

OBJ = lambda lbl: [
    {"kind": "house", "x": -3.4, "w": 3.6, "h": 4.6, "label": lbl},
]

# ------------------------------------------------------------------ TR
st = []
z = TRr
st.append(S(z[0][2], z[0][1], "1. GÜN", "1g", "Bir günde dört yüz otuz iki bin kilometre yaklaştı. Ay'a olan mesafeden bile fazla! Ama kimse fark etmedi.",
            "1 gün: 432.000 km yaklaştı. Ay'dan bile uzak bir yol!", "point", "surprised"))
st.append(S(z[1][2], z[1][1], "1. HAFTA", "1hf", "Bir hafta: üç milyon kilometre. Güneş ışığı yüzde dört daha güçlü. Aralık ortasında hava bahar gibi.",
            "1 hafta: ışık %4 daha güçlü. Aralık'ta bahar!", "wave", "happy",
            [dict(type="notif", t0=0.4, app="Hava Durumu", text="Bugün İstanbul'da mevsim normallerinin çok üzerinde sıcaklık bekleniyor")]))
st.append(S(z[2][2], z[2][1], "1. AY", "1ay", "Bir ay: güneş ışığı yüzde yirmi daha güçlü. Kış iptal! Ocak ayında denize giriyoruz.",
            "1 ay: ışık %20 daha güçlü. Kış iptal!", "arms_up", "laugh",
            [dict(type="comment", t0=0.2, gap=0.8, msgs=[["selin.k", "ocakta mayo giydim"], ["burak_", "kar tatili ne zaman"], ["teyze_58", "oğlum şapkanı tak"]])]))
st.append(S(z[3][2], z[3][1], "3. AY", "3ay", "Üç ay: Venüs'ün yörüngesine çok yaklaştık. Güneş ışığı neredeyse iki katı! Asfalt yumuşadı, terliklerim yola yapışıyor.",
            "3 ay: neredeyse Venüs'ün yerindeyiz. Işık 2 katı!", "hands_head", "surprised",
            [dict(type="tweet", t0=0.4, user="Mahalle Haberleri", handle="@mahallehaber", text="Bağdat Caddesi'nde asfalt eridi, terlikler yolda kaldı.", likes=19000, y=330)]))
st.append(S(z[4][2], z[4][1], "5. AY", "5ay", "Beş ay: güneş ışığı üç katı. Güneş gökyüzünde neredeyse iki kat büyük görünüyor. Herkes gündüz uyuyor, hayat geceye kaydı.",
            "5 ay: ışık 3 katı. Hayat geceye kaydı!", "point", "worried",
            [dict(type="trend", t0=0.3, items=["#GüneşYaklaşıyor", "#GeceHayatı", "Klima Stoku Bitti", "Güneş Gözlüğü"])]))
st.append(S(z[5][2], z[5][1], "7. AY", "7ay", "Yedi ay: Merkür'ün yörüngesine geldik! Merkür'de gündüz dört yüz otuz derece. Kurşunu eritecek kadar sıcak!",
            "7 ay: Merkür'ün yerindeyiz! Orada gündüz 430°C!", "hands_head", "scared",
            [dict(type="notif", t0=0.4, app="Haber", text="Bilim insanları: Herkes yer altı sığınaklarına geçsin")]))
st.append(S(z[6][2], z[6][1], "9. AY", "9ay", "Dokuz ay: Güneş'e sadece otuz üç milyon kilometre kaldı. Gökyüzünde dört buçuk kat büyük ve ışığı yirmi kat güçlü!",
            "9 ay: 33 milyon km kaldı. Işık 20 kat güçlü!", "hands_head", "scared",
            [dict(type="comment", t0=0.2, gap=0.8, msgs=[["deniz", "sığınakta wifi yok"], ["ali.k", "güneş kremi yeter mi"], ["selin.k", "kömür kaç bakalım"]])]))
ep("gunes_tr", "tr", "GÜNEŞ HER SANİYE 5 KM YAKLAŞSAYDI?",
   dict(label="BAŞLANGIÇ", pose="wave", expr="happy", amount=AU_KM,
        say="Güneş bizden yüz elli milyon kilometre uzakta. Ama bugünden itibaren her saniye beş kilometre yaklaşıyor!",
        cap="Güneş her saniye 5 km yaklaşıyor!"),
   st,
   dict(big="PEKİ 11. AYDA?", sub="Sence Kömür nereye saklanmalı?", next_label="DÜNKÜ VİDEO:", next="Her saniye %1 daha radyoaktif olsaydım?",
        cta="ABONE OL", say="Peki on birinci ayda ne olur? Sence nereye saklanmalıyım? Yorumlara yaz, abone ol!",
        cap="Sence nereye saklanmalıyım? Yorumlara yaz!"),
   OBJ("Evimiz"), unit=dict(suf=" KM"))

# ------------------------------------------------------------------ EN
st = []
z = ENr
st.append(S(z[0][2], z[0][1], "DAY 1", "1d", "In one day, it moved two hundred fifty nine thousand miles closer. That's farther than the Moon! But nobody noticed.",
            "Day 1: 259,200 miles closer. Farther than the Moon!", "point", "surprised"))
st.append(S(z[1][2], z[1][1], "WEEK 1", "1w", "One week: almost two million miles. The sunlight is four percent stronger. It's December, and it feels like spring.",
            "Week 1: sunlight 4% stronger. Spring in December!", "wave", "happy",
            [dict(type="notif", t0=0.4, app="Weather", text="Record warm temperatures expected across the country today")]))
st.append(S(z[2][2], z[2][1], "MONTH 1", "1mo", "One month: the sunlight is nineteen percent stronger. Winter is canceled! We're going to the beach in January.",
            "Month 1: sunlight 19% stronger. Winter is canceled!", "arms_up", "laugh",
            [dict(type="comment", t0=0.2, gap=0.8, msgs=[["emma.y", "beach day in january??"], ["noah_", "no snow days this year"], ["aunt.linda", "wear a hat sweetie"]])]))
st.append(S(z[3][2], z[3][1], "MONTH 3", "3mo", "Three months: we're almost where Venus orbits. The sunlight is nearly twice as strong! The asphalt is soft, and my flip flops are sticking to the road.",
            "Month 3: almost at Venus. Sunlight nearly 2x!", "hands_head", "surprised",
            [dict(type="tweet", t0=0.4, user="Local News", handle="@localnews", text="Main Street asphalt melted overnight. Residents report flip flops stuck to the road.", likes=19000, y=330)]))
st.append(S(z[4][2], z[4][1], "MONTH 5", "5mo", "Five months: the sunlight is three times stronger. The Sun looks almost twice as big in the sky. Everyone sleeps all day and lives at night.",
            "Month 5: sunlight 3x. Everyone lives at night!", "point", "worried",
            [dict(type="trend", t0=0.3, items=["#TheSunIsComing", "#NightLife", "AC Sold Out", "Sunglasses"])]))
st.append(S(z[5][2], z[5][1], "MONTH 7", "7mo", "Seven months: we're almost at Mercury's orbit! Daytime on Mercury hits eight hundred degrees Fahrenheit. That's hot enough to melt lead!",
            "Month 7: almost at Mercury. Days there hit 800°F!", "hands_head", "scared",
            [dict(type="notif", t0=0.4, app="News", text="Scientists: everyone should move to underground shelters")]))
st.append(S(z[6][2], z[6][1], "MONTH 9", "9mo", "Nine months: only twenty three million miles left. The Sun looks four times bigger, and the sunlight is sixteen times stronger!",
            "Month 9: 23 million miles left. Sunlight 16x!", "hands_head", "scared",
            [dict(type="comment", t0=0.2, gap=0.8, msgs=[["jake", "no wifi in the bunker"], ["ali.k", "is spf 50 enough"], ["lily", "run inky run"]])]))
ep("gunes_en", "en", "WHAT IF THE SUN GOT 3 MILES CLOSER EVERY SECOND?",
   dict(label="START", pose="wave", expr="happy", amount=AU_MI,
        say="The Sun is ninety three million miles away. But starting today, it gets three miles closer every single second!",
        cap="The Sun gets 3 miles closer every second!"),
   st,
   dict(big="AND MONTH 11?", sub="Where should Inky hide?", next_label="YESTERDAY'S SHORT:", next="What if I got 1% more radioactive every second?",
        cta="SUBSCRIBE", say="So what happens in month eleven? Where should I hide? Tell me in the comments, and subscribe!",
        cap="Where should I hide? Comment below!"),
   OBJ("Our house"), unit=dict(suf=" MILES"))
