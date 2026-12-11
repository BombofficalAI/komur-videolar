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
- **Sonu asla açık etme**, fragman yok. Her Shorts açıklamasında bir önceki günün videosunun linki.

## YENİ KURALLAR (kullanıcı, 9 Ara 2026)
- **Eşyalar artık konuşmaz.** Hiçbir yeni videoda konuşan eşya, yüzü olan eşya karakteri yok. Sadece Kömür ve insanlar.
- 7 bölümlük neşeli zombi Shorts senaryosu (kod/episodes/zombi.py) iptal, yüklenmez.
- Yeni ana proje: ZOMBI_SERISI.md (17 bölüm, karanlık, sinematik, her bölüm en az 3 dk). Hafta sonu (12-13 Ara) zamanlanmış görevle üretilip yüklenecek.
- **Animasyon stili (11 Ara):** "Çubuk Adam" kanalı (@cubukadam.anlatiyor) gibi: 3D dünya + 2D karakter, sık kamera açısı, ortada kelime kelime altyazı. Ayrıntı ve bulut hattı: ZOMBI_SERISI.md "ANİMASYON STİLİ".
- 23-29 Ara Shorts slotları boş. Kullanıcıya sorulmadan doldurulmaz.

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
| 9–16 Ara | TR+EN | Kedi 2 kat, Eşyalar Konuşsaydı 1-3, apartman, ağaç, beyin, çay (bkz. YUKLEME_PLANI.md) | planlı (8 Ara 21:20 kontrol) |
| 17–19 Ara | EN | beğeni, telefon, aile grubu | planlı |
| 17–18 Ara | TR | beğeni (u4atXPodu7U), telefon (gdE5paochGw) | planlı (11 Ara kontrol) |
| 19 Ara 08:50 | TR | Her 'Günaydın' Mesajında Evime 1 Kat Eklenseydi? (https://youtube.com/shorts/UdZg1Z7bRBc) | planlı (11 Ara) |
| 20 Ara | TR+EN | kumanda (v/kumanda_*.mp4) | YÜKLENMEDİ: konuşan eşya içeriyor (9 Ara kuralı). Kullanıcı kararı bekleniyor |

### Kontrol notu 11 Ara 2026 (14:00 UTC)
- Kuyruk: TR 19 Ara'ya, EN 19 Ara'ya kadar dolu. Uyarı/telif sorunu yok.
- TR son 28 gün: 4,0 B izlenme, 28,1 saat izlenme süresi, +9 abone (toplam 10). En iyiler: Kedim 2 kat (1,2 B), Özür (1,2 B), Eşyalar B1 (1,1 B). Trafik: %64 önerilen.
- EN son 28 gün: 435 izlenme, 1,7 saat, 0 abone. En iyi: Cat Doubled (356).
- Not: TR/EN "Telefonum Konuşsaydı" (18 Ara) konuşan eşya içeriyor; 9 Ara kuralından önce planlanmış, dokunulmadı, kullanıcıya soruldu.
- 20 Ara ve sonrası Shorts slotları boş (21-22 Ara yılbaşı/ayakkabı render hazır, 23-29 Ara kullanıcıya sorulmadan doldurulmaz).

## Fikirler
Fikirler artık FIKIRLER.md dosyasında. Saatlik araştırma görevi oraya ONAY BEKLİYOR olarak ekler; kullanıcı sohbette onaylar; günlük görev SADECE ONAYLANDI olanları üretir ve yayınlar.
