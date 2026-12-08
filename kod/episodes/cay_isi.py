# Çayım Her Saniye 2 Kat Isınsaydı?  (kilo videosu tarzı tırmanış + komik sosyal medya)
MASA = [1040, 1580, 1.1]
YAKIN = [1180, 1420, 1.45]
GENIS = [1500, 1560, 0.75]
UZAY = [540, 1430, 0.85]

def H(tr_l, en_l, val, col=(1, 1, 1)):
    v = f"{val:,}".replace(",", ".")
    ve = f"{val:,}"
    return dict(label=dict(tr=tr_l, en=en_l), value=dict(tr=f"{v}°C", en=f"{ve}°C"), color=col)

P0 = dict(komur=[860, 1580, 1.0], cay=[1180, 1393, 1.9], demli=[2580, 1032, 0.95], tiki=[1300, 1393, 0.6])

EP = dict(
    series=dict(tr="ÇAYIM HER SANİYE 2 KAT ISINSAYDI?", en="WHAT IF MY TEA GOT 2X HOTTER EVERY SECOND?"),
    episode=dict(tr="", en=""),
    beats=[
        dict(scene="salon", night=False, cam=MASA, music="holizna_make_funk.mp3", reset_pos=True, pos=dict(P0), sa=dict(tv="off"),
             expr=dict(komur="happy", cay="happy", demli="happy", tiki="happy"), act=dict(komur=dict(pose="point"), cay=dict(heat=0)),
             hud=H("BAŞLANGIÇ", "START", 70), fade_in=0.3,
             who="komur", tr="Çayımı koydum. Yetmiş derece, tam içimlik. Ama bir sorun var: her saniye sıcaklığı iki katına çıkıyor!",
             en="I just poured my tea. Seventy degrees, perfect. But there's a problem: every second, it gets twice as hot!"),
        dict(cam=YAKIN, act=dict(cay=dict(heat=0.1)), expr=dict(komur="surprised", cay="surprised"), hud=H("1. SANİYE", "SECOND 1", 140, (1, 0.9, 0.7)),
             sfx=["whoosh"], flash=True,
             social=[dict(type="notif", app=dict(tr="Komşu", en="Neighbor"), t0=0.6,
                          text=dict(tr="Nermin Teyze: Senin çayın kokusu bize kadar geldi 🙂", en="Mrs. Miller: I can smell your tea from next door 🙂"))],
             who="komur", tr="Birinci saniye. Yüz kırk derece! Bardağı tutamıyorum. Dilim yandı!",
             en="Second one. One hundred forty degrees! I can't even hold the glass. I burned my tongue!"),
        dict(cam=MASA, act=dict(cay=dict(heat=0.2), komur=dict(pose="hands_head")), expr=dict(komur="worried", cay="worried"),
             hud=H("2. SANİYE", "SECOND 2", 280, (1, 0.8, 0.5)), sfx=["whoosh"],
             social=[dict(type="tweet", t0=0.4, user=dict(tr="Çay Severler", en="Tea Lovers"), handle=dict(tr="@caysevenler", en="@tealovers"),
                          text=dict(tr="Kömür'ün çayı yine kaynamış. Bütün mahalle ter içinde 😂", en="Inky's tea is boiling again. The whole block is sweating 😂"),
                          likes=2400, y=360)],
             who="komur", tr="İkinci saniye. İki yüz seksen derece. Tabaktaki kurabiye kömür oldu. Adaşım!",
             en="Second two. Two hundred eighty degrees. The cookie on the plate turned to charcoal. Just like my name!"),
        dict(cam=YAKIN, act=dict(cay=dict(heat=0.35)), expr=dict(cay="scared"), hud=H("3. SANİYE", "SECOND 3", 560, (1, 0.65, 0.3)), sfx=["whoosh"],
             social=[dict(type="comment", t0=0.2, gap=0.8, msgs=dict(
                 tr=[("ayse_42", "çay soğumadan içilmez abi"), ("demlikfan", "ince belli bardağa yazık 😭"), ("mert.k", "bu nasıl çay"), ("zeynep", "kaşık erimiş mi o??")],
                 en=[("jess_22", "bro just let it cool down"), ("teafan", "not the glass 😭"), ("mike.k", "what kind of tea is that"), ("ally", "is the spoon MELTING??")]))],
             who="komur", tr="Üçüncü saniye. Beş yüz altmış derece. Kaşık kıpkırmızı oldu. Bu sıcaklıkta kurşun bile erir.",
             en="Second three. Five hundred sixty degrees. The spoon is glowing red. Lead would melt at this temperature."),
        dict(cam=YAKIN, act=dict(cay=dict(heat=0.58)), sa=dict(heat_room=0.15), expr=dict(cay="scared"), hud=H("4. SANİYE", "SECOND 4", 1120, (1, 0.5, 0.2)),
             sfx=["whoosh"], shake=0.3,
             who="cay", tr="Kömür! Eriyorum! Ben babaannenin en sevdiği bardaktım!", en="Inky! I'm melting! I was your grandma's favorite glass!"),
        dict(cam=[2450, 1300, 1.0], act=dict(cay=dict(heat=0.66)), sa=dict(heat_room=0.45), pos=dict(demli=[3300, 1500, 0.95]), move_t=2.0,
             expr=dict(demli="scared"), hud=H("5. SANİYE", "SECOND 5", 2240, (1, 0.4, 0.15)), sfx=["whoosh"],
             who="demli", tr="Demir bile eriyor! Ben gidiyorum evlat, kendine iyi bak!", en="Even iron is melting! I'm out of here, kiddo. Take care!"),
        dict(cam=GENIS, expr=dict(komur="scared"), act=dict(komur=dict(pose="arms_up")),
             social=[dict(type="trend", t0=0.2, items=dict(tr=["#KömürünÇayı", "#ÇaySoğumuyor", "İnce Belli Bardak", "İtfaiye", "#ÜfleKömür"],
                                                            en=["#InkysTea", "#TeaTooHot", "Melting Glass", "Fire Department", "#JustBlowOnIt"]))],
             who="komur", tr="Ve tabii ki gündem olduk.", en="And of course, we went viral."),
        dict(cam=MASA, act=dict(cay=dict(heat=0.75)), sa=dict(heat_room=0.7), expr=dict(komur="worried"), hud=H("6. SANİYE", "SECOND 6", 4480, (1, 0.35, 0.1)),
             sfx=["boom"], shake=0.5,
             social=[dict(type="news", t0=0.2, text=dict(tr="Bir çay bardağı yüzünden mahallede kış bitti • Vatandaşlar tişörtle dolaşıyor • Uzmanlar: Üfleyin",
                                                       en="Neighborhood skips winter because of one glass of tea • People wearing shorts in December • Experts say: blow on it"))],
             who="komur", tr="Altıncı saniye. Dört bin dört yüz seksen derece. İtfaiye geldi. Onlar da çay istedi.",
             en="Second six. Four thousand four hundred eighty degrees. The fire department showed up. They asked for tea too."),
        # --- uzay
        dict(scene="dunya", cam=UZAY, reset_pos=True, pos=dict(), sa=dict(hotspot=0.05), hud=H("7. SANİYE", "SECOND 7", 8960, (1, 0.95, 0.6)),
             sfx=["whoosh"], music="komiku_action_epic.mp3",
             social=[dict(type="tweet", t0=0.8, user=dict(tr="Uzay İstasyonu", en="Space Station"), handle=dict(tr="@yorunge", en="@orbit_crew"),
                          text=dict(tr="Aşağıda bir şey parlıyor... Çay mı o? ☕", en="Something is glowing down there... is that tea? ☕"), likes=91000, y=1150)],
             who="komur", tr="Yedinci saniye. Neredeyse dokuz bin derece. Güneş'in yüzeyinden bile sıcak! Uzaydan bakınca dünyada ikinci bir güneş var.",
             en="Second seven. Almost nine thousand degrees. Hotter than the surface of the Sun! From space, it looks like Earth has a second sun."),
        dict(cam=UZAY, sa=dict(hotspot=0.15), hud=H("10. SANİYE", "SECOND 10", 71680, (1, 1, 0.8)), sfx=["whoosh"],
             social=[dict(type="notif", app=dict(tr="Hava Durumu", en="Weather"), t0=0.5,
                          text=dict(tr="Bugün İstanbul: 71.680°C. Şemsiye almayın, güneş kreminizi alın.", en="Today: 71,680°C. Skip the umbrella, bring sunscreen."))],
             who="komur", tr="Onuncu saniye. Yetmiş bir bin derece. Bütün kar yağışları iptal edildi.",
             en="Second ten. Seventy one thousand degrees. Every snowfall on Earth got canceled."),
        dict(cam=[540, 1430, 0.95], sa=dict(hotspot=0.45, earth_red=0.3), hud=H("15. SANİYE", "SECOND 15", 2293760, (1, 1, 1)), sfx=["whoosh"], zoom_in=True,
             who="komur", tr="On beşinci saniye. İki milyon derece. Güneş'in tacı kadar sıcak.",
             en="Second fifteen. Two million degrees. As hot as the Sun's corona."),
        dict(cam=[540, 1300, 0.7], sa=dict(hotspot=1.0, earth_red=0.8, sun=True), hud=H("20. SANİYE", "SECOND 20", 73400320, (1, 1, 1)),
             sfx=["boom"], shake=0.6, flash=True,
             who="komur", tr="Yirminci saniye. Yetmiş üç milyon derece! Güneş'in çekirdeğinden beş kat sıcak. Güneş bile bize bakıp terliyor.",
             en="Second twenty. Seventy three million degrees! Five times hotter than the core of the Sun. Even the Sun is sweating."),
        dict(scene="salon", cam=MASA, reset_pos=True, pos=dict(P0, demli=None), sa=dict(heat_room=0.85), act=dict(cay=dict(heat=0.95), komur=dict(pose="hands_head")),
             expr=dict(komur="curious", cay="scared"), music="holizna_make_funk.mp3",
             who="komur", tr="Bir dakika... Ben bunu en başta biraz üfleseydim olmaz mıydı?",
             en="Wait a second... couldn't I have just blown on it at the start?"),
        dict(card=dict(big=dict(tr="PEKİ 1 DAKİKA SONRA?", en="WHAT ABOUT 1 MINUTE?"),
                       sub=dict(tr="Tahminini yorumlara yaz!", en="Drop your guess in the comments!"),
                       cta=dict(tr="ABONE OL", en="SUBSCRIBE")),
             sfx=["ding"], who="komur", nocap=True, hold=0.8,
             tr="Sence bir dakika sonra ne olur? Yorumlara yaz, abone olmayı unutma!",
             en="What do you think happens after one minute? Comment below, and don't forget to subscribe!"),
    ],
)
