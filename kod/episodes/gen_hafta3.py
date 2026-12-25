#!/usr/bin/env python3
"""25 Ara 2026 haftalık hazırlık: onaylı #14, #16, #9, #8, #18, #17 için TR+EN Shorts JSON'ları.
Kullanım: python3 episodes/gen_hafta3.py -> episodes/<id>_tr.json / _en.json. render_hero.py ile render edilir.
Doğrulanan bilgiler (25 Ara 2026):
 - Göbekli Tepe anıtsal yapıları MÖ ~9.600-8.200 (UNESCO 1572) -> ~11.600 yıl önce.
 - Homo sapiens'in bilinen en eski fosilleri ~300.000 yıl (Jebel Irhoud, Max Planck / Nature 2017).
 - Yetişkin erkek toplam akciğer kapasitesi ~6 L (Wikipedia "Lung volumes" tablosu 6,0 L).
 - Olimpik havuz en az 50x25x2 m = 2.500 m³. Hindenburg gaz hacmi 200.000 m³ (airships.net).
 - Eyfel Kulesi toplam 10.100 t, metal iskelet 7.300 t (toureiffel.paris).
 - 2026 net asgari ücret 28.075,50 TL (gen_ya2.py notu).
Hepsi: sonu söylenmez, son aşamadan sonra soru sorulur."""
import json, math, os

D = os.path.dirname(os.path.abspath(__file__))

