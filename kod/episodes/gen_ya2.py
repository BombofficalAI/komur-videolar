#!/usr/bin/env python3
"""Onaylı fikirler #2 (milisaniyede 1 TL), #4 (alkış 2 kat), #5 (%1 radyoaktif) için TR+EN Shorts JSON'ları.
Kullanım: python3 episodes/gen_ya2.py  -> episodes/para_tr.json ... yazar. render_hero.py ile render edilir.
Gerçek hesaplar:
 - Para: saniyede 1.000 birim. TR 200'lük banknot (~0,1 mm), EN 1 $'lık banknot (0,0043 inç = 0,109 mm).
   TR yığın = TL/200*0,0001 m ; EN yığın = $*0,000109 m. 2026 net asgari ücret 28.075,50 TL (ÇSGB).
 - Alkış: her alkış +10 dB (algılanan ses yüksekliği 2 kat). Yarıçap = konuşma seviyesine (60 dB) düştüğü mesafe,
   küresel yayılım (-6 dB / mesafe 2 kat): r = 10^((L-60)/20) m. 194 dB havadaki en yüksek bozulmamış ses.
   Krakatoa 1883: ~4.800 km öteden duyuldu.
 - Radyoaktif: aktivite 1,01^t. Vücut ~8.000 Bq (K-40 ~4.400 + C-14 ~3.700), muz ~15 Bq -> ~500 muz.
   1 saat: 1,01^3600 = 3,6e15 kat -> ~2,9e19 Bq > Çernobil'in toplam salımı (~5,2e18 Bq).
   Parıltı yarıçapı görsel: 0,6 m * kat^(1/3)."""
import json, math, os

D = os.path.dirname(os.path.abspath(__file__))
OBJ_TR = [
    {"kind": "house", "x": 9, "w": 6, "h": 8, "label": "Ev (8 m)"},
    {"kind": "building", "x": 18, "w": 12, "h": 42, "label": "14 katlı apartman"},
    {"kind": "tower", "x": 40, "w": 17, "h": 67, "label": "Galata Kulesi (67 m)"},
    {"kind": "skyscraper", "x": 420, "w": 120, "h": 828, "label": "Burj Halife (828 m)"},
    {"kind": "mountain", "x": 7000, "w": 12000, "h": 8849, "label": "Everest (8.849 m)"},
    {"kind": "cloud", "x": -900, "alt": 1500, "w": 1300, "minpx": 70},
    {"kind": "cloud", "x": 1500, "alt": 2100, "w": 1700, "minpx": 80},
    {"kind": "plane", "x": 3800, "alt": 10600, "w": 70, "minpx": 70, "label": "Yolcu uçağı (10-11 km)"},
]
OBJ_EN = [
    {"kind": "house", "x": 9, "w": 6, "h": 8, "label": "House (26 ft)"},
    {"kind": "skyscraper", "x": 150, "w": 60, "h": 443, "label": "Empire State Building"},
    {"kind": "skyscraper", "x": 700, "w": 120, "h": 828, "label": "Burj Khalifa"},
    {"kind": "mountain", "x": 9000, "w": 12000, "h": 8849, "label": "Mount Everest"},
    {"kind": "cloud", "x": -900, "alt": 1500, "w": 1300, "minpx": 70},
    {"kind": "cloud", "x": 1500, "alt": 2100, "w": 1700, "minpx": 80},
    {"kind": "plane", "x": 3800, "alt": 10600, "w": 70, "minpx": 70},
    {"kind": "line", "alt": 100000, "label": "Edge of space (62 miles)"},
    {"kind": "iss", "x": -60000, "alt": 408000, "w": 109, "minpx": 90, "label": "Space Station (254 mi)"},
]

