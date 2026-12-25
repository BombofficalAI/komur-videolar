#!/usr/bin/env python3
"""25 Ara 2026 haftalık hazırlık, 2-6 Oca önerileri: ONAY BEKLİYOR havuzundan #7, #12, #15, #10, #11 (TR+EN).
Bunlar YAYIN ONAYI BEKLİYOR; kullanıcı onaylamadan yüklenmez. render_hero.py ile render edilir.
Gerçek bilgiler: bilinen en uzun yaşayan insan Jeanne Calment, 122 yıl (Guinness); yolcu uçakları 10-11 km'de uçar;
uzayın sınırı kabul edilen Kármán hattı 100 km. Diğer sayılar senaryonun kendi hesabı (2^n, n cm vb.)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))

def ep(id_, lang, title, hero, hook, stages, end, objects, **kw):
    e = dict(id=id_, lang=lang, title=title, music=kw.pop("music", "music/holizna_make_funk.mp3"), hero=hero,
             voice=0, speed=1.3, fmt=kw.pop("fmt", "amount"), hook=hook, stages=stages, end=end, objects=objects)
    e.update(kw)
    json.dump(e, open(os.path.join(D, id_ + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("yazıldı", id_, len(stages), "aşama")

def S(value, amount, label, short, say, cap, pose="point", expr="happy", social=None):
    d = dict(value=value, amount=amount, label=label, short=short, pose=pose, expr=expr, kexpr=expr, say=say, cap=cap)
    if social:
        d["social"] = social
    return d

SMALL = lambda tr: [{"kind": "house", "x": 4.5, "w": 6, "h": 8, "label": "Evimiz" if tr else "Our house"},
                    {"kind": "cloud", "x": -900, "alt": 1500, "w": 1300, "minpx": 70}]
K = 1.75

for lang in ("tr", "en"):
    tr = lang == "tr"
    T = (lambda a, b: a if tr else b)
    PREV = T("ÖNCEKİ VİDEO:", "PREVIOUS SHORT:")
    SUB = T("ABONE OL", "SUBSCRIBE")
    NEWS = dict(user=T("Mahalle Haberleri", "Local News"), handle=T("@mahallehaber", "@localnews"))

    # ================================================================ #7 TELEFON KÜÇÜLME (2 Oca)
    # TR: her bakışta 1 cm. EN: her bakışta 1 inç (2,54 cm). Kömür 1,75 m.
    step = 0.01 if tr else 0.0254
    h = lambda n: K - step * n
    A = (lambda n: round(h(n) * 100)) if tr else (lambda n: round(h(n) / 0.0254))
    pts = [1, 20, 60, 100, 140, 160] if tr else [1, 10, 25, 40, 55, 63]
    ep("kisal_" + lang, lang, T("TELEFONUMA HER BAKTIĞIMDA 1 CM KISALSAYDIM?", "WHAT IF I SHRANK 1 INCH EVERY TIME I CHECKED MY PHONE?"), "komur",
       dict(label=T("SABAH", "MORNING"), pose="wave", expr="happy", amount=A(0),
            say=T("Boyum bir metre yetmiş beş. Ama telefonuma her baktığımda bir santim kısalıyorum!", "I'm five foot nine. But every time I check my phone, I shrink one inch!"),
            cap=T("Her bakış = 1 cm kısalma!", "Every phone check = 1 inch shorter!")),
       [S(h(pts[0]), A(pts[0]), T("ALARM", "ALARM"), "1", T("Alarm çaldı, telefona baktım. Bir santim gitti bile.", "My alarm went off and I grabbed my phone. One inch gone already."),
          T("1. bakış: -1 cm", "Check 1: -1 inch"), "point", "surprised"),
        S(h(pts[1]), A(pts[1]), T("OKUL YOLU", "BUS RIDE"), str(pts[1]), T("Okul yoluna kadar yirmi kez baktım. Metroda tutunma demirine yetişemiyorum.", "Ten checks before school. I can't reach the handle on the bus anymore."),
          T(f"{pts[1]} bakış: -{pts[1]} cm", f"{pts[1]} checks: -{pts[1]} in"), "hands_head", "worried",
          [dict(type="notif", t0=0.4, app=T("Bildirim", "Notification"), text=T("Yeni bir hikâyeniz var! Yeni bir mesajınız var! Yeni bir...", "You have a new story! You have a new message! You have a new..."))]),
        S(h(pts[2]), A(pts[2]), T("ÖĞLE ARASI", "LUNCH"), str(pts[2]), T("Öğleye kadar altmış bakış. Sınıfta beni sıranın arkasında göremiyorlar.", "Twenty five checks by lunch. Nobody in class can see me behind my desk."),
          T(f"{pts[2]} bakış: boyum {A(pts[2])} cm", f"{pts[2]} checks: I'm {A(pts[2])} inches tall"), "point", "surprised",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["selin.k", "kömür nerede"], ["burak_", "sıranın altında kanka"], ["teyze_58", "oğlum bırak o telefonu"]],
                                                         [["emma.y", "where is inky"], ["noah_", "he's under the desk bro"], ["aunt.linda", "sweetie put the phone down"]]))]),
        S(h(pts[3]), A(pts[3]), T("İKİNDİ", "AFTERNOON"), str(pts[3]), T("Yüz bakış. Mutfak tezgâhına artık yetişemiyorum.", "Forty checks. I can't reach the kitchen counter anymore."),
          T(f"{pts[3]} bakış: tezgâha yetişemiyorum!", f"{pts[3]} checks: can't reach the counter!"), "hands_head", "scared"),
        S(h(pts[4]), A(pts[4]), T("AKŞAM", "EVENING"), str(pts[4]), T("Akşam yemeğinde bile baktım. Sandalyeye çıkmak için tırmanmam gerekiyor.", "I checked it at dinner too. Now I have to climb up my chair like a mountain."),
          T(f"Boyum {A(pts[4])} cm!", f"I'm {A(pts[4])} inches tall!"), "point", "worried",
          [dict(type="tweet", t0=0.4, text=T("Bir çocuk sokakta telefonuyla birlikte küçülüyor. Görenler şaşkın.", "A kid on our street shrinks with every phone check. Neighbors are stunned."), likes=18000, y=330, **NEWS)]),
        S(h(pts[5]), A(pts[5]), T("YATMADAN", "BEDTIME"), str(pts[5]), T("Yatağa girdim. Telefonum titredi. Bir bildirim daha geldi.", "I got into bed. My phone buzzed. One more notification."),
          T(f"Kalan boyum: {A(pts[5])} cm", f"Height left: {A(pts[5])} inches"), "hands_head", "scared"),
        ],
       dict(big=T("BAKAYIM MI?", "SHOULD I CHECK IT?"), sub=T("Sen günde kaç kez bakıyorsun?", "How many times do you check yours?"), next_label=PREV,
            next=T("Güneş her saniye 5 km yaklaşsaydı?", "What if the Sun got 3 miles closer every second?"), cta=SUB,
            say=T("Bakayım mı? Peki sen telefonuna günde kaç kez bakıyorsun? Yorumlara yaz, abone ol!", "Should I check it? And how many times a day do you check yours? Tell me in the comments, and subscribe!"),
            cap=T("Sen günde kaç kez bakıyorsun? Yorumlara yaz!", "How often do you check yours? Comment below!")),
       SMALL(tr), hx=540, base_value=K, cam_min=2.6, cam_k=1.0,
       unit=dict(suf=T(" CM", " IN")), amount_lin=True, music="music/holizna_tension_in_the_air.mp3")

    # ================================================================ #12 GÜLÜNCE YAŞLANMA (3 Oca)
    ep("gulme_" + lang, lang, T("HER GÜLDÜĞÜMDE 1 YAŞ YAŞLANSAYDIM?", "WHAT IF I AGED 1 YEAR EVERY TIME I LAUGHED?"), "komur",
       dict(label=T("SABAH", "MORNING"), pose="wave", expr="happy", amount=10,
            say=T("On yaşındayım. Ama bugün her güldüğümde bir yaş yaşlanıyorum. Gülmemem lazım!", "I'm ten years old. But today, every time I laugh, I get one year older. I can't laugh!"),
            cap=T("Her gülüş = 1 yaş!", "Every laugh = 1 year older!")),
       [S(K, 15, T("KAHVALTI", "BREAKFAST"), "kahv." if tr else "bkfst", T("Kahvaltıda dedem fıkra anlattı. Beş kez güldüm. On beş yaşındayım, sesim kalınlaştı!", "At breakfast, Grandpa told jokes. I laughed five times. Now I'm fifteen and my voice cracked!"),
          T("5 gülüş: 15 yaş!", "5 laughs: age 15!"), "hands_head", "laugh"),
        S(K, 32, T("OKUL", "SCHOOL"), T("okul", "school"), T("Okulda sınıfın soytarısı yine başladı. Otuz iki yaşındayım. Öğretmen beni veli sandı.", "At school, the class clown wouldn't stop. I'm thirty two now. My teacher thought I was somebody's dad."),
          T("Okulda: 32 yaş!", "School: age 32!"), "point", "surprised",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["selin.k", "kömür neden sakallı"], ["burak_", "kanka vergi mi ödüyorsun"], ["teyze_58", "evladım evlen artık"]],
                                                         [["emma.y", "why does inky have a beard"], ["noah_", "bro are you paying taxes now"], ["aunt.linda", "sweetie when are you settling down"]]))]),
        S(K, 48, T("ÖĞLEN", "NOON"), T("öğlen", "noon"), T("Öğle yemeğinde biri tepsisini düşürdü. Kırk sekiz yaşındayım. Belim ağrıyor.", "At lunch, a kid dropped his tray. I'm forty eight. My back hurts."),
          T("Öğlen: 48 yaş!", "Noon: age 48!"), "hands_head", "worried"),
        S(K, 67, T("AKŞAM", "EVENING"), T("akşam", "eve."), T("Akşam kedim kendi kuyruğunu kovaladı. Altmış yedi yaşındayım. Emekli oldum.", "In the evening, my cat chased its own tail. I'm sixty seven. I just retired."),
          T("Akşam: 67 yaş. Emekli oldum!", "Evening: 67. I'm retired!"), "point", "laugh",
          [dict(type="tweet", t0=0.4, text=T("Bir çocuk sabah okula gitti, akşam emekli olarak döndü.", "A kid left for school this morning and came home retired."), likes=24000, y=330, **NEWS)]),
        S(K, 95, T("DİZİ SAATİ", "TV TIME"), T("dizi", "TV"), T("Ailecek komedi dizisi izliyoruz. Doksan beş yaşındayım. Bilinen en uzun yaşayan insan yüz yirmi iki yaşına ulaşmıştı.", "Family TV night. A comedy show. I'm ninety five. The oldest person ever recorded lived to one hundred twenty two."),
          T("95 yaş. Rekor 122!", "Age 95. The record is 122!"), "hands_head", "scared",
          [dict(type="trend", t0=0.3, items=T(["#KömürGülmesin", "#SakınGüldürme", "Komedi Yasağı", "Dedemin Fıkraları"], ["#DontMakeInkyLaugh", "#NoJokes", "Comedy Ban", "Grandpa's Jokes"]))]),
        S(K, 95, T("SON SAHNE", "LAST SCENE"), "?", T("Dizinin en komik sahnesi geliyor. Herkes bana bakıyor. Dudaklarımı ısırıyorum.", "The funniest scene of the show is coming. Everyone is staring at me. I'm biting my lip."),
          T("En komik sahne geliyor...", "The funniest scene is coming..."), "point", "scared"),
        ],
       dict(big=T("GÜLERSEM?", "IF I LAUGH?"), sub=T("Gece kaç yaşında olurum?", "How old will I be tonight?"), next_label=PREV,
            next=T("Telefonuma her baktığımda 1 cm kısalsaydım?", "What if I shrank 1 inch every time I checked my phone?"), cta=SUB,
            say=T("Peki gece yatarken kaç yaşında olurum? Tahminini yorumlara yaz, abone ol!", "So how old will I be by bedtime? Tell me in the comments, and subscribe!"),
            cap=T("Gece kaç yaşında olurum? Yorumlara yaz!", "How old will I be tonight? Comment below!")),
       SMALL(tr), hx=540, base_value=K, cam_min=2.6, cam_k=1.0, unit=dict(suf=T(" YAŞ", " YEARS OLD")), amount_lin=True, music="music/holizna_make_funk.mp3")

    # ================================================================ #15 HERKESİN PARASI YARIYA (4 Oca)
    base = 100 if tr else 20
    worth = lambda d: base * 2 ** d
    stack = (lambda a: a / 200 * 0.0001) if tr else (lambda a: a * 0.000109)
    ep("yari_" + lang, lang, T("BENİM DIŞIMDA HERKESİN PARASI HER GÜN YARIYA İNSEYDİ?", "WHAT IF EVERYONE'S MONEY HALVED EVERY DAY EXCEPT MINE?"), "money",
       dict(label=T("BAŞLANGIÇ", "START"), pose="wave", expr="happy", amount=base,
            say=T("Harçlığım yüz lira ve hep öyle kalıyor. Ama benim dışımda herkesin parası her gün yarıya iniyor!", "My allowance is twenty bucks, and it stays that way. But everyone else's money gets cut in half every day!"),
            cap=T("Harçlığım sabit, herkesinki her gün yarıya!", "My money stays. Everyone else's halves daily!")),
       [S(stack(worth(1)), worth(1), T("1. GÜN", "DAY 1"), "1", T("Birinci gün: yüz liram iki yüz lira gibi. Bakkal bana veresiye defterini açtı.", "Day one: my twenty dollars is worth forty. The corner store owner is suddenly super nice to me."),
          T("1. gün: harçlığım 2 kat değerli!", "Day 1: my money is worth 2x!"), "point", "happy"),
        S(stack(worth(5)), worth(5), T("5. GÜN", "DAY 5"), "5", T("Beşinci gün: harçlığım üç bin iki yüz lira değerinde. Komşu teyze benden borç istedi.", "Day five: my allowance is worth six hundred forty dollars. My neighbor asked to borrow money from me."),
          T("5. gün: 32 kat değerli!", "Day 5: worth 32x!"), "arms_up", "laugh",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["teyze_58", "evladım 5 lira versene"], ["selin.k", "kömür bize simit al"], ["burak_", "kanka bankacı mı oldun"]],
                                                         [["aunt.linda", "sweetie can you spare a dollar"], ["emma.y", "inky buy us pizza"], ["noah_", "bro are you a bank now"]]))]),
        S(stack(worth(10)), worth(10), T("10. GÜN", "DAY 10"), "10", T("Onuncu gün: yüz bin lira değerinde. Simitçi bütün tezgâhı bana sattı.", "Day ten: over twenty thousand dollars. The ice cream truck sold me the whole truck."),
          T("10. gün: 1.024 kat değerli!", "Day 10: worth 1,024x!"), "point", "surprised",
          [dict(type="notif", t0=0.4, app=T("Banka", "Bank"), text=T("Müdürümüz sizinle tanışmak için sabırsızlanıyor", "Our manager can't wait to meet you"))]),
        S(stack(worth(15)), worth(15), T("15. GÜN", "DAY 15"), "15", T("On beşinci gün: üç milyon lira değerinde. Bütün apartmanı satın aldım. Yönetici benim artık.", "Day fifteen: over six hundred thousand dollars. I bought our whole apartment building."),
          T("15. gün: apartmanı aldım!", "Day 15: I bought the building!"), "arms_up", "laugh",
          [dict(type="tweet", t0=0.4, text=T("Mahallenin en zengini artık harçlıkla geçinen bir çocuk.", "The richest person in town is now a kid living on an allowance."), likes=22000, y=330, **NEWS)]),
        S(stack(worth(20)), worth(20), T("20. GÜN", "DAY 20"), "20", T("Yirminci gün: yüz milyon lira değerinde. Ama dükkânlar kapanıyor. Kimse bir şey satamıyor.", "Day twenty: twenty million dollars of value. But stores are closing. Nobody can afford to sell anything."),
          T("20. gün: dükkânlar kapanıyor!", "Day 20: stores are closing!"), "hands_head", "worried",
          [dict(type="trend", t0=0.3, items=T(["#TersEnflasyon", "#KömürHerYeriAldı", "Dükkânlar Kapalı", "Veresiye Defteri"], ["#ReverseInflation", "#InkyOwnsEverything", "Stores Closed", "Allowance Billionaire"]))]),
        S(stack(worth(25)), worth(25), T("25. GÜN", "DAY 25"), "25", T("Yirmi beşinci gün: üç milyar lira değerinde. Ama elimde hâlâ aynı yüz liralık banknot var.", "Day twenty five: over six hundred million dollars of value. And I'm still holding the same twenty dollar bill."),
          T("25. gün: 33 milyon kat değerli!", "Day 25: worth 33 million x!"), "point", "surprised"),
        ],
       dict(big=T("PEKİ 30. GÜN?", "AND DAY 30?"), sub=T("En zengin mi olurum, yoksa...?", "Richest kid alive, or...?"), next_label=PREV,
            next=T("Her güldüğümde 1 yaş yaşlansaydım?", "What if I aged 1 year every time I laughed?"), cta=SUB,
            say=T("Peki otuzuncu gün dünyanın en zengini mi olurum, yoksa kimse bana bir şey satamaz mı? Yorumlara yaz, abone ol!", "So on day thirty, am I the richest kid alive, or will nobody sell me anything at all? Tell me in the comments, and subscribe!"),
            cap=T("Sence ne olur? Yorumlara yaz!", "What happens? Comment below!")),
       SMALL(tr), hx=470, base_value=stack(base), cam_min=2.2, cam_k=1.15, komur_x=0.55,
       unit=dict(suf=" TL") if tr else dict(pre="$"), note_col=[0.74, 0.5, 0.8] if tr else [0.55, 0.75, 0.5], sym="₺" if tr else "$")

    # ================================================================ #10 KOLAY GELSİN / THANK YOU (5 Oca)
    alt = lambda n: 0.01 * 2 ** (n - 1)       # n. sözde ulaşılan yükseklik (m)
    O = [{"kind": "house", "x": 9, "w": 6, "h": 8, "label": T("Ev (8 m)", "House")},
         {"kind": "building", "x": 20, "w": 12, "h": 42, "label": T("14 katlı apartman", "Apartment building")},
         {"kind": "tower", "x": 45, "w": 17, "h": 67, "label": "Galata Kulesi (67 m)"} if tr else {"kind": "skyscraper", "x": 120, "w": 60, "h": 443, "label": "Empire State Building"},
         {"kind": "cloud", "x": -900, "alt": 1500, "w": 1300, "minpx": 70},
         {"kind": "cloud", "x": 1500, "alt": 2100, "w": 1700, "minpx": 80},
         {"kind": "plane", "x": 3800, "alt": 10600, "w": 70, "minpx": 70, "label": T("Yolcu uçağı (10-11 km)", "Airliner (6-7 miles)")},
         {"kind": "line", "alt": 100000, "label": T("Uzayın sınırı (100 km)", "Edge of space (62 miles)")}]
    W_ = T("kolay gelsin", "thank you")
    ep("kolay_" + lang, lang, T("HER \"KOLAY GELSİN\"DE 2 KAT YÜKSEĞE UÇSAYDIM?", "WHAT IF EVERY \"THANK YOU\" MADE ME FLOAT 2X HIGHER?"), "fly",
       dict(label=T("BAŞLANGIÇ", "START"), pose="wave", expr="happy", amount=0.001,
            say=T("Her kolay gelsin dediğimde havaya yükseliyorum. İlki bir santim, sonra her seferinde iki katı!", "Every time I say thank you, I float into the air. The first one is less than half an inch, then it doubles every time!"),
            cap=T("Her \"kolay gelsin\" = 2 kat yükseğe!", "Every \"thank you\" = 2x higher!")),
       [S(K + alt(1), alt(1), T("1. SÖZ", "1ST"), "1", T("Bakkala kolay gelsin dedim. Bir santim yükseldim. Kimse fark etmedi.", "I said thank you to the cashier. I floated less than half an inch. Nobody noticed."),
          T("1. söz: 1 cm", "1st: 0.4 inches"), "point", "happy"),
        S(K + alt(8), alt(8), T("8. SÖZ", "8TH"), "8", T("Otobüs şoförüne, simitçiye, kapıcıya... Sekizinci sözde bir metreyi geçtim.", "The bus driver, the mail carrier, the lunch lady... By the eighth one I'm four feet off the ground."),
          T("8. söz: 1,28 m havadayım!", "8th: 4 feet in the air!"), "arms_up", "laugh",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["selin.k", "kömür uçuyor mu"], ["burak_", "kanka in aşağı"], ["teyze_58", "evladım ne terbiyeli çocuk"]],
                                                         [["emma.y", "is inky flying"], ["noah_", "bro come down"], ["aunt.linda", "what a polite young man"]]))]),
        S(K + alt(14), alt(14), T("14. SÖZ", "14TH"), "14", T("İnşaattaki ustaya da söyledim. On dördüncü söz: seksen iki metre. Galata Kulesi'nin tepesini geçtim!", "I thanked the crossing guard too. Fourteenth one: almost two hundred seventy feet. I'm looking down at the rooftops!"),
          T("14. söz: Galata'nın üstünde!", "14th: nearly 270 feet up!"), "hands_head", "surprised",
          [dict(type="tweet", t0=0.4, text=T("Galata Kulesi'nin üstünde nazik bir çocuk süzülüyor.", "A very polite kid is floating over downtown."), likes=19000, y=330, **NEWS)]),
        S(K + alt(18), alt(18), T("18. SÖZ", "18TH"), "18", T("Dilim alıştı, durduramıyorum. On sekizinci söz: bin üç yüz metre. Bulutların arasındayım.", "I can't stop saying it. Eighteenth one: almost a mile up. I'm in the clouds."),
          T("18. söz: bulutlardayım!", "18th: I'm in the clouds!"), "point", "worried"),
        S(K + alt(21), alt(21), T("21. SÖZ", "21ST"), "21", T("Pilota el salladım, kolay gelsin dedim. On kilometre yüksekteyim. Yolcu uçaklarıyla aynı yerde!", "I waved at a pilot and said thank you. Six and a half miles up. Right where airliners fly!"),
          T("21. söz: uçaklarla aynı yükseklik!", "21st: as high as airliners!"), "arms_up", "surprised",
          [dict(type="trend", t0=0.3, items=T(["#KolayGelsinÇocuk", "#KömürİnAşağı", "Uçan Çocuk", "Nezaket Rekoru"], ["#ThankYouKid", "#InkyComeDown", "Flying Kid", "Politeness Record"]))]),
        S(K + alt(24), alt(24), T("24. SÖZ", "24TH"), "24", T("Yirmi dördüncü söz: seksen dört kilometre. Gökyüzü kararıyor. Dünya'nın kıvrımını görüyorum.", "Twenty fourth: fifty two miles up. The sky is turning black. I can see the curve of the Earth."),
          T("24. söz: 84 km!", "24th: 52 miles!"), "hands_head", "scared"),
        ],
       dict(big=T("BİR KEZ DAHA DERSEM?", "ONE MORE TIME?"), sub=T("Sence nereye varırım?", "Where would I end up?"), next_label=PREV,
            next=T("Benim dışımda herkesin parası yarıya inseydi?", "What if everyone's money halved except mine?"), cta=SUB,
            say=T("Peki bir kez daha kolay gelsin dersem nereye varırım? Yorumlara yaz, abone ol!", "So if I say thank you one more time, where do I end up? Tell me in the comments, and subscribe!"),
            cap=T("Bir kez daha dersem? Yorumlara yaz!", "One more time? Comment below!")),
       O, hx=540, base_value=K + 0.001, cam_min=2.6, cam_k=1.25, fmt="alt", music="music/komiku_action_epic.mp3")

    # ================================================================ #11 HERKES LAG (6 Oca)
    ep("lag_" + lang, lang, T("BENİM DIŞIMDA HERKES HER GÜN 1 SANİYE GERİDEN GELSEYDİ?", "WHAT IF EVERYONE ELSE LAGGED 1 MORE SECOND EVERY DAY?"), "komur",
       dict(label=T("BAŞLANGIÇ", "START"), pose="wave", expr="happy", amount=0,
            say=T("Bugünden itibaren benim dışımda herkes her gün bir saniye daha geriden geliyor. Ben gerçek zamandayım!", "Starting today, everyone else lags one more second behind every day. I'm the only one in real time!"),
            cap=T("Herkes her gün 1 sn daha geride!", "Everyone lags 1 more second daily!")),
       [S(K, 1, T("1. GÜN", "DAY 1"), "1", T("Birinci gün: maçta golü herkesten bir saniye önce görüyorum. Erken sevindim, herkes bana bakıyor.", "Day one: I see every goal one second before everyone else. I cheered too early and everyone stared."),
          T("1. gün: 1 saniye önden!", "Day 1: 1 second ahead!"), "arms_up", "laugh"),
        S(K, 5, T("5. GÜN", "DAY 5"), "5", T("Beşinci gün: kantinde sıra hep benim. Herkes beş saniye sonra yetişiyor.", "Day five: I'm always first in the lunch line. Everyone shows up five seconds later."),
          T("5. gün: 5 saniye!", "Day 5: 5 seconds!"), "point", "happy",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["selin.k", "kömür nasıl hep önde"], ["burak_", "kanka hile mi"], ["teyze_58", "bu çocuk çok hızlı"]],
                                                         [["emma.y", "how is inky always first"], ["noah_", "bro is he hacking"], ["aunt.linda", "that boy is so fast"]]))]),
        S(K, 20, T("20. GÜN", "DAY 20"), "20", T("Yirminci gün: bir soru sorunca cevap yirmi saniye sonra geliyor. Sohbetler çok tuhaf.", "Day twenty: when I ask a question, the answer comes twenty seconds later. Conversations are so weird."),
          T("20. gün: 20 saniye gecikme!", "Day 20: 20 seconds of lag!"), "hands_head", "surprised",
          [dict(type="notif", t0=0.4, app=T("Mesajlar", "Messages"), text=T("Annem: yazıyor... yazıyor... yazıyor...", "Mom: typing... typing... typing..."))]),
        S(K, 60, T("60. GÜN", "DAY 60"), "60", T("Altmışıncı gün: tam bir dakika. Trafikte arabalar neredeyse kımıldamıyor gibi.", "Day sixty: a full minute. Cars in traffic look like they're barely moving."),
          T("60. gün: 1 dakika!", "Day 60: 1 minute!"), "point", "surprised",
          [dict(type="tweet", t0=0.4, text=T("Herkes bir çocuğun kendilerinden önce güldüğünü söylüyor.", "People say one kid always laughs at jokes before they're even told."), likes=17000, y=330, **NEWS)]),
        S(K, 180, T("180. GÜN", "DAY 180"), "180", T("Yüz sekseninci gün: üç dakika. Şehir bana yavaş çekim bir film gibi geliyor.", "Day one hundred eighty: three minutes. The whole city feels like a slow motion movie."),
          T("180. gün: 3 dakika!", "Day 180: 3 minutes!"), "hands_head", "worried",
          [dict(type="trend", t0=0.3, items=T(["#KömürÖnde", "#HerkesLag", "Yavaş Çekim", "Gecikme Rekoru"], ["#InkyIsAhead", "#EveryoneLags", "Slow Motion", "Lag Record"]))]),
        S(K, 365, T("1 YIL", "1 YEAR"), T("1yıl", "1y"), T("Bir yıl: altı dakikayı geçti. Konuşunca kimse cevap vermiyor. Sokakta sanki tek başımayım.", "One year: over six minutes. When I talk, nobody answers in time. It feels like I'm alone on the street."),
          T("1 yıl: 365 saniye!", "1 year: 365 seconds!"), "point", "scared"),
        ],
       dict(big=T("PEKİ 10 YIL SONRA?", "AND IN 10 YEARS?"), sub=T("Dünyada yalnız mı kalırım?", "Will I be alone in the world?"), next_label=PREV,
            next=T("Her \"kolay gelsin\"de 2 kat yükseğe uçsaydım?", "What if every \"thank you\" made me float 2x higher?"), cta=SUB,
            say=T("Peki on yıl sonra dünyada yalnız mı kalırım? Yorumlara yaz, abone ol!", "So in ten years, will I be all alone in the world? Tell me in the comments, and subscribe!"),
            cap=T("Yalnız mı kalırım? Yorumlara yaz!", "Will I be alone? Comment below!")),
       SMALL(tr), hx=540, base_value=K, cam_min=2.6, cam_k=1.0, unit=dict(suf=T(" SN", " SEC")), music="music/holizna_tension_in_the_air.mp3")