def ep(id_, lang, title, hero, hook, stages, end, objects, **kw):
    e = dict(id=id_, lang=lang, title=title, music=kw.pop("music", "music/holizna_make_funk.mp3"), hero=hero,
             voice=0, speed=1.3, fmt="amount", hook=hook, stages=stages, end=end, objects=objects)
    e.update(kw)
    json.dump(e, open(os.path.join(D, id_ + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("yazıldı", id_, len(stages), "aşama")

def S(value, amount, label, short, say, cap, pose="point", expr="happy", social=None, **kw):
    d = dict(value=value, amount=amount, label=label, short=short, pose=pose, expr=expr, kexpr=expr, say=say, cap=cap)
    if social:
        d["social"] = social
    d.update(kw)
    return d

def objs(tr):
    return [
        {"kind": "house", "x": 9, "w": 6, "h": 8, "label": "Ev (8 m)" if tr else "House"},
        {"kind": "building", "x": 20, "w": 12, "h": 42, "label": "14 katlı apartman" if tr else "Apartment building"},
        {"kind": "tower", "x": 45, "w": 17, "h": 67, "label": "Galata Kulesi (67 m)"} if tr else
        {"kind": "skyscraper", "x": 60, "w": 40, "h": 150, "label": "Office tower"},
        {"kind": "cloud", "x": -900, "alt": 1500, "w": 1300, "minpx": 70},
        {"kind": "cloud", "x": 1500, "alt": 2100, "w": 1700, "minpx": 80},
    ]
SMALL = lambda tr: [{"kind": "house", "x": 4.5, "w": 6, "h": 8, "label": "Evimiz" if tr else "Our house"},
                    {"kind": "cloud", "x": -900, "alt": 1500, "w": 1300, "minpx": 70}]

for lang in ("tr", "en"):
    tr = lang == "tr"
    T = (lambda a, b: a if tr else b)
    PREV = T("ÖNCEKİ VİDEO:", "PREVIOUS SHORT:")
    SUB = T("ABONE OL", "SUBSCRIBE")

    # ================================================================ #14 EVRİM (26 Ara)
    K = 1.75
    ep("evrim_" + lang, lang, T("HER UYUDUĞUMDA 10.000 YIL EVRİMLEŞSEYDİM?", "WHAT IF I EVOLVED 10,000 YEARS EVERY TIME I SLEPT?"), "evo",
       dict(label=T("BAŞLANGIÇ", "START"), pose="wave", expr="happy", amount=0,
            say=T("Her uyuduğumda vücudum on bin yıl evrimleşiyor. Kısa bir şekerleme bile sayılıyor!", "Every time I fall asleep, my body evolves ten thousand years. Even a quick nap counts!"),
            cap=T("Her uyku = 10.000 yıl evrim!", "Every sleep = 10,000 years of evolution!")),
       [S(K, 1e4, T("1. UYKU", "SLEEP 1"), "1", T("Dolmuşta uyuyakaldım. Uyandığımda kulaklarım sivrilmişti. Göbekli Tepe yapılalı da aşağı yukarı bu kadar zaman geçti!", "I dozed off on the bus. When I woke up, my ears were pointy. That's about how long ago people first started farming!"),
          T("1. uyku: 10.000 yıl. Kulaklarım sivrildi!", "Sleep 1: 10,000 years. Pointy ears!"), "hands_head", "surprised", evo=1,
          social=[dict(type="comment", t0=0.2, gap=0.8, msgs=T([["selin.k", "kulakların ne oldu"], ["burak_", "elf mi oldun"], ["teyze_58", "oğlum şapka tak"]],
                                                                 [["emma.y", "what happened to your ears"], ["noah_", "are you an elf now"], ["aunt.linda", "sweetie wear a hat"]]))]),
        S(K, 3e4, T("3. UYKU", "SLEEP 3"), "3", T("Öğle uykusundan sonra karanlıkta kedi gibi görebiliyorum. Elektrik kesildi, bir tek ben rahatım.", "After my afternoon nap, I can see in the dark like a cat. The power went out and I'm the only one who doesn't care."),
          T("3. uyku: 30.000 yıl. Gece görüşü!", "Sleep 3: 30,000 years. Night vision!"), "point", "laugh", evo=2),
        S(K, 5e4, T("5. UYKU", "SLEEP 5"), "5", T("Derste kestirdim. Boynumda solungaç çıktı! Artık havuzda dakikalarca su altında kalabiliyorum.", "I fell asleep in class. Now I have gills on my neck! I can stay underwater in the pool for minutes."),
          T("5. uyku: 50.000 yıl. Solungaç çıktı!", "Sleep 5: 50,000 years. I grew gills!"), "hands_head", "scared", evo=3,
          social=[dict(type="notif", t0=0.4, app=T("Okul", "School"), text=T("Öğretmeniniz velinizle acilen görüşmek istiyor", "Your teacher would like to meet with your parents. Urgently."))]),
        S(K, 1e5, T("10. UYKU", "SLEEP 10"), "10", T("Akşam dizi izlerken uyuyakaldım. Alnımda üçüncü bir göz açıldı. Anneannem beni tanıyamadı.", "I fell asleep watching TV with my family. A third eye opened on my forehead. My grandma didn't recognize me."),
          T("10. uyku: 100.000 yıl. Üçüncü göz!", "Sleep 10: 100,000 years. A third eye!"), "point", "surprised", evo=4,
          social=[dict(type="tweet", t0=0.4, user=T("Mahalle Haberleri", "Local News"), handle=T("@mahallehaber", "@localnews"),
                       text=T("Mahallemizde üç gözlü, solungaçlı bir çocuk görüldü. Bilim insanları yolda.", "A kid with three eyes and gills was spotted in our neighborhood. Scientists are on the way."), likes=19000, y=330)]),
        S(K, 2e5, T("20. UYKU", "SLEEP 20"), "20", T("Yirminci uyku: iki yüz bin yıl. Bilim insanları beni uyutmamak için bütün gece kahve içiriyor.", "Sleep twenty: two hundred thousand years. Scientists keep giving me coffee all night so I won't fall asleep."),
          T("20. uyku: 200.000 yıl. Uyumam yasak!", "Sleep 20: 200,000 years. I'm not allowed to sleep!"), "hands_head", "worried", evo=4,
          social=[dict(type="trend", t0=0.3, items=T(["#KömürUyumasın", "#EvrimÇocuk", "Üçüncü Göz", "Kahve Stoku"], ["#DontLetInkySleep", "#EvolutionKid", "Third Eye", "Coffee Shortage"]))]),
        S(K, 3e5, T("30. UYKU", "SLEEP 30"), "30", T("Otuzuncu uyku: üç yüz bin yıl. Bu, insan türünün bilinen bütün geçmişi kadar! Antenlerim bile çıktı.", "Sleep thirty: three hundred thousand years. That's as long as our whole species has existed! I even grew antennas."),
          T("30. uyku: 300.000 yıl. İnsanlığın bütün tarihi kadar!", "Sleep 30: 300,000 years. As long as humans have existed!"), "arms_up", "surprised", evo=5),
        ],
       dict(big=T("PEKİ BU GECE UYURSAM?", "AND IF I SLEEP TONIGHT?"), sub=T("Sabah ne olarak uyanırım?", "What will I wake up as?"), next_label=PREV,
            next=T("Her saniye %1 daha radyoaktif olsaydım?", "What if I got 1% more radioactive every second?"), cta=SUB,
            say=T("Peki bu gece yatağa girersem sabah ne olarak uyanırım? Tahminini yorumlara yaz, abone ol!", "So if I go to bed tonight, what will I wake up as? Tell me in the comments, and subscribe!"),
            cap=T("Sabah ne olarak uyanırım? Yorumlara yaz!", "What will I wake up as? Comment below!")),
       SMALL(tr), hx=540, base_value=K, cam_min=2.6, cam_k=1.0, unit=dict(suf=T(" YIL", " YEARS")), music="music/komiku_tension.mp3")

    # ================================================================ #16 SINAV (27 Ara)
    ep("sinav_" + lang, lang, T("SINAVDAKİ HER YANLIŞIM GERÇEK OLSAYDI?", "WHAT IF EVERY WRONG ANSWER BECAME TRUE?"), "komur",
       dict(label=T("SINAV BAŞLADI", "TEST STARTS"), pose="wave", expr="happy", amount=0,
            say=T("Deneme sınavındayım. Ama bugün yanlış yazdığım her cevap gerçek oluyor!", "I'm taking a big test. But today, every wrong answer I write comes true!"),
            cap=T("Yanlış yazdığım her cevap gerçek oluyor!", "Every wrong answer I write comes true!")),
       [S(K, 1, T("1. YANLIŞ", "WRONG 1"), "1", T("Türkiye'nin başkenti İstanbul yazdım. Meclis vapura binip Boğaz'a taşındı!", "I wrote that the capital of the United States is New York. Congress packed up and moved to Times Square!"),
          T("Başkent: İstanbul. Meclis vapurla taşındı!", "Capital: New York. Congress moved to Times Square!"), "hands_head", "surprised",
          [dict(type="notif", t0=0.4, app=T("Haber", "News"), text=T("Son dakika: TBMM vapurla İstanbul'a taşınıyor", "Breaking: Congress is moving to New York City"))]),
        S(K, 2, T("2. YANLIŞ", "WRONG 2"), "2", T("Su elli derecede kaynar yazdım. Artık hiçbir evde çay düzgün demlenmiyor.", "I wrote that water boils at fifty degrees. Now nobody's pasta cooks right anymore."),
          T("Su 50 derecede kaynıyor. Çaylar demlenmiyor!", "Water boils at 50 degrees. Pasta won't cook!"), "point", "worried",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["selin.k", "çayım neden su gibi"], ["burak_", "annem çok sinirli"], ["teyze_58", "kim yaptı bunu"]],
                                                         [["emma.y", "why is my pasta crunchy"], ["noah_", "my mom is so mad"], ["aunt.linda", "who did this"]]))]),
        S(K, 3, T("3. YANLIŞ", "WRONG 3"), "3", T("Galata Kulesi üç metre yazdım. Kule bir anda küçüldü, turistler büyüteçle arıyor.", "I wrote that the Statue of Liberty is three feet tall. Now tourists need a magnifying glass to find it."),
          T("Kule 3 metreye indi!", "The statue is now 3 feet tall!"), "hands_head", "laugh",
          [dict(type="tweet", t0=0.4, user=T("Gezgin Ayşe", "Travel Amy"), handle=T("@gezginayse", "@travelamy"),
                text=T("Galata Kulesi'nin önündeyim ama kuleyi bulamıyorum. Yerde minik bir şey var.", "I'm standing right in front of the Statue of Liberty and I can't find it. There's a tiny thing on the ground."), likes=22000, y=330)]),
        S(K, 4, T("4. YANLIŞ", "WRONG 4"), "4", T("Bir yılda on iki gün var yazdım. Yılbaşı her hafta geliyor, herkes yorgun.", "I wrote that a year has twelve days. Now New Year's comes every week and everyone is exhausted."),
          T("1 yıl = 12 gün. Her hafta yılbaşı!", "1 year = 12 days. New Year's every week!"), "arms_up", "laugh",
          [dict(type="trend", t0=0.3, items=T(["#YineYılbaşı", "#SınavıDurdurun", "Mini Kule", "Demlenmeyen Çay"], ["#NewYearAgain", "#StopTheTest", "Tiny Statue", "Crunchy Pasta"]))]),
        S(K, 5, T("5. YANLIŞ", "WRONG 5"), "5", T("Öğretmen kağıdımı almak için koşuyor. Sınıf panikte. Ama daha son soru kaldı.", "My teacher is running to grab my paper. The whole class is panicking. But there's still one question left."),
          T("Öğretmen kağıdı geri istiyor!", "The teacher wants my paper back!"), "hands_head", "scared"),
        S(K, 5, T("SON SORU", "LAST QUESTION"), "?", T("Son soru: Dünya'nın şekli nedir? Kalemim titriyor.", "Last question: what is the shape of the Earth? My pencil is shaking."),
          T("Son soru: Dünya'nın şekli nedir?", "Last question: what shape is the Earth?"), "point", "scared"),
        ],
       dict(big=T("NE YAZMALIYIM?", "WHAT SHOULD I WRITE?"), sub=T("Sence ne yazmalıyım?", "What should I write?"), next_label=PREV,
            next=T("Her uyuduğumda 10.000 yıl evrimleşseydim?", "What if I evolved 10,000 years every time I slept?"), cta=SUB,
            say=T("Sence ne yazmalıyım? Cevabını yorumlara yaz, abone ol!", "What should I write? Tell me in the comments, and subscribe!"),
            cap=T("Sence ne yazmalıyım? Yorumlara yaz!", "What should I write? Comment below!")),
       SMALL(tr), hx=540, base_value=K, cam_min=2.6, cam_k=1.0, unit=dict(suf=T(" YANLIŞ", " WRONG")), amount_lin=True, music="music/bartmann_tick_tick_boom.mp3")

    # ================================================================ #9 CİĞER (28 Ara)
    rad = lambda L: (3 * L / 1000 / (4 * math.pi)) ** (1 / 3)   # litre -> küre yarıçapı (m)
    vol = lambda d: 6 * 2 ** (d - 1)                             # litre
    gal = lambda L: L / 3.785
    A = (lambda d: vol(d)) if tr else (lambda d: gal(vol(d)))
    ep("ciger_" + lang, lang, T("CİĞERLERİM HER GÜN 2 KAT BÜYÜSEYDİ?", "WHAT IF MY LUNGS DOUBLED EVERY DAY?"), "breath",
       dict(label=T("1. GÜN", "DAY 1"), pose="wave", expr="happy", amount=A(1),
            say=T("Bir yetişkinin ciğerleri yaklaşık altı litre hava alır. Benimkiler her gün iki katına çıkıyor!", "Adult lungs hold about six liters of air. That's about a gallon and a half. Mine double every single day!"),
            cap=T("Ciğerlerim: 6 litre. Her gün 2 katı!", "My lungs: 1.6 gallons. Doubling every day!")),
       [S(rad(vol(5)), A(5), T("5. GÜN", "DAY 5"), "5", T("Beşinci gün: doksan altı litre. Doğum günündeki bütün balonları tek nefeste şişirdim.", "Day five: twenty five gallons. I blew up every balloon at the birthday party in one breath."),
          T("5. gün: 96 litre. Balonlar tek nefeste!", "Day 5: 25 gallons. Every balloon in one breath!"), "arms_up", "laugh"),
        S(rad(vol(10)), A(10), T("10. GÜN", "DAY 10"), "10", T("Onuncu gün: üç bin litre. Derin nefes alınca sınıftaki kağıtlar bana doğru uçuyor.", "Day ten: eight hundred gallons. When I take a deep breath, every paper in class flies toward me."),
          T("10. gün: 3.072 litre!", "Day 10: 812 gallons!"), "point", "surprised",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["selin.k", "defterim nereye gitti"], ["burak_", "kanka nefes alma"], ["teyze_58", "perdeler uçtu"]],
                                                         [["emma.y", "where did my homework go"], ["noah_", "bro stop breathing"], ["aunt.linda", "my curtains flew away"]]))]),
        S(rad(vol(15)), A(15), T("15. GÜN", "DAY 15"), "15", T("On beşinci gün: doksan sekiz bin litre. Tek nefesle bir saat su altında kalıyorum.", "Day fifteen: twenty six thousand gallons. I can stay underwater for an hour on one breath."),
          T("15. gün: 98.304 litre!", "Day 15: 25,972 gallons!"), "arms_up", "surprised",
          [dict(type="notif", t0=0.4, app=T("Dalış Kulübü", "Dive Club"), text=T("Sizi takımımıza almak istiyoruz!", "We'd love to have you on our team!"))]),
        S(rad(vol(20)), A(20), T("20. GÜN", "DAY 20"), "20", T("Yirminci gün: üç milyon litre. Tek nefesim bir olimpik yüzme havuzundan büyük!", "Day twenty: over eight hundred thousand gallons. One breath is bigger than an Olympic swimming pool!"),
          T("20. gün: Olimpik havuzdan büyük!", "Day 20: bigger than an Olympic pool!"), "hands_head", "surprised",
          [dict(type="tweet", t0=0.4, user=T("Mahalle Haberleri", "Local News"), handle=T("@mahallehaber", "@localnews"),
                text=T("Bir çocuk her nefes aldığında sokaktaki ağaçlar eğiliyor.", "Every time one kid breathes in, the trees on our street bend toward the kid."), likes=17000, y=330)]),
        S(rad(vol(23)), A(23), T("23. GÜN", "DAY 23"), "23", T("Yirmi üçüncü gün: on olimpik havuz dolusu hava. Ben nefes alınca bütün mahallede rüzgâr çıkıyor.", "Day twenty three: ten Olympic pools of air. When I breathe in, the whole town gets windy."),
          T("23. gün: 10 olimpik havuz!", "Day 23: 10 Olympic pools!"), "point", "worried",
          [dict(type="trend", t0=0.3, items=T(["#NefesimiTut", "#KömürRüzgarı", "Uçan Şemsiyeler", "Ciğer Rekoru"], ["#HoldYourBreath", "#InkyWind", "Flying Umbrellas", "Lung Record"]))]),
        S(rad(vol(26)), A(26), T("26. GÜN", "DAY 26"), "26", T("Yirmi altıncı gün: iki yüz bin metreküp. Dev Hindenburg zeplininin içindeki bütün gaz kadar!", "Day twenty six: fifty three million gallons. As much gas as the giant Hindenburg airship held!"),
          T("26. gün: Hindenburg zeplini kadar!", "Day 26: as much as the Hindenburg!"), "hands_head", "scared"),
        ],
       dict(big=T("PEKİ 30. GÜN?", "AND DAY 30?"), sub=T("Sence ne olur?", "What do you think happens?"), next_label=PREV,
            next=T("Sınavdaki her yanlışım gerçek olsaydı?", "What if every wrong answer became true?"), cta=SUB,
            say=T("Peki otuzuncu gün ne olur? Tahminini yorumlara yaz, abone ol!", "So what happens on day thirty? Tell me in the comments, and subscribe!"),
            cap=T("30. gün ne olur? Yorumlara yaz!", "What happens on day 30? Comment below!")),
       objs(tr), hx=560, base_value=rad(6), cam_min=2.6, cam_k=2.4, komur_x=-0.6,
       unit=dict(suf=T(" LİTRE", " GAL")), music="music/komiku_action_epic.mp3")

    # ================================================================ #8 LAF SOKMA (29 Ara)
    note = (lambda a: a / 100 * 0.0001) if tr else (lambda a: a / 100 * 0.000109)   # 100'lük banknot yığını (m)
    ep("laf_" + lang, lang, T("HER LAF SOKULDUĞUNDA 100 TL KAZANSAYDIM?", "WHAT IF I GOT $100 EVERY TIME SOMEONE INSULTED ME?"), "money",
       dict(label=T("BAYRAM SABAHI", "THANKSGIVING"), pose="wave", expr="happy", amount=0,
            say=T("Bugün bayram ziyaretine gidiyoruz. Ve bana her laf sokulduğunda yüz lira kazanıyorum!", "Today is family dinner. And every time someone takes a shot at me, I get a hundred dollars!"),
            cap=T("Her laf = 100 TL!", "Every insult = $100!")),
       [S(note(100), 100, T("1. LAF", "INSULT 1"), "1", T("Kapıda ilk laf geldi: Kilo mu aldın sen? Yüz lira!", "First one at the door: Did you gain weight? A hundred bucks!"),
          T("\"Kilo mu aldın?\" +100 TL", "\"Did you gain weight?\" +$100"), "point", "surprised"),
        S(note(800), 800, T("8. LAF", "INSULT 8"), "8", T("Sofraya oturduk: Ne zaman evleniyorsun? Hâlâ o işte misin? Sekiz yüz lira oldu bile!", "We sat down to eat: When are you getting married? Still at that job? That's eight hundred already!"),
          T("Sofrada 8 laf: 800 TL!", "8 at the table: $800!"), "arms_up", "laugh",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["teyze_58", "ben sadece sordum"], ["selin.k", "bizim teyze de aynı"], ["burak_", "kanka zengin oldun"]],
                                                         [["aunt.linda", "i was just asking"], ["emma.y", "my aunt says the same thing"], ["noah_", "bro you're rich"]]))]),
        S(note(3000), 3000, T("30. LAF", "INSULT 30"), "30", T("Komşu teyze de geldi. Akşama kadar otuz laf! Üç bin lira.", "The neighbors came over too. Thirty insults before dessert! Three thousand dollars."),
          T("Akşama kadar 30 laf: 3.000 TL!", "30 before dessert: $3,000!"), "point", "laugh",
          [dict(type="notif", t0=0.4, app="Banka" if tr else "Bank", text=T("Hesabınıza 100 TL yatırıldı. Hesabınıza 100 TL yatırıldı...", "$100 deposited. $100 deposited. $100 deposited..."))]),
        S(note(30000), 30000, T("BAYRAM BOYU", "THE HOLIDAYS"), T("bayram", "hol."), T("Bayram boyunca üç yüz laf: otuz bin lira. Asgari ücretten fazla!", "All holiday season: three hundred insults. Thirty thousand dollars!"),
          T("300 laf: 30.000 TL. Asgari ücretten fazla!", "300 insults: $30,000!"), "arms_up", "surprised",
          [dict(type="tweet", t0=0.4, user=T("Mahalle Haberleri", "Local News"), handle=T("@mahallehaber", "@localnews"),
                text=T("Bir çocuk akrabalarına 'biraz daha laf sokun' diye yalvarıyor.", "Local kid is begging relatives to roast him harder."), likes=21000, y=330)]),
        S(note(365000), 365000, T("1 YIL", "1 YEAR"), T("1yıl", "1y"), T("Bir yıl: üç bin altı yüz elli laf. Üç yüz altmış beş bin lira! Artık akrabalarımı ben ziyaret ediyorum.", "One year: three thousand six hundred fifty insults. Three hundred sixty five thousand dollars! Now I visit my relatives every day."),
          T("1 yıl: 365.000 TL!", "1 year: $365,000!"), "hands_head", "laugh",
          [dict(type="trend", t0=0.3, items=T(["#LafSokTeyze", "#KömürZengin", "Bayram Ziyareti", "Ne Zaman Evleniyorsun"], ["#RoastInky", "#InkyIsRich", "Family Dinner", "When Are You Getting Married"]))]),
        S(note(365000), 365000, T("SÜRPRİZ", "PLOT TWIST"), "?", T("Ama bir şey fark ettim. Bana en çok laf sokan kişi bambaşka biri çıktı.", "But then I noticed something. The person who insulted me the most wasn't who I expected."),
          T("En çok laf sokan kim?", "Who insulted me the most?"), "point", "worried"),
        ],
       dict(big=T("SENCE KİM?", "WHO DO YOU THINK?"), sub=T("Sana en çok kim laf sokar?", "Who roasts you the most?"), next_label=PREV,
            next=T("Ciğerlerim her gün 2 kat büyüseydi?", "What if my lungs doubled every day?"), cta=SUB,
            say=T("Sence en çok laf sokan kim? Sana en çok kim laf sokar? Yorumlara yaz, abone ol!", "Who do you think it was? And who roasts you the most? Tell me in the comments, and subscribe!"),
            cap=T("Sana en çok kim laf sokar? Yorumlara yaz!", "Who roasts you the most? Comment below!")),
       SMALL(tr), hx=470, base_value=0.0001, cam_min=2.2, cam_k=1.15, komur_x=0.55,
       unit=dict(suf=" TL") if tr else dict(pre="$"), note_col=[0.55, 0.7, 0.85] if tr else [0.55, 0.75, 0.5], sym="₺" if tr else "$")

    # ================================================================ #18 HERKES DAHİ (30 Ara önerisi)
    iq = lambda d: 100 * 2 ** d
    brain = lambda d: 1.75 + 0.14 * d
    ep("dahi_" + lang, lang, T("BENİM DIŞIMDA HERKES HER GÜN 2 KAT ZEKİLEŞSEYDİ?", "WHAT IF EVERYONE GOT 2X SMARTER EVERY DAY EXCEPT ME?"), "crowd",
       dict(label=T("BAŞLANGIÇ", "START"), pose="wave", expr="happy", amount=100,
            say=T("Bugünden itibaren benim dışımda herkesin zekâsı her gün iki katına çıkıyor. Ben olduğum gibi kalıyorum.", "Starting today, everyone's intelligence doubles every day. Everyone except me."),
            cap=T("Herkes her gün 2 kat zeki. Ben hariç!", "Everyone doubles every day. Except me!")),
       [S(brain(1), iq(1), T("1. GÜN", "DAY 1"), "1", T("Birinci gün: sınıf matematik sınavını beş dakikada bitirdi. Ben daha adımı yazıyorum.", "Day one: my whole class finished the math test in five minutes. I'm still writing my name."),
          T("1. gün: sınav 5 dakikada bitti!", "Day 1: test done in 5 minutes!"), "hands_head", "surprised"),
        S(brain(3), iq(3), T("3. GÜN", "DAY 3"), "3", T("Üçüncü gün: simitçi tezgâhına formül çiziyor. Bana para üstünü ışık hızıyla hesaplıyor.", "Day three: the hot dog guy is writing equations on his cart. He calculates my change faster than I can blink."),
          T("3. gün: simitçi formül çiziyor!", "Day 3: the hot dog guy does physics!"), "point", "surprised",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["selin.k", "kuantum çok basit aslında"], ["burak_", "kömür neden anlamıyor"], ["teyze_58", "örgüyle robot yaptım"]],
                                                         [["emma.y", "quantum physics is actually easy"], ["noah_", "why doesn't inky get it"], ["aunt.linda", "i knitted a robot"]]))]),
        S(brain(7), iq(7), T("7. GÜN", "DAY 7"), "7", T("Yedinci gün: anneannem örgü şişleriyle robot yaptı. Robot bile benden zeki.", "Day seven: my grandma built a robot out of knitting needles. Even the robot is smarter than me."),
          T("7. gün: anneannem robot yaptı!", "Day 7: grandma built a robot!"), "hands_head", "laugh",
          [dict(type="notif", t0=0.4, app=T("Aile Grubu", "Family Chat"), text=T("Anneanne: Robotumuz bulaşıkları yıkadı ve bir roman yazdı", "Grandma: our robot did the dishes and wrote a novel"))]),
        S(brain(12), iq(12), T("12. GÜN", "DAY 12"), "12", T("On ikinci gün: apartman yöneticisi Boğaz'a uçan bir köprü kurdu. Ben hâlâ asansörün düğmesini arıyorum.", "Day twelve: our building manager built a flying bridge across town. I'm still looking for the elevator button."),
          T("12. gün: uçan köprü kuruldu!", "Day 12: a flying bridge!"), "point", "worried",
          [dict(type="tweet", t0=0.4, user=T("Mahalle Haberleri", "Local News"), handle=T("@mahallehaber", "@localnews"),
                text=T("Şehirde trafik bitti. Herkes ışınlanmayı öğrendi.", "Traffic is over. Everyone in town learned how to teleport."), likes=23000, y=330)]),
        S(brain(20), iq(20), T("20. GÜN", "DAY 20"), "20", T("Yirminci gün: kimse benim dilimi anlamıyor. Herkes sayılarla konuşuyor. Dünyada normal kalan tek kişi benim.", "Day twenty: nobody understands me anymore. Everyone talks in numbers. I'm the only normal person left on Earth."),
          T("20. gün: tek normal kişi benim!", "Day 20: I'm the only normal one left!"), "hands_head", "scared",
          [dict(type="trend", t0=0.3, items=T(["#SonNormalİnsan", "#KömürüKoruyalım", "Işınlanma", "IQ Bir Milyon"], ["#LastNormalHuman", "#ProtectInky", "Teleporting", "IQ 100 Million"]))]),
        S(brain(25), iq(25), T("25. GÜN", "DAY 25"), "25", T("Yirmi beşinci gün: kapıma dahiler geldi. Benimle ne yapacaklarını tartışıyorlar.", "Day twenty five: a group of geniuses showed up at my door. They're arguing about what to do with me."),
          T("25. gün: dahiler kapıda!", "Day 25: the geniuses are at my door!"), "point", "scared"),
        ],
       dict(big=T("PEKİ 30. GÜN?", "AND DAY 30?"), sub=T("Dünya bana ne yapacak?", "What will the world do with me?"), next_label=PREV,
            next=T("Her laf sokulduğunda 100 TL kazansaydım?", "What if I got $100 every time someone insulted me?"), cta=SUB,
            say=T("Peki otuzuncu gün dünya bana ne yapacak? Tahminini yorumlara yaz, abone ol!", "So on day thirty, what will the world do with me? Tell me in the comments, and subscribe!"),
            cap=T("Dünya bana ne yapacak? Yorumlara yaz!", "What will the world do with me? Comment below!")),
       SMALL(tr), hx=430, base_value=1.75, cam_min=2.6, cam_k=1.15, komur_x=1.1, unit=dict(pre="IQ "), music="music/holizna_tension_in_the_air.mp3")

    # ================================================================ #17 ÇANTA (31 Ara önerisi)
    kg = lambda d: 3 * 2 ** (d - 1)
    size = lambda m: 0.45 * (m / 3) ** (1 / 3)
    lb = lambda k: k * 2.20462
    M = (lambda d: kg(d)) if tr else (lambda d: lb(kg(d)))
    ep("canta_" + lang, lang, T("OKUL ÇANTAM HER GÜN 2 KAT AĞIRLAŞSAYDI?", "WHAT IF MY BACKPACK GOT 2X HEAVIER EVERY DAY?"), "bag",
       dict(label=T("1. GÜN", "DAY 1"), pose="wave", expr="happy", amount=M(1),
            say=T("Okul çantam üç kilo. Ama her gün iki kat ağırlaşıyor, ve onu taşımak zorundayım!", "My backpack weighs about seven pounds. But it gets twice as heavy every day, and I still have to carry it!"),
            cap=T("Çantam 3 kg. Her gün 2 katı!", "My backpack: 7 lb. Doubling every day!")),
       [S(size(kg(4)), M(4), T("4. GÜN", "DAY 4"), "4", T("Dördüncü gün: yirmi dört kilo. Servis şoförü çantayı görünce homurdanmaya başladı.", "Day four: fifty three pounds. The bus driver groans every time he sees me."),
          T("4. gün: 24 kg!", "Day 4: 53 lb!"), "hands_head", "worried"),
        S(size(kg(7)), M(7), T("7. GÜN", "DAY 7"), "7", T("Yedinci gün: yüz doksan iki kilo. Merdivenler her adımda gıcırdıyor.", "Day seven: four hundred twenty pounds. The stairs creak with every step."),
          T("7. gün: 192 kg. Merdivenler gıcırdıyor!", "Day 7: 423 lb. The stairs are creaking!"), "point", "surprised",
          [dict(type="comment", t0=0.2, gap=0.8, msgs=T([["selin.k", "içinde ne var"], ["burak_", "kanka tuğla mı taşıyorsun"], ["teyze_58", "oğlum belin"]],
                                                         [["emma.y", "what is in there"], ["noah_", "bro are you carrying bricks"], ["aunt.linda", "sweetie your back"]]))]),
        S(size(kg(10)), M(10), T("10. GÜN", "DAY 10"), "10", T("Onuncu gün: bin beş yüz kilo. Bir otomobil kadar! Okul bahçesinde derin izler bırakıyorum.", "Day ten: over three thousand pounds. As heavy as a car! I'm leaving deep tracks across the schoolyard."),
          T("10. gün: 1.536 kg. Bir araba kadar!", "Day 10: 3,386 lb. As heavy as a car!"), "hands_head", "scared",
          [dict(type="notif", t0=0.4, app=T("Okul", "School"), text=T("Okul bahçesinde yeni çukurlar oluştu. Öğrenciler dikkatli olsun.", "New holes have appeared in the schoolyard. Students, please be careful."))]),
        S(size(kg(13)), M(13), T("13. GÜN", "DAY 13"), "13", T("On üçüncü gün: on iki ton. İki fil kadar! Metrobüse binince bütün araç eğildi.", "Day thirteen: thirteen and a half tons. Like two elephants! When I got on the city bus, the whole bus tipped over."),
          T("13. gün: 12 ton. İki fil kadar!", "Day 13: 13.5 tons. Like two elephants!"), "point", "scared",
          [dict(type="tweet", t0=0.4, user=T("Mahalle Haberleri", "Local News"), handle=T("@mahallehaber", "@localnews"),
                text=T("Bir öğrenci yüzünden metrobüs seferleri durdu.", "City buses stopped running because of one student's backpack."), likes=20000, y=330)]),
        S(size(kg(17)), M(17), T("17. GÜN", "DAY 17"), "17", T("On yedinci gün: yüz doksan altı ton. Dev bir mavi balina kadar! Köprüden geçmeme izin vermiyorlar.", "Day seventeen: over two hundred tons. Like a giant blue whale! They won't let me cross the bridge."),
          T("17. gün: 197 ton. Mavi balina kadar!", "Day 17: 216 tons. Like a blue whale!"), "hands_head", "worried",
          [dict(type="trend", t0=0.3, items=T(["#ÇantaYasağı", "#KömürGeçemez", "Köprü Kapandı", "Ödev Ağırlığı"], ["#BackpackBan", "#InkyCantCross", "Bridge Closed", "Too Much Homework"]))]),
        S(size(kg(23)), M(23), T("23. GÜN", "DAY 23"), "23", T("Yirmi üçüncü gün: on iki bin ton. Eyfel Kulesi'nden bile ağır! Ve hâlâ fermuarı açmadım.", "Day twenty three: almost fourteen thousand tons. Heavier than the whole Eiffel Tower! And I still haven't opened the zipper."),
          T("23. gün: Eyfel Kulesi'nden ağır!", "Day 23: heavier than the Eiffel Tower!"), "point", "scared"),
        ],
       dict(big=T("PEKİ 30. GÜN?", "AND DAY 30?"), sub=T("Çantanın içinde ne var?", "What's inside the backpack?"), next_label=PREV,
            next=T("Benim dışımda herkes 2 kat zekileşseydi?", "What if everyone got 2x smarter except me?"), cta=SUB,
            say=T("Peki otuzuncu gün ne olacak? Ve sence çantanın içinde ne var? Yorumlara yaz, abone ol!", "So what happens on day thirty? And what do you think is inside? Tell me in the comments, and subscribe!"),
            cap=T("Çantanın içinde ne var? Yorumlara yaz!", "What's inside? Comment below!")),
       objs(tr), hx=600, base_value=size(3), cam_min=2.6, cam_k=1.6, komur_x=-0.6,
       unit=dict(suf=T(" KG", " LB")), music="music/bartmann_tick_tick_boom.mp3")
