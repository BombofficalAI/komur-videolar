# ZOMBİ SALGINI — 17 bölümlük sinematik hayatta kalma serisi

Kullanıcının isteği (9 Ara 2026): 17 bölüm, karanlık, gerilimli, bir zombi filmi gibi. Her bölümde zombiler güçlenir. Neşeli, bebeksi ya da komik değil. Her bölümde bir hayatta kalma kuralı var. **Eşyalar konuşmaz** (kalıcı kural, bütün kanal için). Her bölüm **en az 3:00**.

Eski 7 bölümlük neşeli zombi Shorts senaryosu (kod/episodes/zombi.py) **iptal**. Yüklenmeyecek.

## Biçim
- 16:9 yatay, 1920x1080, 30 fps. Normal video olarak yüklenir, Shorts değil. Süre 3:10 – 4:15.
- Kanal adı ve başlıklar aynı kalır: TR "Zombi Salgını | Bölüm N: ..." / EN "Zombie Outbreak | Episode N: ...". Spoiler yok, fragman yok.
- Her bölüm açılışta 2-3 sn'lik soğuk açılış (cold open) ile başlar, sonra "ZOMBİ SALGINI — BÖLÜM N" başlık kartı, en sonda bir sonraki bölümün adını vermeyen kısa bir cliffhanger ve "Bölüm N+1 yarın" kartı.
- Her bölümün ortasında bir **HAYATTA KALMA KURALI #N** kartı (kısa, net, Kömür'ün sesiyle okunur).
- Oynatma listesi: "Zombi Salgını" (TR) / "Zombie Outbreak" (EN).

## ANİMASYON STİLİ (kullanıcı, 11 Ara 2026) — ÖNCELİKLİ
Kullanıcı referans verdi: "Çubuk Adam" kanalı (@cubukadam.anlatiyor), örnek Shorts: youtube.com/shorts/S8zbUXFJ_UY. İstek: "videoların animasyonunu bu kanaldaki gibi yap".
Referansın özellikleri:
- **3D dünya + 2D karakter.** Arka planlar yumuşak ışıklı, low-poly, oyun motoru görünümlü 3D sahneler (arabalar, binalar, sokak, ağaçlar, derinlik bulanıklığı, güçlü renk ve ışık). Karakterler bu 3D dünyanın içinde duran düz 2D çizgi karakterler.
- Kamera sık değişir: geniş plan, omuz üstü, yakın yüz, alçak açı. Her 2-4 saniyede bir yeni açı.
- Altyazı: ekranın ortasında **kelime kelime** beliren büyük beyaz, kalın siyah konturlu yazı (seslendirmeyle senkron).
- Üstte küçük yarı saydam kutuda anlatılan cümlenin tamamı.
- Birinci ağızdan anlatım ("Bu adam her gün...").
Kömür'ün kendi tasarımı değişmez. Sadece dünya, kamera ve altyazı bu stile geçer. Zombi serisi karanlık bir gece paletiyle aynı 3D görünümü kullanır.

### Bulutta 3D üretim hattı (11 Ara'da test edildi)
- `pip install --break-system-packages bpy==5.3.1` çalışıyor (Python 3.13). GPU yok, 2 çekirdek.
- **Cycles CPU, 24 örnek + denoise: 1920x1080 bir kare ≈ 2 dk.** Eevee daha yavaş ve daha karanlık (EGL yok); Cycles kullan.
- Her kareyi 3D render etmek imkânsız (~86 bin kare). Bunun yerine:
  1. Mekânları (apartman dairesi, merdiven boşluğu, gece sokağı, çatı, market, metro tüneli, atölye, stadyum, hastane, liman) Blender'da low-poly kur. Her mekândan 3-6 kamera açısı için **plaka** render et: renk + derinlik (Z) pass'i. Gece/gündüz/fener ışığı varyasyonları ayrı plaka. Plakalar TR ve EN için ortaktır. Toplam ~40-60 plaka ≈ 1.5-2 saat.
  2. Hareket 2.5D: plakada yavaş zoom/pan, derinlik haritasıyla hafif paralaks (OpenCV remap), sis/yağmur/toz katmanları.
  3. Karakterler ve zombiler cairo ile 2D çizilip plakanın üstüne, zemin çizgisine oturtulur (perspektife göre ölçek). Zombi gözleri karanlıkta parlar.
  4. El feneri: plakayı karartıp radyal maskeyle aydınlatma.
  5. Altyazı: ortada kelime kelime büyük yazı + üstte cümle kutusu.
- Örnek sahne kodu ve render: `kod/film3d/ornek_sokak_gece.py`, `kod/film3d/ornek_sokak_gece_cycles.png`. Kullanım: `python3 ornek_sokak_gece.py cycles cikti.png`.
- Zaman bütçesi: önce plakaları arka planda render et, bu sırada senaryoları yaz.

