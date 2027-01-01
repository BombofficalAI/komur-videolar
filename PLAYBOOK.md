# Kömür / Inky — Kanal işletme kılavuzu (zamanlanmış görevler için)

## Kanallar
- TR: **Kömür | Ya Olsaydı?** — @komuryaolsaydi — Studio kanal kimliği `UCQOuWDrUsTZTdaHKf0pYXCw` — yayın 08.50 (GMT+3)
- EN: **Inky | What If?** — @whatifwithinky — `UCOHSAfnWpDnGr94HCZfVqcA` — yayın 08:50 New York = **16:50 GMT+3** (Kasım–Mart; yaz saatinde 15:50)
- İkisi de aynı Google hesabında (komuryaolsaydi@gmail.com). Kullanıcının Claude masaüstü uygulamasındaki **yerleşik tarayıcıda** oturum açık.
- Kanal değiştirmek: youtube.com/account → "Tüm kanallar" ya da doğrudan `studio.youtube.com/channel/<ID>` aç.

## YENİ YÖN (kullanıcı, 8 Ara 2026)
- **Shorts ağırlıklı kanal.** Her gün aynı saatte 1 Shorts: TR **08:50**, EN **16:50** (GMT+3). Uzun video sadece ara sıra.
- Konu hep aynı kalmasın: trendlere bak, "her saniye büyüseydi" dışında da formatlar dene. Geçmiş/ölmüş trendleri (ör. "lülülü aa duktur yok mu" trendi) YAPMA.
- **Seri formatı:** "Eşyalar Konuşsaydı" 3 bölümlük dikey seri (her bölüm 2:45–2:58, Shorts sınırı 3:00). Kod: `render_story.py`, senaryolar `episodes/seri1_b1.py` …
- Seri bitince "Ya olsaydı?" Shorts'larıyla devam. Yeni fikirler kullanıcı onayından sonra üretilir.
- **Ses:** TR anlatıcı/Kömür = Piper **fahrettin** (doğal, efektsiz). EN Inky = Kokoro **am_michael**. Eşyalara farklı ton (story_voice.py). Eski videolar yeniden seslendirilmez.
- **EN kanal ABD için:** başlık/açıklama/etiketler doğal ABD İngilizcesi, video dili "English (United States)", yükleme varsayılanları İngilizce. Ülke (ikamet) alanı gerçek bilgi olarak kalır.
- ~~Sonu asla açık etme~~ **(1 Oca 2027de değişti, aşağıdaki YENİ KURAL geçerli: hikâye videonun içinde biter).** Fragman yok. Her Shorts açıklamasında bir önceki günün videosunun linki.

## YENİ KURALLAR (kullanıcı, 9 Ara 2026)
- **Eşyalar artık konuşmaz.** Hiçbir yeni videoda konuşan eşya, yüzü olan eşya karakteri yok. Sadece Kömür ve insanlar.
- 7 bölümlük neşeli zombi Shorts senaryosu (kod/episodes/zombi.py) iptal, yüklenmez.
- Yeni ana proje: ZOMBI_SERISI.md (17 bölüm, karanlık, sinematik, her bölüm en az 3 dk). Hafta sonu (12-13 Ara) zamanlanmış görevle üretilip yüklenecek.
- **Animasyon stili (11 Ara):** "Çubuk Adam" kanalı (@cubukadam.anlatiyor) gibi: 3D dünya + 2D karakter, sık kamera açısı, ortada kelime kelime altyazı. Ayrıntı ve bulut hattı: ZOMBI_SERISI.md "ANİMASYON STİLİ".
- 23-29 Ara Shorts slotları: kullanıcı 21 Ara'da onayladı (23 güneş, 24 çanta, 25 dahi, 26 evrim, 27 sınav, 28 ciğer, 29 laf; TR 08.50 / EN 16:50). 23-25 Ara bilgisayar kapalı olduğu için geçti: güneş, çanta, dahi YENİ GÜN ONAYI BEKLİYOR, kullanıcı evet demeden başka günde yüklenmez. 26-29 Ara onaylı günlerinde geçerli.