def ep(id_, lang, title, hero, hook, stages, end, objects, **kw):
    e = dict(id=id_, lang=lang, title=title, music=kw.pop("music", "music/holizna_make_funk.mp3"), hero=hero,
             voice=0, speed=1.3, fmt="amount", hook=hook, stages=stages, end=end, objects=objects)
    e.update(kw)
    json.dump(e, open(os.path.join(D, id_ + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("yazıldı", id_, len(stages), "aşama")

def S(value, amount, label, short, say, cap, pose="point", expr="happy", social=None):
    d = dict(value=value, amount=amount, label=label, short=short, pose=pose, expr=expr, kexpr=expr, say=say, cap=cap)
    if social:
        d["social"] = social
    return d

# ======================================================================== #2 PARA
tl = lambda a: a / 200 * 0.0001          # 200'lük banknot yığını (m)
usd = lambda a: a * 0.000109              # 1 dolarlık banknot yığını (m)
ep("para_tr", "tr", "HER MİLİSANİYEDE 1 TL KAZANSAYDIM?", "money",
   dict(label="BAŞLANGIÇ", pose="wave", expr="happy", amount=1, say="Her milisaniyede bir lira kazanıyorum. Yani saniyede bin lira! Hepsini iki yüzlük banknot olarak istedim.",
        cap="Her milisaniyede 1 TL = saniyede 1.000 TL!"),
   [S(tl(1000), 1000, "1. SANİYE", "1sn", "Daha göz kırpmadım, cebimde bin lira var!", "1 saniye: 1.000 TL!", "point", "surprised",
      [dict(type="notif", t0=0.4, app="Banka", text="Hesabınıza 1.000 TL yatırıldı. Hesabınıza 1.000 TL yatırıldı. Hesabınıza...")]),
    S(tl(60000), 60000, "1. DAKİKA", "1dk", "Bir dakika: altmış bin lira. Asgari ücretin iki katından fazla! Ve ben sadece bekliyorum.",
      "1 dakika: 60.000 TL. Asgari ücretin 2 katından fazla!", "arms_up", "laugh",
      [dict(type="comment", t0=0.2, gap=0.8, msgs=[["selin.k", "abi bana da"], ["burak_", "kanka borcumu unutma"], ["teyze_58", "oğlum bir çay ısmarla"]])]),
    S(tl(3.6e6), 3.6e6, "1. SAAT", "1sa", "Bir saat: üç milyon altı yüz bin lira. Banknot yığını artık benden uzun!",
      "1 saat: 3,6 milyon TL. Yığın benden uzun!", "point", "surprised",
      [dict(type="notif", t0=0.4, app="Banka", text="Şube müdürünüz sizinle acilen görüşmek istiyor")]),
    S(tl(86.4e6), 86.4e6, "1. GÜN", "1gün", "Bir gün: seksen altı milyon lira. Yığın on dört katlı apartman boyunda. Banka müdürü bayıldı.",
      "1 gün: 86,4 milyon TL. 14 katlı apartman boyunda!", "hands_head", "laugh",
      [dict(type="tweet", t0=0.4, user="Mahalle Haberleri", handle="@mahallehaber", text="Sokağımızda 43 metrelik para kulesi var. Rüzgârda banknot yağıyor.", likes=18000, y=330)]),
    S(tl(604.8e6), 604.8e6, "1. HAFTA", "1hf", "Bir hafta: altı yüz milyon lira. Para kulem Galata Kulesi'nin dört buçuk katı!",
      "1 hafta: 604,8 milyon TL. Galata Kulesi'nin 4,5 katı!", "point", "laugh",
      [dict(type="trend", t0=0.3, items=["#KömürZengin", "#MilisaniyedeBirLira", "Para Kulesi", "Banknot Yağmuru"])]),
    S(tl(2.592e9), 2.592e9, "1. AY", "1ay", "Bir ay: iki buçuk milyar lira. Para kulem Burj Halife'yi geçti!",
      "1 ay: 2,6 milyar TL. Burj Halife'yi geçtim!", "arms_up", "laugh",
      [dict(type="notif", t0=0.4, app="Haber", text="Dünyanın en yüksek yapısı artık bir banknot yığını")]),
    S(tl(31.536e9), 31.536e9, "1. YIL", "1yıl", "Bir yıl: otuz bir buçuk milyar lira! Yığın on beş kilometre. Uçaklar artık etrafından dolanıyor.",
      "1 yıl: 31,5 milyar TL. Yığın 15 km, uçaklar etrafından dolanıyor!", "hands_head", "surprised",
      [dict(type="comment", t0=0.2, gap=0.8, msgs=[["pilot_can", "kule görüş alanımı kapatıyor"], ["ali.k", "enflasyon bunu da yer mi"], ["deniz", "1 tane de bana at"]])]),
    ],
   dict(big="PEKİ 10 YIL SONRA?", sub="Bu parayla ilk ne alırdın?", next_label="DÜNKÜ VİDEO:", next="Her 'Günaydın' mesajında evime 1 kat eklenseydi?",
        cta="ABONE OL", say="Peki on yıl sonra ne olur? Bu parayla ilk ne alırdın? Yorumlara yaz, abone ol!",
        cap="Bu parayla ilk ne alırdın? Yorumlara yaz!"),
   OBJ_TR, hx=470, base_value=0.0001, cam_min=2.2, cam_k=1.15, komur_x=0.55, unit=dict(suf=" TL"), note_col=[0.74, 0.5, 0.8], sym="₺")

ep("para_en", "en", "WHAT IF I EARNED $1 EVERY MILLISECOND?", "money",
   dict(label="START", pose="wave", expr="happy", amount=1, say="I earn one dollar every millisecond. That's a thousand dollars every second! And I want it all in one dollar bills.",
        cap="$1 every millisecond = $1,000 every second!"),
   [S(usd(1000), 1000, "SECOND 1", "1s", "I haven't even blinked, and I already have a thousand bucks!", "1 second: $1,000!", "point", "surprised",
      [dict(type="notif", t0=0.4, app="Bank", text="$1,000 deposited. $1,000 deposited. $1,000 deposited...")]),
    S(usd(60000), 60000, "MINUTE 1", "1m", "One minute: sixty thousand dollars. That's a full year's pay for a lot of people! And I'm just standing here.",
      "1 minute: $60,000. A year's salary for a lot of people!", "arms_up", "laugh",
      [dict(type="comment", t0=0.2, gap=0.8, msgs=[["emma.y", "venmo me pls"], ["noah_", "bro remember the $20 I lent you"], ["aunt.linda", "call your aunt sweetie"]])]),
    S(usd(3.6e6), 3.6e6, "HOUR 1", "1h", "One hour: three point six million dollars. My stack of bills is taller than the Empire State Building's roof!",
      "1 hour: $3.6 million. Taller than the Empire State Building's roof!", "point", "surprised",
      [dict(type="notif", t0=0.4, app="Bank", text="Your branch manager would like to speak with you. Urgently.")]),
    S(usd(86.4e6), 86.4e6, "DAY 1", "1d", "Day one: eighty six million dollars. The stack is nine kilometers tall. Higher than Mount Everest!",
      "Day 1: $86.4 million. Taller than Mount Everest!", "hands_head", "laugh",
      [dict(type="tweet", t0=0.4, user="Local News", handle="@localnews", text="A 6-mile tower of dollar bills appeared on Maple Street overnight. Neighbors report it's raining money.", likes=18000, y=330)]),
    S(usd(604.8e6), 604.8e6, "WEEK 1", "1w", "One week: six hundred million dollars. My money tower is higher than any airplane has ever flown!",
      "Week 1: $604.8 million. Higher than any plane has ever flown!", "point", "laugh",
      [dict(type="trend", t0=0.3, items=["#InkyIsRich", "#DollarEveryMillisecond", "Money Tower", "It's Raining Cash"])]),
    S(usd(2.592e9), 2.592e9, "MONTH 1", "1mo", "One month: two point six billion dollars. The stack is two hundred eighty kilometers high. Astronauts can see it.",
      "Month 1: $2.6 billion. Astronauts can see it!", "arms_up", "laugh",
      [dict(type="notif", t0=0.4, app="News", text="Tallest structure ever built: a stack of one dollar bills")]),
    S(usd(31.536e9), 31.536e9, "YEAR 1", "1y", "One year: thirty one and a half billion dollars! The stack is way past the Space Station. They had to steer around it.",
      "Year 1: $31.5 billion. Way past the Space Station!", "hands_head", "surprised",
      [dict(type="comment", t0=0.2, gap=0.8, msgs=[["iss_crew", "please move your money"], ["ali.k", "taxes are gonna be wild"], ["lily", "toss me just one"]])]),
    ],
   dict(big="WHAT ABOUT 10 YEARS?", sub="What would you buy first?", next_label="YESTERDAY'S SHORT:", next="What if every 'Good Morning' text added a floor?",
        cta="SUBSCRIBE", say="So what happens after ten years? What would you buy first? Tell me in the comments, and subscribe!",
        cap="What would you buy first? Tell me in the comments!"),
   OBJ_EN, hx=470, base_value=0.000109, cam_min=2.2, cam_k=1.15, komur_x=0.55, unit=dict(pre="$"), note_col=[0.55, 0.75, 0.5], sym="$")

# ======================================================================== #4 ALKIŞ
r = lambda L: 10 ** ((L - 60) / 20)
A_TR = [
    {"kind": "house", "x": 14, "w": 7, "h": 8, "label": "Evimiz"},
    {"kind": "building", "x": 40, "w": 14, "h": 30, "label": "Komşu apartman"},
    {"kind": "tower", "x": 120, "w": 17, "h": 67, "label": "Galata Kulesi (67 m)"},
    {"kind": "mountain", "x": 30000, "w": 12000, "h": 8849, "label": "Everest (8.849 m)"},
    {"kind": "cloud", "x": -900, "alt": 1500, "w": 1300, "minpx": 70},
    {"kind": "cloud", "x": 1500, "alt": 2100, "w": 1700, "minpx": 80},
    {"kind": "plane", "x": 6000, "alt": 10600, "w": 70, "minpx": 70},
]
A_EN = [dict(o) for o in A_TR]
A_EN[0]["label"] = "Our house"; A_EN[1]["label"] = "Neighbors"; A_EN[2] = {"kind": "skyscraper", "x": 160, "w": 60, "h": 443, "label": "Empire State Building"}
A_EN[3]["label"] = "Mount Everest"

def clap(lang):
    tr = lang == "tr"
    T = (lambda a, b: a if tr else b)
    st = [
        S(r(100), 100, T("2. ALKIŞ", "CLAP 2"), "2", T("İkinci alkış: yüz desibel. Motosiklet kadar! Kedim kanepenin altına kaçtı.", "Clap two: one hundred decibels. Like a motorcycle! My cat ran under the couch."),
          T("2. alkış: 100 dB. Motosiklet kadar!", "Clap 2: 100 dB. Like a motorcycle!"), "clap", "surprised"),
        S(r(110), 110, T("3. ALKIŞ", "CLAP 3"), "3", T("Üçüncü alkış: yüz on desibel. Rock konseri kadar. Komşular duvara vurmaya başladı.", "Clap three: one hundred ten decibels. Like a rock concert. The neighbors are banging on the wall."),
          T("3. alkış: 110 dB. Rock konseri!", "Clap 3: 110 dB. A rock concert!"), "clap", "laugh",
          [dict(type="notif", t0=0.4, app=T("Apartman Grubu", "Building Chat"), text=T("Nermin Teyze: Kim bu saatte konser veriyor?!", "Mrs. Nora: Who is throwing a concert at this hour?!"))]),
        S(r(120), 120, T("4. ALKIŞ", "CLAP 4"), "4", T("Dördüncü alkış: yüz yirmi desibel. Gök gürültüsü kadar! Kulaklarım ağrıyor ve bütün sokağın araba alarmları çalıyor.", "Clap four: one hundred twenty decibels. Like a thunderclap! My ears hurt, and every car alarm on the street is going off."),
          T("4. alkış: 120 dB. Gök gürültüsü kadar!", "Clap 4: 120 dB. Like thunder!"), "hands_head", "scared",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["selin.k", "deprem mi oldu"], ["burak_", "arabam kendi kendine çalıyor"], ["teyze_58", "oğlum yeter artık"]],
                                                         [["emma.y", "was that an earthquake"], ["noah_", "my car alarm won't stop"], ["aunt.linda", "sweetie please stop"]]))]),
        S(r(140), 140, T("6. ALKIŞ", "CLAP 6"), "6", T("Altıncı alkış: yüz kırk desibel. Kalkan bir jet motoru kadar. Mahallenin bütün camları zangırdıyor.", "Clap six: one hundred forty decibels. Like a jet engine taking off. Every window in town is rattling."),
          T("6. alkış: 140 dB. Jet motoru kadar!", "Clap 6: 140 dB. Like a jet engine!"), "clap", "scared",
          [dict(type="tweet", t0=0.4, user=T("Mahalle Haberleri", "Local News"), handle=T("@mahallehaber", "@localnews"),
                text=T("Şehrin her yerinden aynı anda alkış sesi duyuluyor. Kaynağı bulunamadı.", "People all over the city heard the same clap at the exact same moment. Source unknown."), likes=21000, y=330)]),
        S(r(160), 160, T("8. ALKIŞ", "CLAP 8"), "8", T("Sekizinci alkış: yüz altmış desibel. Bu ses kulak zarını patlatabilir. Neyse ki dev bir kulaklık taktım.", "Clap eight: one hundred sixty decibels. That can burst an eardrum. Good thing I'm wearing giant earmuffs."),
          T("8. alkış: 160 dB. Kulak zarı patlatan ses!", "Clap 8: 160 dB. Eardrum-bursting loud!"), "clap", "worried",
          [dict(type="trend", t0=0.3, items=T(["#GizemliAlkış", "#KömürDurdur", "Kulaklık Stoku Bitti", "Kırılan Camlar"], ["#MysteryClap", "#StopInky", "Earmuffs Sold Out", "Broken Windows"]))]),
        S(r(180), 180, T("10. ALKIŞ", "CLAP 10"), "10", T("Onuncu alkış: yüz seksen desibel. Uzaya roket fırlatmak kadar! Alkışım bin kilometre öteden duyuluyor.", "Clap ten: one hundred eighty decibels. As loud as a rocket launch! My clap can be heard a thousand kilometers away."),
          T("10. alkış: 180 dB. Roket fırlatması kadar!", "Clap 10: 180 dB. Like a rocket launch!"), "clap", "surprised",
          [dict(type="notif", t0=0.4, app=T("Haber", "News"), text=T("Bilim insanları alkış sesinin kaynağını arıyor", "Scientists are searching for the source of the clap"))]),
        S(r(194), 194, T("12. ALKIŞ", "CLAP 12"), "12", T("On ikinci alkış: yüz doksan dört desibel. Havada olabilecek en yüksek ses bu! Krakatoa yanardağı gibi, dört bin sekiz yüz kilometre öteden duyuluyor.",
                                                                "Clap twelve: one hundred ninety four decibels. The loudest sound air can even carry! Like the Krakatoa volcano, it can be heard nearly three thousand miles away."),
          T("12. alkış: 194 dB. Havadaki en yüksek ses!", "Clap 12: 194 dB. The loudest sound possible in air!"), "hands_head", "scared"),
    ]
    return st