## Görsel dil (sinematik — basit değil)
- Kömür aynı karakter: siyah çöp adam, kırmızı kazak, mavi kot, kalın bağcıklı beyaz spor ayakkabı, gözler görünür, ağız sadece bağırırken/korkunca.
- İnsanlar da aynı çizgi stilinde ama farklı kıyafet/saç renkleriyle.
- Zombiler: aynı insanlar, solgun gri-yeşil ten, yırtık kıyafet, parlayan soluk gözler, sarsak yürüme. **Kan/vahşet yok** (YouTube uyumu); korku atmosferden gelir.
- Renk: soğuk mavi-yeşil gece paleti, düşük doz turuncu ışık kaynakları. Letterbox (üst/alt siyah bant), film greni, vinyet, hafif kamera sallantısı.
- Işık: el feneri konisi (radyal gradyan maske), mum, jeneratör ampulü, şimşek, çakar. Karanlıkta sadece zombi gözleri.
- Hava/doku: yağmur, sis, kül, titreyen floresan, sönen sokak lambaları, paralaks katmanlı şehir silüeti.
- Kamera: yavaş dolly/zoom, omuz üstü, kapı deliğinden bakış (fisheye), yukarıdan plan, ani kesmeler.
- Ses: alçak drone, kalp atışı, nefes, yağmur, uzak siren, kapı tıkırtısı, tırmalama, statik radyo. Müzik: repodaki gerilim parçaları (komiku_tension, holizna_tension_in_the_air) kısık.
- Seslendirme: TR anlatıcı/Kömür = Piper fahrettin, diğer insanlar fettah (farklı hız/perde). EN Kömür = Kokoro am_michael, diğerleri diğer Kokoro sesleri.
- **Taklit sesi:** zombi, taklit ettiği kişinin kendi sesiyle konuşur ama hafif perde kayması, yankı, gecikmeli ikinci ses ve cızırtıyla. Bu serinin imza efekti.

## Zombilerin evrimi (her bölüm bir adım güçlenir)
1. Yavaş, sese gelir. 2. Işığa duyarlı: güçlü ışık yakar, kaçırır; geceleri avlanır. 3. Eski evlerine, sevdiklerinin kapısına döner (hatırlar). 4. Duydukları sesleri taklit eder. 5. Taklitte anıları kullanır. 6. Gruplaşır. 7. Isırılan geç dönüşür, belirti saklanabilir. 8. Kapı kolu açmayı öğrenir. 9. Karanlık tünellerde yuvalanır. 10. Işığa giden kabloları koparmayı öğrenir. 11. Grubu bölmek için taklit eder. 12. Bulutlu gündüze dayanır. 13. Radyo yayını taklit eder (tuzak). 14. Sürü hâlinde, planlı saldırır. 15. Bazıları hâlâ birini tanır. 16. Fenerlerin pilini bitirmek için bekler. 17. Kömür'ün kendi sesini öğrenmiştir.

## Karakterler (sadece insanlar)
- Kömür / Inky — anlatıcı, yalnız yaşıyor, annesi şehrin öbür ucunda hastanede hemşire.
- Nermin Teyze / Mrs. Nora — alt kat komşusu, ilk gece dönüşür.
- Deniz / Dana — bisiklet lambalı, hızlı, sert bir hayatta kalan.
- Hikmet Usta / Walt — emekli itfaiyeci, jeneratör ve el feneri ustası.
- Kuzen Emre / Cousin Josh.
- Anne / Mom.