## TAKAS (31 Ara 2026, kullanıcı: "Onları da değiştir", ses: "Ses 2 olacak")
Kural: önce YENİ dosyayı yükle ve aynı gün/saate planla, "Planlandı" göründüğünü kontrol et, ANCAK SONRA eskisini **Gizli**ye al. Silme yok. Yenisi yüklenemezse eskisi kalır. Yüklemeden önce bu tabloya ve Studio'ya bak, iki kez yükleme. Eskisi zaten yayındaysa hiçbir şey yapma, kullanıcıya sor.

| Gün | Yeni dosya | Eski TR video | Durum |
|---|---|---|---|
| 31 Ara 08:50 | v/canta_tr.mp4 | Xf3pKNGCog8 | ESKİSİ YAYINDA (31 Ara 08:50; 13:30da 397 izlenme). Dokunma, yükleme; kullanıcıya soruldu |
| 5 Oca 08:50 | v/kolay_tr.mp4 | lOqwykLTHvE | BEKLEME: YÜKLEME (1 Oca: sonu ve sesi yenileniyor; hazır olunca bu satır BEKLİYOR olur, en geç 4 Oca akşamı) |

Açıklamalarına "Seslendirme yapay zekâ ile yapılmıştır." satırı eklenir (ses modelinin lisansı istiyor).
**(31 Arada beğenilmedi, kullanma) Türkçe ses Ses 2 idi:** `kod/super_ses.py` (Supertonic 3, sid 5). Piper kullanılmaz. Render öncesi her satır konuşma tanımayla kontrol edilir, yanlış çıkan satır yeniden üretilir.

## YENİ KURAL (kullanıcı, 31 Ara 2026, "Evet bunları yap"): HİKÂYE VİDEODA BİTER
Kullanıcının sözü: "Bölümlerin sonu var ya son anda bırakıyor ya ona hikâyeyi bitirt böyle çok sıkıcı, bir gizem olsun heyecan olsun."
- **Her Short hikâyesini kendi içinde bitirir.** Son sahnede soru sorup bırakmak, son aşamadan önce kesmek yok. Bu kural eski "Sonu asla açık etme" kuralının ve zamanlanmış görevlerin isteminde geçen "sonunu asla açık etme / son aşamadan önce kes" maddesinin YERİNE geçer. Sırrı yalnız başlık, kapak ve açıklama saklar.
- **Kurgu:** 1) evden tanıdık küçük bir tuhaflık (ilk 2 saniye), 2) Kömür nedenini bulmak için peşine düşer, 3) her sahnede yeni bir iz, mekân daha karanlık ve daha uzak, 4) gerilim anı (gölge, el, kapı, ses), 5) gerçek cevap, 6) güldüren ya da ısıtan kapanış.
- **Beğendikleri (bu tarzda yap):** kargo, sepet, üst kattaki misket sesi, anneannenin misafir odası, poşet, halı, karne. Ortak yanları: tek bir gizem, iz sürme, aşağı/yukarı/içeri doğru yolculuk, sonda bir insanla karşılaşma.
- **Beğenmedikleri:** birbirinden kopuk şaka zinciri (ilk hâlleriyle sıra, dolmuş, pazartesi, asansör, kablo, bulut, pazarlık). Yedisi de gizem hikâyesi olarak yeniden yazıldı.
- **Ses:** Ses 1, 2, 3 (Supertonic) BEĞENİLMEDİ, yeni Türkçe videoda kullanma. Yeni ses seçimi bekleniyor.
- **Part 2 kuralı:** bir partinin son videosu yayınlandıktan sonra, o partinin en çok izleneni çok izlendiyse onun 2. bölümü yapılır. 7-20 Oca partisi için bakış günü 22 Oca (zamanlamayı kanalın sohbeti takip ediyor). 2. bölüm de kendi içinde biter.

## YENİ KURAL (kullanıcı, 28 Ara 2026)
- **"Galata kulesi figürü ve benzetmesi kullanma."** Galata Kulesi hiçbir videoda yok: ne çizim (arka plan, silüet, nesne, kapak), ne konuşmada, ekrandaki yazıda, başlıkta ya da açıklamada benzetme. TR ve EN, sonraki partiler dahil. Eski şablonlarda (`gen_ocak.py`, `gen_hafta3.py`, `render_scale.py` "tower") var; yeni videoda o nesneyi ve metni kullanma.
- **"Hepsini shorts olarak yap."** 7-20 Oca partisi yalnız dikey Shorts.
- Yeni üretim hattı: `kod/hikaye/` (3D mekân plakası + 2D karakter), adımlar `kod/hikaye/README.md`. Kanal rehberi: REHBER.md.

