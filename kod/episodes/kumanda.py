# Kumanda Kayboldu!  (Eşyalar Konuşsaydı yan hikâye + sosyal medya)
KOLTUK = [950, 1580, 1.1]
GENIS = [1500, 1580, 0.6]
DEMLI = [2600, 1035, 1.8]
BEKIR = [3230, 1500, 1.25]
LUTFI = [600, 1500, 1.25]

P = dict(komur=[900, 1580, 1.0], demli=[2580, 1032, 0.95], bekir=[3230, 1500, 1.0], lutfi=[560, 1500, 1.0], zirr=[1290, 1238, 0.6])

EP = dict(
    series=dict(tr="KUMANDA KAYBOLDU!", en="THE REMOTE IS MISSING!"),
    episode=dict(tr="EŞYALAR KONUŞSAYDI", en="IF OBJECTS COULD TALK"),
    beats=[
        dict(scene="salon", night=False, cam=KOLTUK, sa=dict(tv="news", tv_text=dict(tr="MAÇ BAŞLIYOR", en="THE GAME IS ON")), music="holizna_make_funk.mp3",
             reset_pos=True, pos=dict(P), expr=dict(komur="worried", demli="happy", bekir="happy", lutfi="happy", zirr="happy"), act=dict(komur=dict(pose="hands_head")),
             fade_in=0.3,
             who="komur", tr="Maç başlıyor ve kumanda yok! Tıkı? Neredesin?", en="The game is starting and the remote is gone! Clicky? Where are you?"),
        dict(cam=GENIS, expr=dict(komur="angry"), act=dict(komur=dict(pose="point")),
             who="anlatici", tr="Bütün evi aradım. Koltuğun altı. Halının altı. Hatta çorap çekmecesi.",
             en="I searched the whole house. Under the couch. Under the rug. Even the sock drawer."),
        dict(cam=DEMLI, expr=dict(demli="curious"), act=dict(demli=dict(steam=True)),
             who="demli", tr="Belki de seninle konuşmak istemiyordur evlat. Dün onu yine koltuğa fırlattın.",
             en="Maybe he doesn't want to talk to you, kiddo. You threw him on the couch again yesterday."),
        dict(cam=BEKIR, pos=dict(komur=[2950, 1580, 1.0]), expr=dict(bekir="worried", komur="curious"), act=dict(bekir=dict(cold=True)),
             who="komur", tr="Bekir, Tıkı sende mi? Belki dondurmanın yanına saklanmıştır.", en="Fred, is Clicky in there? Maybe he's hiding next to the ice cream."),
        dict(cam=BEKIR, who="bekir", expr=dict(bekir="angry"),
             tr="Burada sadece üç tane turşu ve senin vicdanın var. Kapımı kapat!", en="All I've got in here is three pickles and your guilty conscience. Close my door!"),
        dict(cam=KOLTUK, pos=dict(komur=[900, 1580, 1.0]), expr=dict(komur="worried"), act=dict(komur=dict(pose="idle"), bekir=dict(cold=False)),
             social=[dict(type="tweet", t0=0.3, user=dict(tr="Kömür", en="Inky"), handle=dict(tr="@komuryaolsaydi", en="@whatifwithinky"),
                          text=dict(tr="KAYIP KUMANDA! Siyah, düğmeli, biraz alıngan. Gören olursa haber versin. Maç başladı!!",
                                    en="MISSING REMOTE! Black, has buttons, a little sensitive. If you see him, let me know. The game started!!"), likes=5300, y=330)],
             who="komur", tr="Tamam. İnternete kayıp ilanı veriyorum.", en="Okay. I'm posting a missing remote alert online."),
        dict(cam=KOLTUK, expr=dict(komur="curious"),
             social=[dict(type="comment", t0=0.2, gap=0.8, msgs=dict(
                 tr=[("ayse.k", "koltuğun altına baktın mı"), ("burak_", "kesin buzdolabındadır"), ("teyze_58", "elinde olmasın oğlum"), ("mert", "telefondan aç maçı")],
                 en=[("sarah.k", "did you check under the couch"), ("jake_", "it's always in the fridge"), ("aunt.linda", "sweetie is it in your hand"), ("mike", "just use your phone")]))],
             who="anlatici", tr="Yorumlar hemen geldi.", en="The comments came in fast."),
        dict(cam=LUTFI, expr=dict(lutfi="laugh"), act=dict(lutfi=dict(on=True)),
             who="lutfi", tr="Kömür... Bir de eline baksana.", en="Inky... maybe take a look at your hand."),
        dict(cam=[900, 1580, 1.6], expr=dict(komur="surprised"), act=dict(komur=dict(pose="point")), zoom_in=True, sfx=["pop"],
             pos=dict(tiki=[1010, 1250, 0.55]), expr_=None,
             who="tiki", tr="Selam. Ben yirmi dakikadır buradayım. Sen beni sallayarak beni arıyordun.",
             en="Hi. I've been right here for twenty minutes. You were waving me around while looking for me."),
        dict(cam=[900, 1580, 1.3], expr=dict(komur="laugh", tiki="laugh"), act=dict(komur=dict(pose="arms_up")),
             social=[dict(type="trend", t0=0.2, items=dict(tr=["#KumandaElimdeymiş", "#KayıpKumanda", "Tıkı", "Maç"], en=["#ItWasInMyHand", "#MissingRemote", "Clicky", "The Game"]))],
             who="komur", tr="Tamam, bu çok utanç verici. Kimseye söylemeyin.", en="Okay, this is very embarrassing. Don't tell anyone."),
        dict(cam=GENIS, expr=dict(demli="laugh", bekir="laugh", lutfi="laugh", zirr="laugh"),
             who="zirr", tr="Çok geç! Gündem olduk bile!", en="Too late! We're already trending!"),
        dict(card=dict(big=dict(tr="SEN DE YAPTIN MI?", en="HAVE YOU DONE THIS TOO?"),
                       sub=dict(tr="Elindekini arayanlar yorumlara!", en="Comment if you've looked for something in your hand!"),
                       cta=dict(tr="ABONE OL", en="SUBSCRIBE")),
             sfx=["ding"], who="komur", nocap=True, hold=0.8,
             tr="Sen de hiç elindeki şeyi aradın mı? Yorumlara yaz, abone olmayı unutma!",
             en="Have you ever looked for something that was in your hand? Tell me in the comments, and subscribe!"),
    ],
)
