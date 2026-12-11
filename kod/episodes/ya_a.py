# "Ya Olsaydı?" 3D Shorts (2 hafta, 101-114). Eşyalar konuşmaz, sosyal medya katmanı yok. Kısaltmalar zf_a.py ile aynı.
import runpy, os
_A = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "zf_a.py"))
S = _A["S"]
TITLE = dict(title=True)
EPS = {}
def E(n, tr, en, shots): EPS[n] = dict(name=(tr, en), series=("YA OLSAYDI?", "WHAT IF?"), shots=shots)

E(101, "Işıklar 1 Dakika Sönseydi", "The Lights Went Out for 1 Minute", [
    S("sokak_genis", "an", "Bir akşam, dünyadaki bütün ışıklar aynı anda söndü. Sadece bir dakika için.", "One evening, every light on Earth went out at the same time. For just one minute.", "komur@C/surprised", "night", "click", "in"),
    TITLE,
    S("sokak_genis", "an", "İlk saniyede herkes telefonuna baktı. Ama telefonlar da kapanmıştı.", "In the first second, everyone looked at their phones. But the phones were off too.", "komur@C/scared ad@L/scared", "black", "hb", "in"),
    S("sokak_alcak", "an", "On saniye sonra şehrin sesi değişti. Arabalar durdu. Kimse korna çalmadı.", "Ten seconds in, the city sounded different. Cars stopped. Nobody honked.", "komur@C/worried", "black", "", "in"),
    S("cati_genis", "an", "Yirminci saniyede biri yukarı baktı. Sonra herkes baktı.", "At twenty seconds, someone looked up. Then everyone did.", "komur@C/surprised", "black", "", "in"),
    S("cati_kenar", "an", "Gökyüzünde binlerce yıldız vardı. İstanbul'da hayatımda hiç görmediğim kadar çok.", "The sky was full of stars. More than I had ever seen in my life in the city.", "komur@C/happy", "black", "", "in"),
    S("cati_genis", "an", "Kimse konuşmadı. Bütün şehir, aynı anda, aynı şeye bakıyordu.", "Nobody spoke. The whole city was looking at the same thing at the same time.", "komur@C/happy deniz@R/happy", "black", "", "in"),
    S("sokak_genis", "an", "Altmışıncı saniyede ışıklar geri geldi. Herkes yeniden telefonuna döndü.", "At sixty seconds, the lights came back. Everyone went back to their phones.", "komur@C/neutral ad@L/neutral", "night", "click", "out"),
    S("sokak_alcak", "an", "Ama o gece bir şey değişmişti. Sence ne?", "But something had changed that night. What do you think it was?", "komur@C/curious", "night", "", "in"),
])
E(102, "Şehirde Sadece Ben Kalsaydım", "I Was the Last Person in the City", [
    S("dairegun_genis", "an", "Bir sabah uyandım ve şehirde kimse yoktu. Ne bir ses, ne bir araba, ne bir kuş.", "One morning I woke up and the city was empty. No sound, no cars, not even a bird.", "komur@C/surprised", "dim", "", "in"),
    TITLE,
    S("sokakgun_genis", "an", "İlk saat harikaydı. Kırmızı ışıkta geçtim. Yolun ortasında yürüdüm.", "The first hour was amazing. I crossed on red. I walked down the middle of the road.", "komur@C/happy/walk/m-200", "day", "", "in"),
    S("market_koridor", "an", "Marketten istediğim her şeyi aldım. Kasada kimse yoktu. Yine de parayı bıraktım.", "I took whatever I wanted from the supermarket. No one at the register. I left the money anyway.", "komur@C/happy", "dim", "", "in"),
    S("stadyum_saha", "an", "Öğlen boş bir stadyumda tek başıma gol attım. Tribünler sessizdi.", "At noon I scored a goal alone in an empty stadium. The stands were silent.", "komur@C/laugh/arms_up", "night", "", "in"),
    S("cati_genis", "an", "Akşam olunca sessizlik ağırlaştı. Kimseye bir şey anlatamıyordum.", "By evening, the silence got heavy. I had no one to tell anything to.", "komur@C/worried", "dim", "", "in"),
    S("daire_pencere", "an", "Gece, karşı binada bir ışık yandı. Sonra söndü. Sonra tekrar yandı.", "At night, a light came on in the building across the street. Then off. Then on again.", "komur@window/surprised", "night", "beep", "in"),
    S("daire_pencere", "an", "Yalnız değildim. Ama o ışığı kim yakıyordu?", "I wasn't alone. But who was switching that light on?", "komur@window/scared", "night", "hb", "in"),
])
E(103, "Herkes Benim Sesimle Konuşsaydı", "Everyone Spoke in My Voice", [
    S("dairegun_genis", "an", "Bir sabah annem beni aradı. Ama telefondan benim sesim geldi.", "One morning my mom called me. But my own voice came out of the phone.", "komur@C/surprised", "dim", "", "in"),
    TITLE,
    S("sokakgun_genis", "an", "Sokakta herkes benim sesimle konuşuyordu. Fırıncı, otobüs şoförü, komşunun köpeği bile.", "Everyone on the street spoke in my voice. The baker, the bus driver, even the neighbor's dog.", "komur@C/scared ad@L/neutral", "day", "", "in"),
    S("market_kasa", "ad", "Poşet ister misiniz?", "Would you like a bag?", "ad@kasa/neutral komur@C/surprised/f-1", "dim", "", "in"),
    S("market_kasa", "an", "Kendi sesimi dışarıdan ilk kez duyuyordum. Ve inanılmaz tuhaftı.", "It was the first time I heard my own voice from the outside. And it was so weird.", "komur@C/hands_head/f-1", "dim", "", "in"),
    S("sokakgun_alcak", "an", "Öğlene doğru herkes benden nefret etmeye başladı. Çünkü herkes, benim gibi konuşmaktan sıkılmıştı.", "By noon, everyone started to hate me. Because everyone was tired of sounding like me.", "komur@C/worried ad@R/angry", "day", "", "in"),
    S("daire_genis", "an", "Akşam, tek bir kişi kendi sesiyle konuştu. Bana. Sadece bir kelime söyledi.", "That evening, just one person spoke in their own voice. To me. Just one word.", "komur@C/curious", "dim", "", "in"),
    S("daire_genis", "an", "Sence ne dedi? Yorumlara yaz.", "What do you think they said? Tell me in the comments.", "komur@C/point", "dim", "", "in"),
])
E(104, "Yerçekimi 10 Saniye Kapansaydı", "Gravity Turned Off for 10 Seconds", [
    S("sokakgun_genis", "an", "Saat tam on ikide yerçekimi on saniyeliğine kapandı.", "At exactly noon, gravity switched off for ten seconds.", "komur@C/surprised", "day", "", "in"),
    TITLE,
    S("sokakgun_alcak", "an", "Birinci saniye. Ayaklarım yerden kesildi. Arabalar hafifçe havalandı.", "Second one. My feet left the ground. The cars lifted slightly.", "komur@C/surprised/arms_up/s1.05", "day", "", "in"),
    S("sokakgun_genis", "an", "Üçüncü saniye. Herkes çığlık atıyordu. Ama bazıları gülüyordu.", "Second three. Everyone was screaming. But some were laughing.", "komur@C/laugh/arms_up ad@L/scared/arms_up", "day", "", "in"),
    S("catigun_genis", "an", "Beşinci saniye. Çatılardaki su depoları yavaşça yükseliyordu.", "Second five. The water tanks on the roofs were slowly rising.", "", "day", "", "in"),
    S("sokakgun_alcak", "an", "Yedinci saniye. Bir güvercin, ne olduğunu anlamadan yanımdan süzüldü.", "Second seven. A pigeon drifted past me, totally confused.", "komur@C/curious/arms_up", "day", "", "in"),
    S("sokakgun_genis", "an", "Dokuzuncu saniyede bir şeyi fark ettim. Ben herkesten yüksekteydim.", "At second nine, I noticed something. I was higher than everyone else.", "komur@C/scared/arms_up", "day", "hb", "in"),
    S("sokakgun_alcak", "an", "Onuncu saniye geldiğinde, nereye düşeceğimi hiç düşünmemiştim.", "When second ten came, I hadn't thought about where I'd land.", "komur@C/scared/hands_head", "day", "sting", "shake"),
])
E(105, "Telefonsuz 7 Gün", "7 Days Without My Phone", [
    S("dairegun_genis", "an", "Telefonumu bir kutuya koydum ve kilitledim. Yedi gün.", "I put my phone in a box and locked it. Seven days.", "komur@C/neutral", "dim", "click", "in"),
    TITLE,
    S("dairegun_genis", "an", "Birinci gün. Cebime yüz kere elimi attım. Telefon yoktu.", "Day one. I reached for my pocket a hundred times. No phone.", "komur@C/worried/hands_head", "dim", "", "in"),
    S("sokakgun_genis", "an", "İkinci gün. Yolu sormak zorunda kaldım. Gerçek bir insana.", "Day two. I had to ask for directions. From a real human.", "komur@C/worried ad@R/neutral/point", "day", "", "in"),
    S("cati_genis", "an", "Üçüncü gün. Gün batımını izledim. Fotoğrafını çekemedim. Sadece izledim.", "Day three. I watched the sunset. I couldn't take a photo. I just watched.", "komur@C/happy", "dim", "", "in"),
    S("daire_genis", "an", "Beşinci gün. Bir kitabı bitirdim. Yıllardır ilk kez.", "Day five. I finished a book. For the first time in years.", "komur@sofa/happy", "dim", "", "in"),
    S("dairegun_genis", "an", "Yedinci gün kutuyu açtım. Dört yüz bildirim vardı.", "On day seven I opened the box. Four hundred notifications.", "komur@C/surprised", "dim", "", "in"),
    S("dairegun_genis", "an", "Ve hiçbiri, o gün batımından daha önemli değildi.", "And not one of them mattered more than that sunset.", "komur@C/happy", "dim", "", "out"),
])
E(106, "Asansörde 24 Saat Mahsur Kalsaydım", "Stuck in an Elevator for 24 Hours", [
    S("koridor_uzun", "an", "Asansöre bindim. Kapı kapandı. Ve asansör, iki kat arasında durdu.", "I got in the elevator. The door closed. And it stopped between two floors.", "komur@C/neutral", "dim", "click", "in"),
    TITLE,
    S("koridor_kapi", "an", "Birinci saat. Alarm düğmesine bastım. Kimse cevap vermedi.", "Hour one. I pressed the alarm button. No answer.", "komur@C/worried", "dark", "beep", "in"),
    S("koridor_kapi", "an", "Altıncı saat. Işık titredi. Çantamda yarım şişe su vardı.", "Hour six. The light flickered. I had half a bottle of water in my bag.", "komur@C/scared", "dark", "flicker", "in"),
    S("koridor_kapi", "an", "On ikinci saat. Yukarıdan ayak sesleri duydum. Bağırdım. Ayak sesleri durdu.", "Hour twelve. I heard footsteps above me. I shouted. The footsteps stopped.", "komur@C/scared/arms_up", "dark", "steps", "in"),
    S("koridor_kapi", "an", "On sekizinci saat. Duvara her şeyi yazdım. Annemin numarası. Bir özür.", "Hour eighteen. I wrote everything on the wall. My mom's number. An apology.", "komur@C/worried", "black", "", "in"),
    S("koridor_uzun", "an", "Yirmi dördüncü saatte kapı açıldı. Karşımda Hikmet usta duruyordu.", "At hour twenty-four, the door opened. Walt was standing there.", "hikmet@C/surprised/flash komur@far/worried", "dim", "door", "in"),
    S("koridor_uzun", "h", "Evlat, bu asansör on yıldır bozuk. Sen nasıl bindin buna?", "Kid, this elevator has been broken for ten years. How did you even get in?", "hikmet@C/worried/flash", "dim", "sting", "in"),
])
E(107, "Güneş Bir Hafta Doğmasaydı", "The Sun Didn't Rise for a Week", [
    S("daire_pencere", "an", "Pazartesi sabahı saat yedide hava hâlâ karanlıktı. Sekizde de. Dokuzda da.", "Monday at seven a.m., it was still dark. At eight too. At nine too.", "komur@window/surprised", "dark", "", "in"),
    TITLE,
    S("sokak_genis", "an", "Birinci gün herkes saatlerin bozulduğunu sandı.", "On day one, everyone thought the clocks were broken.", "komur@C/curious ad@L/worried", "dark", "", "in"),
    S("sokak_alcak", "an", "İkinci gün sokak lambaları hiç kapanmadı. Şehir turuncu bir rüyaya döndü.", "Day two, the streetlights never turned off. The city became an orange dream.", "komur@C/worried", "night", "fog", "in"),
    S("market_koridor", "an", "Üçüncü gün marketlerde mum kalmadı.", "Day three, the stores ran out of candles.", "komur@C/scared", "dark", "", "in"),
    S("cati_genis", "an", "Beşinci gün hava o kadar soğudu ki nefesimiz buz tuttu.", "Day five, it got so cold our breath froze.", "komur@C/scared deniz@R/scared", "black", "", "in"),
    S("cati_kenar", "an", "Yedinci gün, ufukta ince, kırmızı bir çizgi belirdi.", "Day seven, a thin red line appeared on the horizon.", "komur@C/surprised", "dim", "hb", "in"),
    S("catigun_genis", "an", "Bütün şehir çatılara çıktı. Ve ilk defa, güneşi alkışladık.", "The whole city climbed onto the rooftops. And for the first time, we applauded the sun.", "komur@C/laugh/arms_up deniz@R/happy/arms_up", "day", "", "in"),
])
E(108, "Her Yalanımda 1 cm Kısalsaydım", "I Shrank 1 cm Every Time I Lied", [
    S("dairegun_genis", "an", "Bir sabah bir kural koyuldu. Her yalanımda bir santim kısalacaktım.", "One morning a rule appeared. Every time I lied, I'd shrink one centimeter.", "komur@C/curious", "dim", "", "in"),
    TITLE,
    S("dairegun_genis", "an", "Annem aradı. Kahvaltı yaptın mı? Evet dedim. Yapmamıştım.", "Mom called. Did you have breakfast? I said yes. I hadn't.", "komur@C/neutral", "dim", "", "in"),
    S("dairegun_genis", "an", "Bir santim. Pek fark etmedim.", "One centimeter. I barely noticed.", "komur@C/neutral/s0.97", "dim", "", "in"),
    S("sokakgun_genis", "an", "Öğlene kadar yirmi yalan söyledim. Geç kaldım çünkü trafik vardı. Çok güzel olmuş. Ben hallederim.", "By noon I'd told twenty lies. I'm late because of traffic. It looks great. I'll handle it.", "komur@C/worried/s0.85", "day", "", "in"),
    S("sokakgun_alcak", "an", "Akşam kendi kapımın koluna yetişemiyordum.", "By evening, I couldn't reach my own doorknob.", "komur@C/scared/s0.6", "day", "hb", "in"),
    S("daire_genis", "an", "O gece bir karar verdim. Yarın sadece doğruyu söyleyecektim.", "That night I made a decision. Tomorrow, only the truth.", "komur@C/angry/s0.6", "dim", "", "in"),
    S("dairegun_genis", "an", "Ertesi sabah annem aradı. Nasılsın oğlum? Ve ben bir an düşündüm.", "Next morning Mom called. How are you, sweetie? And I had to think for a second.", "komur@C/worried/s0.6", "dim", "hb", "in"),
])
E(109, "Metroda Son Durakta Uyuyakalsaydım", "I Fell Asleep on the Last Train", [
    S("metro_peron", "an", "Gece yarısı metroda uyuyakaldım. Gözümü açtığımda tren durmuştu.", "I fell asleep on the subway at midnight. When I opened my eyes, the train had stopped.", "komur@C/sleep", "dark", "red", "in"),
    TITLE,
    S("metro_peron", "an", "Peron boştu. Tabelada istasyonun adı yazmıyordu.", "The platform was empty. The sign had no station name on it.", "komur@C/surprised", "dark", "red", "in"),
    S("metro_tunel", "an", "Çıkış merdivenlerini aradım. Yoktu. Sadece iki yönde uzayan bir tünel.", "I looked for the exit stairs. There weren't any. Just a tunnel going two ways.", "komur@C/worried/flash", "dark", "red hb", "in"),
    S("metro_tunel", "an", "Uzaktan bir tren sesi geldi. Ama raylar titremiyordu.", "I heard a train in the distance. But the rails weren't shaking.", "komur@C/scared/flash", "dark", "red hb", "in"),
    S("metro_peron", "an", "Bankta bir adam oturuyordu. Bilet istedi. Cebimde bilet yoktu.", "A man was sitting on a bench. He asked for my ticket. I didn't have one.", "ad@peron/neutral komur@C/scared", "dark", "red", "in"),
    S("metro_peron", "ad", "O zaman bir sonraki treni beklersin. Kırk yıldır bekliyorum ben.", "Then you'll wait for the next train. I've been waiting forty years.", "ad@peron/neutral komur@C/scared", "dark", "red sting", "in"),
    S("metro_tunel", "an", "Sence o tren gelecek mi?", "Do you think that train is coming?", "komur@C/worried/flash", "black", "red", "in"),
])
E(110, "Bir Gün Herkesin Düşüncesini Duysaydım", "I Could Hear Everyone's Thoughts for a Day", [
    S("dairegun_genis", "an", "Bir sabah uyandığımda herkesin düşüncesini duyabiliyordum.", "One morning I woke up and I could hear everyone's thoughts.", "komur@C/surprised", "dim", "", "in"),
    TITLE,
    S("sokakgun_genis", "an", "Sokak bir anda çok gürültülü oldu. Faturalar, sınavlar, aşklar, bitmeyen listeler.", "The street got so loud. Bills, exams, crushes, endless to-do lists.", "komur@C/hands_head ad@L/neutral", "day", "", "in"),
    S("market_kasa", "an", "Kasiyer gülümsüyordu. Ama içinden, sadece eve gitmek istiyorum diyordu.", "The cashier was smiling. But inside, she was thinking, I just want to go home.", "ad@kasa/happy komur@C/worried/f-1", "dim", "", "in"),
    S("hastane_koridor", "an", "Hastanede kimse konuşmuyordu. Ama herkes aynı şeyi düşünüyordu. Lütfen iyi olsun.", "At the hospital, nobody spoke. But everyone was thinking the same thing. Please be okay.", "komur@C/worried anne@R/worried", "dim", "", "in"),
    S("daire_genis", "an", "Akşam annemle yemek yedik. Annem hiçbir şey söylemedi.", "In the evening I had dinner with Mom. She didn't say a word.", "komur@C/neutral anne@L/happy", "dim", "", "in"),
    S("daire_genis", "an", "Ama içinden bir cümleyi tekrar tekrar düşünüyordu.", "But inside, she kept thinking one sentence over and over.", "komur@C/surprised anne@L/happy", "dim", "", "in"),
    S("daire_genis", "an", "Sence ne düşünüyordu? Yorumlara yaz.", "What do you think it was? Write it in the comments.", "komur@C/point", "dim", "", "in"),
])
E(111, "İnternet Bir Hafta Kesilseydi", "The Internet Went Down for a Week", [
    S("dairegun_genis", "an", "Salı sabahı internet kesildi. Bütün dünyada. Aynı anda.", "Tuesday morning, the internet went down. Worldwide. All at once.", "komur@C/surprised", "dim", "", "in"),
    TITLE,
    S("sokakgun_genis", "an", "Birinci gün herkes modemini kapatıp açtı. On kere.", "Day one, everyone unplugged their router and plugged it back in. Ten times.", "komur@C/worried ad@L/angry", "day", "", "in"),
    S("market_kasa", "an", "İkinci gün kartlar çalışmadı. Marketlerde nakit kuyrukları oluştu.", "Day two, cards stopped working. Cash lines formed at every store.", "ad@kasa/worried komur@C/worried/f-1", "dim", "", "in"),
    S("sokakgun_alcak", "an", "Üçüncü gün çocuklar sokakta top oynamaya başladı. Yirmi yıl sonra ilk kez.", "Day three, kids started playing ball in the street. First time in twenty years.", "komur@C/happy", "day", "", "in"),
    S("cati_genis", "an", "Beşinci gün komşularla çatıda çay içtik. İsimlerini ilk kez öğrendim.", "Day five, we had tea on the roof with the neighbors. I learned their names for the first time.", "komur@C/happy deniz@R/happy hikmet@L/happy", "dim", "", "in"),
    S("dairegun_genis", "an", "Yedinci gün internet geri geldi. Ve kimse hemen telefonuna sarılmadı.", "Day seven, the internet came back. And nobody grabbed their phone right away.", "komur@C/happy", "dim", "", "in"),
    S("dairegun_genis", "an", "En azından ilk beş dakika.", "At least for the first five minutes.", "komur@C/laugh", "dim", "", "out"),
])
E(112, "Market Bir Hafta Kapalı Kalsaydı", "Every Store Closed for a Week", [
    S("market_koridor", "an", "Bir gece bütün marketlere aynı not asıldı. Bir hafta kapalıyız.", "One night, the same note appeared on every store. Closed for one week.", "komur@C/surprised", "dark", "", "in"),
    TITLE,
    S("dairegun_genis", "an", "Dolabımı açtım. İki yumurta, bir paket makarna ve yarım limon.", "I opened my fridge. Two eggs, a pack of pasta and half a lemon.", "komur@C/worried", "dim", "", "in"),
    S("koridor_uzun", "an", "Üçüncü gün Nermin teyze kapımı çaldı. Elinde bir tencere çorba vardı.", "Day three, Mrs. Nora knocked on my door. She was holding a pot of soup.", "nermin@C/happy komur@far/surprised", "dim", "knock", "in"),
    S("koridor_kapi", "n", "Bende un var, sende ne var oğlum?", "I have flour. What do you have, dear?", "nermin@C/happy", "dim", "", "in"),
    S("daire_genis", "an", "Bütün bina birleşti. Biri un getirdi, biri peynir, biri sadece müzik.", "The whole building teamed up. Someone brought flour, someone cheese, someone just music.", "komur@C/happy nermin@L/happy hikmet@R/happy", "dim", "", "in"),
    S("cati_genis", "an", "Yedinci gün çatıda kırk kişilik bir sofra kurduk.", "On day seven, we set a table for forty on the roof.", "komur@C/laugh nermin@L/happy deniz@R/happy", "dim", "", "in"),
    S("market_koridor", "an", "Sekizinci gün marketler açıldı. Ama sofrayı kaldırmak, kimsenin içinden gelmedi.", "On day eight, the stores reopened. But nobody wanted to clear that table.", "komur@C/happy", "dim", "", "in"),
])
E(113, "Her Adımda 1 Lira Kazansaydım", "I Earned 1 Lira for Every Step", [
    S("dairegun_genis", "an", "Bir uygulama indirdim. Attığım her adım için bir lira kazanacaktım.", "I downloaded an app. Every step I took would earn me one lira.", "komur@C/happy", "dim", "", "in"),
    TITLE,
    S("sokakgun_genis", "an", "İlk gün on iki bin adım attım. On iki bin lira.", "Day one, twelve thousand steps. Twelve thousand lira.", "komur@C/happy/walk/m-250", "day", "", "in"),
    S("stadyum_saha", "an", "Üçüncü gün stadyumun etrafında koştum. Gece yarısına kadar.", "Day three, I ran around the stadium. Until midnight.", "komur@C/angry/walk/m-300", "night", "steps", "in"),
    S("metro_tunel", "an", "Beşinci gün metroya binmeyi bıraktım. Tünellerden yürüdüm.", "Day five, I stopped taking the subway. I walked through the tunnels.", "komur@C/worried/walk/m-200", "dark", "red", "in"),
    S("hastane_koridor", "an", "Yedinci gün ayaklarım beni hastaneye götürdü. Doktor dinlenmem gerektiğini söyledi.", "Day seven, my feet took me to the hospital. The doctor said I had to rest.", "komur@C/worried anne@R/worried", "dim", "", "in"),
    S("hastane_masa", "an", "Hesabıma baktım. Seksen bin lira. Hepsini ayakkabıya harcayacağım sanırım.", "I checked my balance. Eighty thousand lira. I guess I'll spend it all on shoes.", "komur@R/laugh", "dim", "", "in"),
    S("hastane_masa", "an", "Sen olsan kaç adım atardın?", "How many steps would you take?", "komur@R/point", "dim", "", "in"),
])
E(114, "Bir Gün Hiç Uyumasaydık", "Nobody Ever Needed Sleep Again", [
    S("daire_genis", "an", "Bir gece kimse uyuyamadı. Ertesi gece de. Kimse yorulmuyordu.", "One night, nobody could sleep. The next night either. Nobody got tired.", "komur@C/surprised", "night", "", "in"),
    TITLE,
    S("sokak_genis", "an", "Şehir hiç durmadı. Gece üçte kuyruklar, sabah dörtte trafik.", "The city never stopped. Lines at three a.m., traffic at four.", "komur@C/worried ad@L/neutral", "night", "", "in"),
    S("market_kasa", "an", "Herkes daha çok çalıştı. Daha çok kazandı. Daha çok harcadı.", "Everyone worked more. Earned more. Spent more.", "ad@kasa/neutral komur@C/worried/f-1", "night", "", "in"),
    S("cati_genis", "an", "Ama bir hafta sonra bir şey eksildi. Kimse rüya görmüyordu.", "But after a week, something was missing. Nobody was dreaming.", "komur@C/worried", "night", "", "in"),
    S("daire_genis", "an", "Rüya olmayınca, kimse yeni bir şey hayal edemiyordu.", "Without dreams, nobody could imagine anything new.", "komur@C/scared", "dark", "hb", "in"),
    S("daire_pencere", "an", "Sonra bir gece, bütün şehir aynı anda esnedi.", "Then one night, the whole city yawned at the same time.", "komur@window/sleep", "dark", "", "in"),
    S("daire_genis", "an", "Sence o gece ilk kim rüya gördü?", "Who do you think dreamed first that night?", "komur@C/sleep", "black", "", "in"),
])