## Üretim (bulut çalışma alanında)
```
git clone https://github.com/BombofficalAI/komur-videolar   # (add_repo push ile ekle)
cd komur-videolar/kod && bash kurulum.sh                       # paketler + ses modelleri
python3 render_story.py  episodes/seri1_b1.py tr ../v/x_tr.mp4          # hikâye serisi (dikey)
python3 render_hero.py   episodes/shortS03_tr.json ../v/x_tr.mp4       # büyüyen kahraman Shorts'u
python3 render_long.py   episodes/long001_boy.json tr ../v/x_tr.mp4     # "boy/ölçek" şablonu
python3 render_weight.py episodes/long002_kilo.json tr ../v/x_tr.mp4    # "kilo/kara delik" şablonu
python3 trailer.py episodes/<ep>.json tr ../v/<long>.mp4 ../v/<short>.mp4
python3 thumb.py / thumb2.py   # küçük resim örnekleri
```
- Yeni bölüm = yeni JSON (TR+EN metin, aşamalar, nesneler). Gerçek bilgileri hesapla ve doğrula (boy = 1.75 + oran×saniye; kilo = 70×2^saat).
- `--preview DIR` ile kareleri kontrol et, sonra tam render.
- Çıktıyı `v/` klasörüne koy, commit + `git -c push.negotiate=true push`.