for lang in ("tr", "en"):
    tr = lang == "tr"
    T = (lambda a, b: a if tr else b)
    ep("alkis_" + lang, lang, T("HER ALKIŞIM 2 KAT GÜRÜLTÜLÜ OLSAYDI?", "WHAT IF EVERY CLAP WAS 2X LOUDER?"), "sound",
       dict(label=T("1. ALKIŞ", "CLAP 1"), pose="clap", expr="happy", amount=90,
            say=T("Bir alkış yaklaşık doksan desibeldir. Ama benim her alkışım bir öncekinden iki kat daha gürültülü!", "A normal clap is about ninety decibels. But every clap I make is twice as loud as the one before!"),
            cap=T("Her alkışım bir öncekinden 2 kat gürültülü!", "Every clap is twice as loud as the last!")),
       clap(lang),
       dict(big=T("PEKİ 13. ALKIŞTA?", "AND CLAP 13?"), sub=T("Sen kaçıncı alkışta dururdun?", "Which clap would you stop at?"),
            next_label=T("DÜNKÜ VİDEO:", "YESTERDAY'S SHORT:"), next=T("Her milisaniyede 1 TL kazansaydım?", "What if I earned $1 every millisecond?"),
            cta=T("ABONE OL", "SUBSCRIBE"), say=T("Peki on üçüncü alkışta ne olur? Sen kaçıncı alkışta dururdun? Yorumlara yaz, abone ol!", "So what happens on clap thirteen? Which clap would you stop at? Tell me in the comments, and subscribe!"),
            cap=T("Sen kaçıncı alkışta dururdun? Yorumlara yaz!", "Which clap would you stop at? Comment below!")),
       A_TR if tr else A_EN, hx=540, base_value=1.0, cam_min=2.4, cam_k=2.2, unit=dict(suf=" dB"), amount_lin=True,
       music="music/komiku_action_epic.mp3")

