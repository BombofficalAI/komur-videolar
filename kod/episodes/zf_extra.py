# Bölümleri 3 dakikanın üstüne taşıyan ek sahneler: (şu cümleyi içeren sahneden SONRA ekle, sahne)
import runpy, os
_A = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "zf_a.py"))
S = _A["S"]

EXTRA = {
2: [
    ("ilk kez dört", None),
    ("Mutfakta iki şişe", S("dairegun_genis", "an", "Telefonumda son bir mesaj vardı. Annemden. Dün geceden. Sadece iki kelime: Evden çıkma.", "There was one last message on my phone. From Mom. From last night. Just three words: Don't go outside.", "komur@C/worried", "dim", "", "in")),
    ("Bir şey öğrenmem", S("sokakgun_alcak", "an", "Sokakta terk edilmiş arabalar vardı. Kapıları açık. Motorları hâlâ sıcaktı belki. Sahipleri bir anda bırakıp gitmişti.", "There were abandoned cars on the street. Doors open. Engines maybe still warm. Their owners had just left them behind.", "", "day", "fog", "in")),
],
3: [
    ("Yağmur suyu toplamak", S("dairegun_genis", "an", "Sonra bir liste yaptım. Su, ışık, kapı, sessizlik. Hayatta kalmak için dört şey.", "Then I made a list. Water, light, door, silence. Four things to stay alive.", "komur@C/neutral/point", "dim", "", "in")),
],
4: [
    ("Bir çanta hazırladım", S("daire_genis", "an", "Fotoğrafta annemle sahildeydik. Arkamızda gökyüzünde kırmızı bir uçurtma vardı.", "In the photo, Mom and I were at the beach. Behind us, a red kite floated in the sky.", "komur@C/happy", "dim", "", "in")),
],
5: [
    ("Bilmiyordu. İşe", S("daire_genis", "an", "Kapının arkasındaki şey, bir anda sustu. Ayak sesleri uzaklaştı. Parolayı bilmeyen bir şey, oyunu kaybetmişti.", "The thing behind the door went silent. The footsteps moved away. Something that didn't know the password had lost the game.", "komur@C/surprised", "black", "steps", "in")),
],
6: [
    ("Bir süre hiç konuşmadık", S("daire_genis", "d", "Ben gündüzleri çatılarda yürüyorum, geceleri saklanıyorum. Bir kuralım var: güneş batarken her zaman bir kapının arkasında ol.", "I walk the roofs by day and hide at night. I have one rule: when the sun goes down, always be behind a door.", "deniz@L/neutral komur@C/worried", "dark", "", "in")),
    ("Dört çatı geçtik", S("catigun_kenar", "an", "Aşağıda, bir otobüs durağında, bir adam oturuyordu. Kıpırdamadan. Güneşin altında. Gölgesi yoktu, çünkü bir saçağın altındaydı.", "Down below, at a bus stop, a man was sitting. Not moving. In the sun. Except he had no shadow, because he was under the awning.", "", "day", "fog hb", "in")),
],
7: [
    ("Market karanlıktı", S("market_koridor", "an", "Rafların arasında bir alışveriş arabası duruyordu. İçinde bir çocuk ayakkabısı. Tek bir tane.", "A shopping cart stood between the shelves. Inside it was a child's shoe. Just one.", "deniz@L/worried/flash komur@R/worried", "dark", "hb", "in")),
    ("Hiçbir şeye dokunma", S("market_koridor", "an", "Çantama dört şişe su, iki paket bisküvi ve bir paket pil koydum. Pil. Altından değerliydi artık.", "I put four bottles of water, two packs of crackers, and a pack of batteries in my bag. Batteries. Worth more than gold now.", "komur@R/neutral deniz@L/neutral", "dark", "", "in")),
    ("Sensin. Sensin be.", S("market_kasa", "e", "Ben de seni aradım Kömür. Annen beni aradı ilk gece. Kömür'ü bul dedi. Kömür'e git dedi.", "I was looking for you too, Inky. Your mom called me that first night. Find Inky, she said. Go to Inky.", "emre@kasa/worried komur@C/surprised/f-1", "dark", "", "in")),
    ("Sensin. Sensin be.", S("market_kasa", "k", "Annem mi? Onunla konuştun mu? Nerede o?", "My mom? You talked to her? Where is she?", "emre@kasa/worried komur@C/scared/f-1", "dark", "", "in")),
    ("Nerede o?", S("market_kasa", "e", "Hastanedeydi. Hasta getiriyorlarmış, durmadan. Sonra telefon kesildi. Arkada çığlıklar vardı.", "At the hospital. They kept bringing in patients, nonstop. Then the line went dead. There was screaming in the background.", "emre@kasa/worried komur@C/worried/f-1", "dark", "hb", "in")),
    ("Göster dedim.", S("market_koridor", "an", "Emre geri çekildi. Arkasındaki raf sallandı. Bir kavanoz yere düştü ve parçalandı. Ses, bütün markette yankılandı.", "Josh stepped back. The shelf behind him wobbled. A jar fell and shattered. The sound echoed through the whole store.", "emre@C/scared deniz@L/angry/flash/f1", "dark", "glass hb", "shake")),
],
8: [
    ("Kuzenim karanlıkta", S("market_kasa", "an", "Elimde Emre'nin bıraktığı ceket kalmıştı. Kolunun içi kırmızıydı. Bana yalan söylemişti. Çünkü korkmuştu.", "I was left holding the jacket Josh left behind. The inside of the sleeve was red. He lied to me. Because he was scared.", "komur@C/worried/f-1", "dark", "hb", "in")),
    ("Ana caddede gerçekten", S("sokak_alcak", "an", "Işığın altında nefes nefese durduk. Deniz'in elleri titriyordu. Benimkiler de.", "We stood under the light, out of breath. Dana's hands were shaking. Mine too.", "", "night", "hb", "in")),
],
9: [
    ("Kırmızı ışığın altında", S("metro_tunel", "an", "Duvarlarda yazılar vardı. Tebeşirle. Gece gelme. Sesleri dinleme. Annem değildi.", "There was writing on the walls. In chalk. Don't come at night. Don't listen to the voices. It wasn't my mom.", "deniz@C/worried komur@L/scared", "dark", "red hb", "in")),
    ("Sonra tekrar eğdi", S("metro_tunel", "an", "Deniz bana bir şey fısıldadı. Uyurken bile dinliyorlar. Uyurken bile öğreniyorlar.", "Dana whispered something to me. They listen even when they sleep. They learn even when they sleep.", "deniz@C/scared komur@L/scared", "dark", "red breath", "in")),
    ("Bir saat sonra", S("metro_tunel", "an", "Deniz durdu. Kulağını rayın üstüne koydu. Titreşim vardı. Ama tren değildi. Ayak sesiydi.", "Dana stopped. She put her ear to the rail. It was vibrating. But it wasn't a train. It was footsteps.", "deniz@C/scared komur@L/scared", "dark", "red hb", "in")),
    ("İyi. Onlar güneşi", S("metro_peron", "an", "Elinde bir defter vardı. İçinde gün gün notlar. Onların değişimini yazıyordu. Sayfalar doluydu.", "He had a notebook. Notes, day by day. He was writing down how they were changing. The pages were full.", "hikmet@C/neutral komur@R/curious", "night", "gen", "in")),
],
11: [
    ("Gidin! Kanala!", S("atolyekaranlik_genis", "an", "Hikmet usta projektörü yere koydu ve şeyin üstüne yürüdü. Arkasında kaldı. Bize kaçış yolunu açıyordu.", "Walt set the spotlight down and walked straight at the thing. He stayed behind. He was clearing our way out.", "hikmet@C/angry/flash", "dark", "slam hb", "shake")),
    ("Şimdi de soldan", S("sokak_ara", "an", "Durdum. Hangisi gerçekti? Hangi ses bir insana aitti? Hiçbir fikrim yoktu.", "I stopped. Which one was real? Which voice belonged to a person? I had no idea.", "komur@C/scared/flash", "dark", "hb", "in")),
    ("Bekledim. Uzakta", S("sokak_genis", "an", "Bir an sevindim. Sonra aklıma geldi. Onlar da beni duymuştu. Üç kere yak söndür. Artık onlar da biliyordu.", "For a second I was relieved. Then it hit me. They had heard me too. Flash three times. Now they knew it too.", "komur@C/scared", "dark", "hb", "in")),
    ("Sabaha kadar bir arabanın", S("sokak_alcak", "an", "Bir tanesi arabanın yanına çömeldi. Yüzü, benim yüzümden bir karış uzaktaydı. Gözleri kapalıydı. Dinliyordu.", "One of them crouched next to the car. Its face was a hand's width from mine. Its eyes were closed. It was listening.", "z@C/s1.15", "black", "breath hb", "in")),
    ("Deniz yoktu. Hikmet", S("sokakgun_genis", "an", "Elimde Hikmet ustanın verdiği yedek pil paketi vardı. Üstüne kalemle bir şey yazmıştı. Güneşi takip et.", "I was holding the spare battery pack Walt gave me. He'd written something on it in pen. Follow the sun.", "komur@C/worried", "day", "fog", "in")),
],
12: [
    ("Şehir sessizdi", S("sokakgun_alcak", "an", "Bir vitrinde, bir televizyon mağazasında, bütün ekranlar kapalıydı. Kendi yansımamı gördüm. Zayıflamıştım. Gözlerimin altı mosmordu.", "In a TV store window, every screen was black. I saw my own reflection. I'd gotten thin. Dark circles under my eyes.", "komur@C/worried", "day", "fog", "in")),
    ("Bir binanın girişine", S("sokakgun_genis", "an", "Camın öbür tarafından biri bana bakıyordu. Bir kadın. Yaşıyordu. Elini cama koydu. Sonra, kapıyı açmadan, başını salladı. Hayır.", "Someone was watching me from the other side of the glass. A woman. Alive. She put her hand on the glass. Then, without opening the door, she shook her head. No.", "komur@R/worried/f1", "dim", "hb", "in")),
    ("Günlüğü kapattım", S("dairegun_genis", "an", "Mutfak masasında iki tabak vardı. İki çatal. Biri yemek hazırlamış ve kapıyı açmaya gitmişti.", "There were two plates on the kitchen table. Two forks. Someone had made dinner, then went to open the door.", "komur@C/worried", "dim", "hb", "in")),
    ("Bir köprüyü geçerken", S("catigun_kenar", "an", "Nehrin üstünde bir martı süzülüyordu. Dünya bitmişti ama martılar bunu bilmiyordu.", "A gull glided over the river. The world had ended, but the gulls didn't know.", "komur@C/neutral", "night", "", "in")),
],
13: [
    ("Kapılar açıktı. Sahada", S("stadyum_saha", "an", "Çadırların içinde yataklar vardı. Battaniyeler. Ayakkabılar. Bir çocuğun boyama defteri. Ama kimse yoktu.", "Inside the tents were cots. Blankets. Shoes. A kid's coloring book. But no one.", "komur@C/worried", "night", "", "in")),
    ("Sesim tribünlerde", S("stadyum_saha", "an", "Bir panoda yüzlerce not vardı. Annemi arıyorum. Kardeşimi arıyorum. Buradayım, beni bekle.", "There was a board with hundreds of notes on it. Looking for my mom. Looking for my brother. I'm here, wait for me.", "komur@C/worried", "night", "hb", "in")),
    ("Sesim tribünlerde", S("stadyum_saha", "an", "Annemin adını aradım. Bulamadım. Ama bir notta Deniz yazıyordu. Kardeşimi arıyorum. Dün buradaydım.", "I looked for Mom's name. It wasn't there. But one note was signed Dana. Looking for my brother. I was here yesterday.", "komur@C/surprised", "night", "hb", "in")),
    ("Peki, buraya gelen", S("stadyum_tribun", "an", "Rüzgâr çadırların kapaklarını sallıyordu. Bir tanesinin içinden ritmik bir ses geliyordu. Tık. Tık. Tık.", "The wind rattled the tent flaps. From one of them came a rhythmic sound. Tap. Tap. Tap.", "", "night", "knock hb", "in")),
    ("Kabzasında, bir itfaiye", S("stadyum_saha", "an", "Demek buradaydı. Ya da birisi, onun fişek tabancasını buraya getirmişti.", "So he'd been here. Or someone had brought his flare gun here.", "komur@C/worried", "night", "hb", "in")),
    ("Hikmet usta sahanın öbür", S("stadyum_saha", "h", "Yanından ayrıldığım gece buraya geldim. Herkesi kurtarmak için. Geç kalmışım.", "After I lost you that night, I came here. To save everyone. I was too late.", "hikmet@far/worried/flash komur@C/worried", "night", "hb", "in")),
],
14: [
    ("İki fenerle bir daire", S("stadyum_saha", "an", "Bir tanesi ışığa elini uzattı. Eli dumanlar içinde kaldı. Geri çekmedi. Diğerleri onu izliyordu. Ne kadar dayanabileceğini öğreniyorlardı.", "One of them reached into the light. Its hand started smoking. It didn't pull back. The others were watching. Learning how much they could take.", "komur@C/scared/flash z@R/x-60", "dark", "hb", "in")),
    ("Bir şey söyleyemedim", S("stadyum_saha", "h", "Bak. Bu defteri al. İçinde her şey var. Ne öğrendiysem. Birine anlat bunları. Unutulmasın.", "Here. Take this notebook. Everything's in it. Everything I learned. Tell someone. Don't let it be forgotten.", "hikmet@L/neutral komur@C/worried", "dark", "", "in")),
    ("Bir şey söyleyemedim", S("stadyum_saha", "k", "Hikmet usta, lütfen. Başka bir yol vardır.", "Walt, please. There has to be another way.", "hikmet@L/neutral komur@C/worried", "dark", "", "in")),
    ("Bir şey söyleyemedim", S("stadyum_saha", "h", "Var. Sen o yoldan gideceksin. Ben buradan. Haydi. Koş.", "There is. You take that way. I'll take this one. Go on. Run.", "hikmet@L/happy komur@C/worried", "dark", "", "in")),
    ("Oyuncu tüneline daldım", S("metro_tunel", "an", "Defteri göğsüme bastırdım. Hikmet ustanın el yazısı. Gün bir, gün iki, gün üç. Son sayfa boştu.", "I held the notebook against my chest. Walt's handwriting. Day one, day two, day three. The last page was blank.", "komur@C/worried/flash", "dark", "hb", "in")),
],
15: [
    ("Hastanenin jeneratörü", S("hastane_koridor", "an", "Duvarlarda annemin el yazısı vardı. Hastaların isimleri, ilaç saatleri. Her şey düzenliydi. Hep düzenliydi.", "My mom's handwriting was on the walls. Patient names, medication times. Everything neat. She was always neat.", "komur@C/worried/f1", "dim", "flicker", "in")),
    ("Üçüncü katta, hemşire", S("hastane_koridor", "an", "Yaklaştıkça ayaklarım ağırlaştı. Bu sırtı tanıyordum. Bu saç tokasını ona ben almıştım. Doğum gününde.", "The closer I got, the heavier my feet felt. I knew that back. I bought her that hair clip. For her birthday.", "anne_z@masa/f1 komur@C/worried/f1", "dim", "hb", "in")),
    ("Kö... mür...", S("hastane_masa", "an", "Gözleri bir an soluklaştı. Parlaması azaldı. Sanki içinden biri yüzeye çıkmaya çalışıyordu.", "For a moment her eyes dimmed. The glow faded. Like someone inside was trying to come up for air.", "anne_z@masa/f1 komur@R/worried/f-1", "dark", "hb", "in")),
    ("Beni koruyordu", S("hastane_koridor", "an", "Koridordakiler durdu. Annemin karşısında. Birbirlerine baktılar. Kararsızdılar. İlk kez kararsızdılar.", "The ones in the hall stopped. Facing my mom. They looked at each other. Unsure. For the first time, unsure.", "anne_z@C/f-1 z@far z@far2", "dark", "hb", "in")),
],
16: [
    ("Plan yaptım", S("sokak_genis", "an", "Hikmet ustanın defterini açtım. Son sayfadan bir önceki sayfada bir harita vardı. Limana giden en aydınlık yol.", "I opened Walt's notebook. On the second-to-last page was a map. The brightest route to the harbor.", "komur@C/curious", "dark", "", "in")),
    ("Gece üçte bir şey", S("sokak_alcak", "an", "Bir köşede durdum ve arkamı döndüm. O da durdu. Yüzünü göremiyordum. Sadece gözlerini. Ve boyunu. Benim boyumdaydı.", "I stopped at a corner and turned around. It stopped too. I couldn't see its face. Only its eyes. And its height. It was exactly my height.", "z@far/f1 komur@C/scared/f-1", "dark", "hb", "in")),
],
17: [
    ("Dakikalar geçti", S("limangece_gemi", "an", "Hikmet ustanın defterini düşündüm. Annemin elini. Deniz'in mors ışığını. Nermin teyzenin kurabiyelerini.", "I thought about Walt's notebook. My mom's hand. Dana's Morse light. Mrs. Nora's cookies.", "komur@C/worried", "black", "", "in")),
    ("Dakikalar geçti", S("limangece_gemi", "an", "Ve bir karar verdim. Bu gece ölmeyecektim. Onlar için.", "And I made a decision. I was not going to die tonight. For them.", "komur@C/angry", "black", "hb", "in")),
    ("Geç kaldın", S("liman_gemi", "an", "Deniz o gece kardeşini aramaya stadyuma gitmiş. Bulamamış. Bir gemicinin telsizinden tahliyeyi duymuş. Ve beklemiş.", "That night Dana went to the stadium to look for her brother. She didn't find him. She heard about the evacuation on a sailor's radio. And she waited.", "deniz@R/worried komur@C/worried", "day", "", "in")),
    ("Gülmeye başladım", S("liman_gemi", "an", "Hikmet ustanın defterini ona gösterdim. Son sayfayı birlikte yazdık. Gün on yedi. Hayattayız.", "I showed her Walt's notebook. We wrote the last page together. Day seventeen. We're alive.", "deniz@R/happy komur@C/happy", "day", "", "in")),
    ("Bütün kanallar cızırtıydı", S("limangece_gemi", "an", "Gemi karanlık denizde ilerliyordu. Her yeri ışıklarla donatılmıştı. Kimse ışıkları kapatmayı düşünmüyordu.", "The ship cut through the dark sea. Lit up from bow to stern. Nobody even thought about turning the lights off.", "komur@C/neutral", "dark", "static", "in")),
],
1: [], 10: [("kepengin aralığından", S("atolye_genis", "an", "Hikmet usta defterine bir şey yazdı. Gün on. Kablolara dikkat. Sonra defteri kapattı ve uyumaya çalıştı.", "Walt wrote something in his notebook. Day ten. Watch the cables. Then he closed it and tried to sleep.", "hikmet@C/neutral komur@L/worried", "night", "gen", "in"))],
}