## Bölümler
1. **İlk Gece** — Elektrikler gider, haberlerde "saldırganlık vakaları". Gece Nermin Teyze kapıyı çalar. Kural #1: Gece kapıyı açma. Son: Isırıldığını gördüğü teyze, kapının arkasından adını söyler.
2. **Karanlık** — Sabah sokakta kimse yok. Kömür el fenerinin onları yaktığını keşfeder. Kural #2: Her zaman bir ışık kaynağın ve yedek pilin olsun. Son: Fener titrer, merdivende ayak sesi.
3. **Kapı** — Barikat, su ve yiyecek sayımı. Nermin Teyze her gece kendi kapısının önünde dikilir: hatırlıyorlar. Kural #3: Önce su. Son: Teyzenin yanında ikinci bir gölge.
4. **Ses** — El radyosu: "Stadyum güvenli bölge". Gece dışarıdan annesinin sesi: "Kömür, aç kapıyı." Kural #4: Tanıdık sese cevap verme. Son: Ses, sadece annesinin bildiği bir şeyi söyler.
5. **Parola** — Kömür taklitçilerin anıları da kullandığını anlar. Annesiyle eski bir parola hatırlar. Kural #5: Sevdiklerinle bir parola belirle. Son: Bina çatısından bir bisiklet lambası yanıp söner, mors gibi.
6. **Çatı** — Gündüz çatılardan geçiş, Deniz'le tanışma. Zombiler artık gruplar hâlinde. Kural #6: Yerde değil yüksekte ilerle. Son: Deniz'in bisiklet lambasının ışığı birini uyandırır.
7. **Kuzen** — Emre bir markette saklanıyor; kolunu saklıyor. Gerilim. Kural #7: Grubuna katılan herkesi kontrol et. Son: Gece yarısı Emre'nin gözleri karanlıkta parlar.
8. **Kural Değişti** — Zombiler kapı kolu açmayı öğrenmiş. Sığınak düşer, kaçış. Kural #8: Her sığınağın iki çıkışı olsun. Son: Kaçtıkları sokağın tüm lambaları tek tek söner.
9. **Metro** — Tek yol karanlık tüneller. Pil azalıyor. Hikmet Usta'yla tanışma. Kural #9: Işığını idareli kullan. Son: Tünelin içinden Deniz'in sesi gelir, oysa Deniz yanlarındadır.
10. **Jeneratör** — Hikmet Usta'nın jeneratörlü atölyesi. Işık onları uzak tutar ama gürültü çeker. Zombiler kabloları koparmayı öğrenir. Kural #10: Gürültü de bir ışıktır. Son: Jeneratör susar.
11. **Taklit** — Zombiler, grubu bölmek için herkesin sesini kullanır. Grup dağılır. Kural #11: Asla ayrılma; ayrılırsan buluşma noktası belirle. Son: Kömür yalnız kalır.
12. **Gündüz** — Bulutlu bir sabah, zombiler gündüz de dışarıda. Artık güvenli saat yok. Kural #12: Rutinine güvenme; onlar da öğreniyor. Son: Gökyüzünde bir işaret fişeği.
13. **Stadyum** — Güvenli bölgeye ulaşırlar. Boş. Radyo yayını bir zombinin taklidiymiş. Kural #13: Her yayını doğrula. Son: Stadyum kapıları kendiliğinden kapanır.
14. **Sürü** — Planlı sürü saldırısı. Hikmet Usta fişeklerle sürüyü üzerine çeker. Kural #14: Ölçülü cesaret, kurtarır. Son: Fişek ışığı tek tek söner.
15. **Anne** — Kömür hastaneye ulaşır. Annesi dönüşmüş ama hemşire masasında duruyor; onu tanır gibi duraksar ve parolanın yarısını söyler. Kural #15: Veda etmek de hayatta kalmanın parçası. Son: Kömür'ün feneri ilk kez annesine doğru söner.
16. **Son Işık** — Şafakta limandan bir gemi kalkacak. Gece boyu, pil biterken ışıktan ışığa geçiş. Kural #16: Şafağa kadar dayan. Son: Son pil biter, karanlık.
17. **Şafak** — Final. Güneş doğarken iskeleye koşu. Gemide güvendeler. Kural #17: Hayatta kalmak bir kural değil, bir karardır. Son: Gemi telsizinde şehirden bir ses: Kömür'ün kendi sesi, "Aç kapıyı."

## Durum (her çalışma bunu günceller)
| Bölüm | Senaryo | Render TR | Render EN | Yüklendi TR | Yüklendi EN |
|---|---|---|---|---|---|
| 1 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | eski render (3:18) | kuyrukta | YAYINDA 12 Ara (tyndLMkWVPQ), eski render | - |
| 2 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 3 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 4 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 5 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 6 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 7 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 8 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 9 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 10 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 11 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 12 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 13 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 14 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 15 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 16 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |
| 17 | hazır (zf_a/zf_b + zf_extra + zf_extra2) | kuyrukta | kuyrukta | - | - |

Notlar (12 Ara 09:30 UTC, zamanlanmış çalışma):
- TR Bölüm 1 eski yatay render ile 12 Ara'da yayına girmiş (Herkese açık). Yeniden yüklenmez. Yeni TR oynatma listesi "Zombi Salgını" oluşturuldu (PLUlMQQgxZLvg), B1 eklendi.
- EN Bölüm 1 eski yüklemesi Studio'da %74'te "Beklemede" asılı (tamamlanmamış). Dokunulmadı; yeni render yüklenecek.
- 11 Ara'da yatay denemeler silinip dikey 3D Shorts'a geçilmişti; bu çalışma görev talimatına ve bu dosyaya göre YATAY 16:9 normal video üretir (render_film.py varsayılanı artık ORIENT=h, 2D karakter).

## Yayın planı
- TR: her gün 20:50 GMT+3, 13 Ara'dan 29 Ara'ya.
- EN: her gün 03:50 GMT+3 (ABD akşamı 19:50 ET), 14 Ara'dan 30 Ara'ya.
- Günlük yükleme sınırı (~10/kanal/gün) yüzünden hepsi bir hafta sonunda yüklenemezse kalanlar sonraki çalışmaya kalır. Telefon doğrulaması yapılırsa sınır kalkar.