# ======================================================================== #5 RADYOAKTİF
g = lambda m: 0.6 * m ** (1 / 3)
def rad(lang):
    tr = lang == "tr"
    T = (lambda a, b: a if tr else b)
    m = lambda t: 1.01 ** t
    return [
        S(g(m(60)), m(60), T("1. DAKİKA", "MINUTE 1"), "1dk" if tr else "1m", T("Bir dakika. Neredeyse iki katı. Henüz kimse fark etmedi.", "One minute. Almost twice as much. Nobody has noticed yet."),
          T("1 dakika: 1,8 kat. Kimse fark etmedi.", "1 minute: 1.8x. Nobody noticed."), "point", "happy"),
        S(g(m(300)), m(300), T("5. DAKİKA", "MINUTE 5"), "5dk" if tr else "5m", T("Beş dakika. Yirmi kat! Telefonumdaki Geiger uygulaması tıkırdamaya başladı.", "Five minutes. Twenty times! The Geiger counter app on my phone started clicking."),
          T("5 dakika: 20 kat! Geiger sayacı tıkırdıyor.", "5 minutes: 20x! The Geiger counter is clicking."), "point", "surprised",
          [dict(type="notif", t0=0.4, app="Geiger", text=T("Uyarı: Yakınınızda olağan dışı radyasyon algılandı", "Warning: unusual radiation detected near you"))]),
        S(g(m(600)), m(600), T("10. DAKİKA", "MINUTE 10"), "10dk" if tr else "10m", T("On dakika. Dört yüz kat. Karanlıkta hafif hafif yeşil parlıyorum.", "Ten minutes. Four hundred times. I'm starting to glow green in the dark."),
          T("10 dakika: 391 kat. Karanlıkta parlıyorum!", "10 minutes: 391x. I glow in the dark!"), "arms_up", "laugh"),
        S(g(m(1200)), m(1200), T("20. DAKİKA", "MINUTE 20"), "20dk" if tr else "20m", T("Yirmi dakika. Yüz elli bin kat! Kedim yanıma gelmiyor, komşular tuhaf bir tıkırtı duyuyor.", "Twenty minutes. A hundred and fifty thousand times! My cat won't come near me, and the neighbors hear a weird clicking."),
          T("20 dakika: 153 bin kat! Kedim kaçtı.", "20 minutes: 153,000x! My cat ran away."), "hands_head", "worried",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["selin.k", "neden yeşil parlıyorsun"], ["burak_", "sokak lambasına gerek kalmadı"], ["teyze_58", "oğlum doktora git"]],
                                                         [["emma.y", "why are you glowing"], ["noah_", "we don't need streetlights anymore"], ["aunt.linda", "sweetie see a doctor"]]))]),
        S(g(m(1800)), m(1800), T("30. DAKİKA", "MINUTE 30"), "30dk" if tr else "30m", T("Yarım saat. Altmış milyon kat. Kapıda kurşun yelekli bilim insanları var.", "Half an hour. Sixty million times. There are scientists in lead suits at my door."),
          T("30 dakika: 60 milyon kat. Bilim insanları kapıda!", "30 minutes: 60 million x. Scientists at the door!"), "hands_head", "scared",
          [dict(type="tweet", t0=0.4, user=T("Mahalle Haberleri", "Local News"), handle=T("@mahallehaber", "@localnews"),
                text=T("Bir apartmandan yeşil ışık yükseliyor. Uzmanlar sokağı kapattı.", "A green glow is rising from an apartment building. Experts have closed off the street."), likes=24000, y=330)]),
        S(g(m(2700)), m(2700), T("45. DAKİKA", "MINUTE 45"), "45dk" if tr else "45m", T("Kırk beş dakika. Beni kurşun kaplı bir odaya koydular. Duvarlar bile ışıldıyor.", "Forty five minutes. They put me in a lead-lined room. Even the walls are glowing."),
          T("45 dakika: 466 milyar kat. Kurşun oda bile yetmiyor!", "45 minutes: 466 billion x. Even lead can't hold it!"), "point", "worried",
          [dict(type="trend", t0=0.3, items=T(["#ParlayanÇocuk", "#KömürNerede", "Kurşun Oda", "Geiger Sayacı"], ["#GlowingKid", "#WhereIsInky", "Lead Room", "Geiger Counter"]))]),
        S(g(m(3600)), m(3600), T("1. SAAT", "HOUR 1"), "1sa" if tr else "1h", T("Bir saat. Üç buçuk katrilyon kat! Artık Çernobil'in saldığı radyasyondan bile fazlasını taşıyorum.", "One hour. Three and a half quadrillion times! I'm now carrying more radioactivity than Chernobyl released."),
          T("1 saat: 3,6 katrilyon kat. Çernobil'den fazla!", "1 hour: 3.6 quadrillion x. More than Chernobyl!"), "hands_head", "scared"),
    ]