## Yükleme (yerleşik tarayıcı, studio.youtube.com)
1. Oluştur (#create-icon) → "Video yükle".
2. Dosyayı GitHub raw'dan çek ve seçiciye ver (büyük dosyada önce arka planda fetch et, sonra ayrı çağrıda ata):
```js
window.__kb=null; fetch('https://raw.githubusercontent.com/BombofficalAI/komur-videolar/main/v/<DOSYA>.mp4').then(r=>r.blob()).then(b=>window.__kb=b);
// sonraki çağrı:
function allInputs(r,o=[]){r.querySelectorAll('*').forEach(e=>{if(e.tagName==='INPUT'&&e.type==='file')o.push(e);if(e.shadowRoot)allInputs(e.shadowRoot,o)});return o}
const inp=allInputs(document).find(i=>i.name==='Filedata'); const dt=new DataTransfer();
dt.items.add(new File([window.__kb],'<ad>.mp4',{type:'video/mp4'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true}));
```
3. Başlık (1280x900 görünümde ~297,185) → ctrl+a → yaz; açıklama (~297,275): kanca + bölümler + müzik/ses kredisi + hashtag.
4. "Hayır, çocuklara özel değil" (find ile bul) → İleri ×3 → "Planlayın" (~297,384) → tarih seçici (~195,311), saat (~292,311) → Planla (~661,510).
5. Shorts açıklamasına tam videonun linkini yaz. Uzun video yayınlandıktan sonra Shorts'un "İlgili video" alanına uzun videoyu bağla.
- Özel küçük resim için kanalın telefonla doğrulanması gerekir (youtube.com/verify — kodu kullanıcı girer). Doğrulandıysa thumb PNG'yi küçük resim inputuna aynı yöntemle ver.

## Kontrol (her çalışmada)
- Studio → İçerik: planlı videolar doğru saatte mi, işleme/telif uyarısı var mı.
- Analizler: izlenme, abone, ortalama izleme süresi, TO (tıklama oranı). En iyi giden konuya benzer bir sonraki bölümü seç.
- Yorumlarda en çok istenen fikri bir sonraki bölüm yap.

## Yayınlanan / planlanan
| Tarih (GMT+3) | Kanal | Video | Durum |
|---|---|---|---|
| 6 Ara 08:50 | TR | Eğer Her Saniye 1 CM Uzasaydım? (https://youtu.be/KIy2nblwYhI) | yayınlandı |
| 6 Ara 16:50 | EN | What If I Grew 1 CM Every Second? (https://youtu.be/uysuBUsskVk) | yayınlandı |
| 7 Ara | TR/EN | Her özür dilediğimde 1 cm uzasaydım? Shorts | yayınlandı (TR 1,1 B izlenme) |
| 7 Ara 02:00 | EN | Teaser Short 1 (v/teaser001_en.mp4) | atlandı: tarih geçti, 8 Ara yeni yönde merak fragmanı yok |
| 8 Ara | TR | Eğer Her Saat Kilom 2 Katına Çıksaydı? (https://youtu.be/luOi5lGJ8tU) | yayınlandı |
| 8 Ara | EN | What If My Weight Doubled Every Hour? (https://youtu.be/T6dfhpj3mec) | yayınlandı |
| 7–8 Ara | TR/EN | Bölüm 2 merak Shorts'u | atlandı: tarih geçti, yeni yön (günde 1 bağımsız Shorts) |
| 9 Ara | TR+EN | Kedim 2 kat Shorts | yayınlandı (TR 1,26 B, EN 364) |
| 10–12 Ara | TR+EN | Eşyalar Konuşsaydı 1-3 | SİLİNDİ (11 Ara 14:00–19:40 UTC arası, konuşan eşya kuralı; iki kanalda da yok) |
| 12 Ara 08:50 | TR | Kedimin Tüyleri Her Saniye 1 CM Uzasaydı? (uzun, https://youtu.be/4DZ8oclolDo) | planlı (11 Ara 20:30 UTC) |
| 12 Ara 16:50 | EN | What If My Cat's Fur Grew 1 CM Every Second? (uzun, https://youtu.be/AxnBcAyPon4) | planlı (11 Ara 20:30 UTC) |
| 13–16 Ara | TR+EN | apartman, ağaç, beyin, çay (bkz. YUKLEME_PLANI.md) | planlı; 13 Ara açıklamalarındaki silinmiş "Eşyalar FİNAL" linki kedi tüyü videosuyla değiştirildi |
| 17, 19 Ara | EN | beğeni, aile grubu | planlı |
| 17 Ara | TR | beğeni (u4atXPodu7U) | planlı |
| 18 Ara | TR+EN | Telefonum Konuşsaydı | SİLİNDİ (konuşan eşya). 08:50/16:50 Shorts slotu boş; akşam zombi bölümleri (TR 20:50 / EN 03:50) planlanınca gün dolu sayılır |
| 19 Ara 08:50 | TR | Her 'Günaydın' Mesajında Evime 1 Kat Eklenseydi? (https://youtube.com/shorts/UdZg1Z7bRBc) | planlı (11 Ara) |
| 20 Ara | TR+EN | kumanda (v/kumanda_*.mp4) | YÜKLENMEDİ: konuşan eşya içeriyor (9 Ara kuralı). Yerine #2 kondu |
| 20 Ara 08:50 / 16:50 | TR+EN | Her Milisaniyede 1 TL Kazansaydım? / What If I Earned $1 Every Millisecond? (v/para_*.mp4; TR 1PrSrtQwwBo, EN sHUw0_rmE74) | planlı (19 Ara) |
| 21 Ara 08:50 / 16:50 | TR+EN | Her Alkışım 2 Kat Daha Gürültülü Olsaydı? / What If Every Clap Was 2x Louder? (v/alkis_*.mp4; TR YJUz-WR4oQY, EN LZDJjAu51OM) | planlı (19 Ara) |
| 22 Ara 08:50 / 16:50 | TR+EN | Her Saniye %1 Daha Radyoaktif Olsaydım? / What If I Got 1% More Radioactive Every Second? (v/radyo_*.mp4; TR D3VzCJ4Gg-8, EN 9Z2bZRQNTUE) | planlı (19 Ara) |
| 23 Ara → 1 Oca | TR+EN | Güneş Her Saniye 5 KM Yaklaşsaydı? / What If the Sun Got 3 Miles Closer Every Second? (v/gunes_*.mp4, açıklamalar YUKLEME_PLANI.md) | 1 Oca'ya planlandı (kullanıcı 25 Ara onayı; TR aL2rM42faQY, EN kTd_m41EECs) |
| 26 Ara–4 Oca 08:50 / 16:50 | TR+EN | evrim 3D, sınav, ciğer, laf, dahi, çanta, güneş, kısalma, gülme, yarı (ID'ler YUKLEME_PLANI.md) | planlı (25 Ara 17-18 UTC zamanlanmış görev) |
| 5–6 Oca 08:50 / 16:50 | TR+EN | kolay gelsin (#10: TR lOqwykLTHvE, EN noObfPD_wxk), lag (#11: TR Y1MJ5Swu0r0, EN U8tdj042EFk) | planlı (26 Ara 19:20–19:40 UTC zamanlanmış görev) |
| 7–20 Oca 08:50 / 16:50 | TR+EN | misket, sıra, dolmuş, pazartesi, asansör, kablo, bulut, pazarlık, kargo, sepet, misafir, poşet, halı, karne (başlık/açıklama YUKLEME_PLANI.md) | YENİLENİYOR (1 Oca): TR sesi bekleniyor, v/ içindeki TR dosyaları ESKİ hâl. Kullanıcı listeye evet demeden yükleme |

### Kontrol notu 11 Ara 2026 (14:00 UTC)
- Kuyruk: TR 19 Ara'ya, EN 19 Ara'ya kadar dolu. Uyarı/telif sorunu yok.
- TR son 28 gün: 4,0 B izlenme, 28,1 saat izlenme süresi, +9 abone (toplam 10). En iyiler: Kedim 2 kat (1,2 B), Özür (1,2 B), Eşyalar B1 (1,1 B). Trafik: %64 önerilen.
- EN son 28 gün: 435 izlenme, 1,7 saat, 0 abone. En iyi: Cat Doubled (356).
- Not: TR/EN "Telefonum Konuşsaydı" (18 Ara) konuşan eşya içeriyor; 9 Ara kuralından önce planlanmış, dokunulmadı, kullanıcıya soruldu.
- 20 Ara ve sonrası Shorts slotları boş (21-22 Ara yılbaşı/ayakkabı render hazır, 23-29 Ara kullanıcıya sorulmadan doldurulmaz).

### Kontrol notu 11 Ara 2026 (20:30 UTC, zamanlanmış görev)
- Eşyalar Konuşsaydı 1-3 ve Telefonum Konuşsaydı iki kanaldan da silinmiş (konuşan eşya kuralı). 12 Ara boş kalınca ONAYLANDI #3 (kedi tüyü uzun video, long003) iki kanala planlandı. long003_en bozuktu (moov yok), am_michael ile yeniden render edildi (3:01).
- TR zombi B1 "Gizli" yüklü; EN zombi B1 yüklemesi "Beklemede" (yarım kalmış, başka oturum). Zombi yayınları ZOMBI_SERISI.md planına göre TR 13 Ara 20:50, EN 14 Ara 03:50'de başlıyor.
- İstatistikler (28 gün, 10 Ara'ya kadar): TR 4,0 B izlenme, 28,1 saat, +9 abone (toplam 10), %64 önerilen. EN 435 izlenme, 1,7 saat, 0 abone, %21 arama. TO verisi Shorts ağırlıklı olduğundan anlamlı değil.
- Kuyruk: 12–17 Ara iki kanalda dolu; 18 Ara sabah slotu boş (zombi akşam bölümü planlanınca dolu), 19 Ara dolu.

### Kontrol notu 19 Ara 2026 (07:30 UTC, zamanlanmış görev)
- Kuyruk 19 Ara'da bitiyordu (TR 19 Ara yayında, EN 19 Ara 16:50 planlı). ONAYLANDI #2, #4, #5'ten TR+EN Shorts üretildi ve 20-22 Ara'ya planlandı. Yeni şablon: render_hero.py `money` / `sound` / `glow` kahramanları + `fmt: amount`; senaryolar episodes/gen_ya2.py.
- 19 Ara TR (UdZg1Z7bRBc) ve EN (y_W1OUofOjQ) açıklamalarındaki silinmiş "Telefonum konuşsaydı" linkleri 17 Ara beğeni videosuna çevrildi.
- Zombi serisi durmuş: sadece TR B1 yayında; EN B1 Studio'da "İşlenme sonlandırıldı / Video yüklenemedi". B2-17 render edilmedi.
- İstatistik (28 gün, 17 Ara'ya kadar): TR 11,2 B izlenme, 78,2 saat, +20 abone (toplam 21), %59 önerilen; en iyi: Çay (1,4 B), Apartman (1,2 B), Kedi 2 kat (1,2 B). EN 3,4 B izlenme, 17,7 saat, +5 abone (toplam 5), %66 önerilen, %22 arama; en iyi: Ağaç (1,2 B), Beğeni (1,2 B). TO Shorts ağırlıklı olduğu için gösterilmiyor.
- Not: episodes/begeni_en.json'un sosyal öğeleri Türkçe (17 Ara EN Shorts'unda Türkçe bildirim olabilir).

### Kontrol notu 20 Ara 2026 (07:40 UTC, zamanlanmış görev)
- Studio: 20 Ara TR para Shorts'u yayında (ilk 1 sa 49 dk'da sadece 1 izlenme — önceki Shorts'lar ~1,2 B'ye çıkıyordu, sonraki çalışmada kontrol et); EN para 20 Ara 16:50, alkış 21 Ara, radyo 22 Ara iki kanalda planlı. Uyarı/kısıtlama yok.
- İstatistik (28 gün, 18 Ara'ya kadar): TR 12,5 B izlenme, 84,7 saat, +21 abone (toplam 21), %58 önerilen; en iyi: Çay (1,4 B), Apartman (1,2 B), Kedi 2 kat (1,2 B). EN 3,4 B izlenme, 17,7 saat, +5 abone (toplam 7), %66 önerilen, %22 arama; en iyi: Ağaç (1,2 B), Beğeni (1,2 B). 'Günaydın' EN ilk 18 saatte 1,2 B, ort. izleme %43. TO Shorts ağırlıklı olduğu için gösterilmiyor.
- Kuyruk 22 Ara'da bitiyor. Onaylı tek fikir #6 güneş: yeni `sun` kahramanıyla (render_hero.py draw_sun/draw_heat, episodes/gen_gunes.py) TR 62,9 sn + EN 73,9 sn render edildi, push edildi; 23-29 Ara kuralı yüzünden planlanmadı. Sonra onaylı fikir kalmıyor (#7-#18 ONAY BEKLİYOR).

### Kontrol notu 25 Ara 2026 (16:42 UTC, zamanlanmış görev)
- Kullanıcının 25 Ara 19:31 onayıyla 26 Ara–4 Oca iki kanala planlandı (20 Shorts, TR 08.50 / EN 16:50 GMT+3). Studio İçerik listesinde hepsi "Planlandı", doğru tarihte. Uyarı/telif yok.
- **Günlük yükleme sınırı: kanal başına 10 video** (telefon doğrulaması yok). 11. yüklemede "Günlük yükleme sınırına ulaşıldı" çıkıyor; doğrulama kullanıcı işi. 5-6 Oca (kolay, lag) iki kanalda da sonraki çalışmada yüklenecek; kuyruk şu an 4 Oca'ya kadar dolu.
- Not: "Video yayınlandı" başlıklı onay penceresi bazen planlı videoda da çıkıyor; asıl kontrol Studio listesindeki "Planlandı" durumu.
- Yükleme ipucu: başlık kutusuna computer.type yerine execCommand('insertText') kullan; kutuda "\n" kalırsa "Yeni satırlara izin verilmez" hatası verir, metin düğümünden \n silinip input olayı gönderilince düzelir. Tarih: #datepicker-trigger tıkla, açılan input'u seç, "27 Ara 2026" yaz + Enter; saat input'u seç, "08:50" yaz + Enter. Saat dilimi varsayılan GMT+0300.
- İstatistik (28 gün, 27 Kas–24 Ara): TR 15,1 B izlenme, 100,6 saat, +21 abone (toplam 21), %56 önerilen; en iyi: Çay (1,4 B), Günaydın (1,3 B), Apartman (1,2 B); radyo Shorts'u ilk 3,5 günde 1,2 B, ort. izleme %70. TR para Shorts'u hâlâ 20 izlenmede (diğerleri ~1,2 B). EN 6,4 B izlenme, 33,2 saat, +8 abone (toplam 8), %60 önerilen, %26 arama; en iyi: Günaydın, Ağaç, Beğeni (her biri 1,2 B); radyo EN 124 izlenme. TO Shorts ağırlıklı olduğu için gösterilmiyor.
- Onay bekleyen fikir: 1 (#13 çay karıştırma). 7 Oca slotu boş (gelecek cuma görevi).

### Kontrol notu 25 Ara 2026 (19:20 UTC, zamanlanmış görev)
- Studio: iki kanalda 26 Ara–4 Oca 10'ar Shorts "Planlandı", doğru tarihte; uyarı/kısıtlama yok, artık taslak yok.
- 5 Oca kolay (TR) yüklemesi denendi: "Günlük yükleme sınırına ulaşıldı" (önceki 10 yükleme ~2 saat önceydi, sınır 24 saatte açılıyor). Yarım yükleme listede kalmadı. EN'de de aynı saatte 10 yükleme yapıldığı için denenmedi. kolay + lag (5-6 Oca) iki kanalda 26 Ara 18 UTC sonrası ilk çalışmada yüklenecek.
- 7 günlük pencere (25 Ara–1 Oca) dolu; yeni bölüm gerekmedi. Onaylı ama yüklenmemiş: #10, #11. Onay bekleyen: #13.
- İstatistik değişmedi (veri 24 Ara'ya kadar): TR 15,1 B izlenme, 100,6 saat, +21 abone (toplam 21); radyo Shorts'u 1,2 B, ort. izleme %70. EN 6,4 B izlenme, 33,2 saat, +8 abone (toplam 8); radyo EN 124 izlenme, %44. TO Shorts ağırlıklı olduğu için gösterilmiyor.

### Kontrol notu 26 Ara 2026 (19:20 UTC, zamanlanmış görev)
- kolay (#10, 5 Oca) ve lag (#11, 6 Oca) iki kanala yüklendi ve planlandı (TR 08:50, EN 16:50, GMT+0300). Günlük sınır sorun çıkarmadı. İki kanalda 26 Ara–6 Oca hepsi "Planlandı"; uyarı/telif yok. TR'de eski bir kedi taslağı duruyor (dokunulmadı).
- Kuyruk 6 Oca'ya kadar dolu (7 günlük pencere 2 Oca'ya kadar). 7 Oca boş: onaylı fikir kalmadı.
- 3D evrim (26 Ara): TR ilk 13,5 saatte 1,2 B izlenme, ort. izleme %43 (2D Shorts'lar gibi ~1,2 B'ye çıkıyor); EN ilk 5,5 saatte 10 izlenme, %16. 3D/2D kararı için 28 Ara'da karşılaştır.
- İstatistik (28 gün, 28 Kas–25 Ara): TR 15,5 B izlenme, 102,0 saat, +22 abone (toplam 22), %56 önerilen; en iyi: Çay (1,4 B), Günaydın (1,3 B), Apartman (1,2 B); 48 saatte 1.273. EN 6,4 B izlenme, 33,2 saat, +8 abone (toplam 8), %60 önerilen, %26 arama; en iyi: Günaydın, Ağaç, Beğeni (1,2 B'er); 48 saatte 18. TO Shorts ağırlıklı olduğu için gösterilmiyor.
- Yükleme ipucu: başlık/açıklama execCommand('insertText') + satırlar için insertLineBreak; "çocuklara özel değil" = tp-yt-paper-radio-button[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]; İleri = ytcp-uploads-dialog #next-button (hepsi shadow DOM taramasıyla). EN'de hashtag öneri listesi açık kalırsa Planlayın kutusu ~20 px aşağı kayar; tarih/saat kutusunun yerini ekran görüntüsüyle kontrol et. Planlanan videonun ID'si: dialog içindeki a[href*="youtube.com/shorts"].

### Kontrol notu 30 Ara 2026 (17:30 UTC, zamanlanmış görev)
- Studio: iki kanalda 31 Ara–6 Oca 7'şer Shorts "Planlandı", doğru tarihte; 26-30 Ara yayında. Uyarı/kısıtlama yok. TR'de eski kedi taslağı duruyor (dokunulmadı).
- 7 günlük pencere (30 Ara–6 Oca) dolu; yeni bölüm üretilmedi. ONAYLANDI fikir yok: #19-#32 "SEÇİLDİ, yayın onayı alınmadı" (videoları repoda yok). 7 Oca ve sonrası boş, kullanıcı onayı gerekiyor.
- İstatistik (28 gün, 2-29 Ara): TR 20,2 B izlenme, 120,5 saat, +27 abone (toplam 27), 48 saatte 2.348, %55 önerilen; en iyi: Çay (1,4 B), Günaydın (1,3 B), Alkış (1,2 B). Yeni Shorts'lar da ~1,1-1,3 B'de duruyor (evrim 1.273, sınav 1.143, ciğer 1.277, laf 1.101, dahi ilk 11,5 sa 1.103, ort. izleme %51). EN 6,9 B izlenme, 34,4 saat, +8 abone (toplam 8), 48 saatte 370, %56 önerilen, %30 arama; laf EN 259, dahi EN ilk 3,5 sa 87 (%56), ciğer 104, sınav 55, evrim 3D 29. TO Shorts ağırlıklı olduğu için gösterilmiyor.

## Fikirler
Fikirler artık FIKIRLER.md dosyasında. Saatlik araştırma görevi oraya ONAY BEKLİYOR olarak ekler; kullanıcı sohbette onaylar; günlük görev SADECE ONAYLANDI olanları üretir ve yayınlar.

### Hazırlık notu 25 Ara 2026 (cuma görevi "Kömür: 2 haftalık videoları hazırla")
- Kullanıcı 24 Ara: fikir seçimi ve üretim onaysız; YouTube'da yayın/planlama kullanıcı onayıyla. Cuma görevinin kendi seçtiği fikirler ONAYLANDI yapılmaz, "HAZIR, YAYIN ONAYI BEKLİYOR" yazılır.
- Cuma çalışması videoları üretti ama kaydedemedi (paylaşılan klasör ve push izni yoktu). Aynı gün görev oturumunda aynı senaryolarla yeniden üretildi ve buraya push edildi (TR+EN, 22 video): 26 evrim (#14), 27 sınav (#16), 28 ciğer (#9), 29 laf (#8) [onaylı günlerinde]; 30 dahi (#18), 31 çanta (#17), 1 Oca güneş (#6) [yeni gün onayı bekliyor]; 2-6 Oca kısalma (#7), gülme (#12), yarı (#15), kolay gelsin (#10), lag (#11) [yayın onayı bekliyor]. 7 Oca boş.
- Yeni kahramanlar render_hero.py: bag, breath, crowd, evo, fly; fmt "alt". render_v2.build_audio'daki yavaş np.convolve aynı sonucu veren cumsum ile değiştirildi (ses 10x+ hızlı). 4 çekirdekte 22 video ~13 dk.
- Zamanlanmış cuma görevi bulut oturumunda çalışır: repo o oturuma push yetkisiyle eklenmezse videolar kaybolur.
- 3D deneme: kod/film3d/evrim3d.py (Blender bpy 5.3.1, Cycles CPU, 540x960, 12 fps, ~5,5 sn/kare, 733 kare ≈ 70 dk) dünya ve Kömür'ü 3D çizer; yazılar render_hero.py ep["bg3d"] ile TR/EN ayrı eklenir (episodes/gen_evrim3d.py). Kareler repoya konmaz. Kullanıcı: 3D video 2 gün sonra en çok izlenen olursa 3D'ye geçilir, olmazsa 2D devam.
- kullanıcı 25 Ara 19:31 takvimi onayladı (görev başlığı "26 Aralık-6 Ocak takvimiyle Kömür videoları yayınlansın mı?"): 26 Ara 3D evrim, 27 sınav, 28 ciğer, 29 laf, 30 dahi, 31 çanta, 1 Oca güneş, 2 kısalma, 3 gülme, 4 yarı, 5 kolay gelsin, 6 lag; hepsi TR 08.50 / EN 16:50. Günü geçen bir video yeni bir güne kullanıcıya sorulmadan kaydırılmaz. 7 Oca boş (gelecek cuma).