for lang in ("tr", "en"):
    tr = lang == "tr"
    T = (lambda a, b: a if tr else b)
    ep("radyo_" + lang, lang, T("HER SANİYE %1 DAHA RADYOAKTİF OLSAYDIM?", "WHAT IF I GOT 1% MORE RADIOACTIVE EVERY SECOND?"), "glow",
       dict(label=T("BAŞLANGIÇ", "START"), pose="wave", expr="happy", amount=1,
            say=T("Vücudumuz zaten biraz radyoaktif, yaklaşık beş yüz muz kadar. Ama benimki her saniye yüzde bir artıyor!", "Your body is already a little radioactive, about as much as five hundred bananas. But mine gets one percent stronger every second!"),
            cap=T("Vücudum her saniye %1 daha radyoaktif!", "My body gets 1% more radioactive every second!")),
       rad(lang),
       dict(big=T("PEKİ 2. SAATTE?", "AND HOUR 2?"), sub=T("Sence beni nasıl durdururlar?", "How do you think they'll stop me?"),
            next_label=T("DÜNKÜ VİDEO:", "YESTERDAY'S SHORT:"), next=T("Her alkışım 2 kat gürültülü olsaydı?", "What if every clap was 2x louder?"),
            cta=T("ABONE OL", "SUBSCRIBE"), say=T("Peki ikinci saatte ne olur? Sence beni nasıl durdururlar? Yorumlara yaz, abone ol!", "So what happens in hour two? How do you think they'll stop me? Tell me in the comments, and subscribe!"),
            cap=T("Sence beni nasıl durdururlar? Yorumlara yaz!", "How would they stop me? Comment below!")),
       A_TR if tr else A_EN, hx=540, base_value=0.6, cam_min=2.4, cam_k=2.2, unit=dict(pre="× " if tr else "× ", suf=""),
       music="music/holizna_tension_in_the_air.mp3")
