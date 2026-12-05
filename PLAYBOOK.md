# Kömür / Inky — Kanal işletme kılavuzu (zamanlanmış görevler için)

## Kanallar
- TR: **Kömür | Ya Olsaydı?** — @komuryaolsaydi — Studio kanal kimliği `UCQOuWDrUsTZTdaHKf0pYXCw` — yayın 08.50 (GMT+3)
- EN: **Inky | What If?** — @whatifwithinky — `UCOHSAfnWpDnGr94HCZfVqcA` — yayın 08:50 New York = **16:50 GMT+3** (Kasım–Mart; yaz saatinde 15:50)
- İkisi de aynı Google hesabında (komuryaolsaydi@gmail.com). Kullanıcının Claude masaüstü uygulamasındaki **yerleşik tarayıcıda** oturum açık.
- Kanal değiştirmek: youtube.com/account → "Tüm kanallar" ya da doğrudan `studio.youtube.com/channel/<ID>` aç.

## İÇERİK KURALI (kullanıcının açık isteği)
- **Sonu asla açık etme.** Giriş (hook) seslendirmesi, başlık, açıklama, küçük resim ve Shorts sonucu söylemez; sadece merak ettirir ("1 yıl sonra nerede oldum?", "83. saatte olanlara inanamayacaksın").
- **Shorts = bağımsız dikey merak videosu** (kod/render_short.py, episodes/teaserXXX_tr/en.json): hikâyeyi son aşamadan ÖNCE keser, son kartta "Cevap tam videoda, kanalda!" der. Uzun videodan kesilmiş fragman kullanma; sonucu gösteren Shorts yükleme.

## 7 GÜNLÜK PLAN KURALI (kullanıcı sadece hafta sonları Claude'a bakabiliyor)
- Kuyruk her zaman en az 7 gün ileriye dolu olsun. Bilgisayar açıkken (özellikle hafta sonu) eksik günlerin hepsini toplu üret ve planla.
- Kullanıcı hafta sonu yeni fikir onaylar; onaylı fikir biterse yeni bölüm üretme, özetle onay iste.
- 8–13 Ara planı (hepsi onaylı): 8 Salı özür dileme · 9 Çarşamba milisaniyede 1 TL · 10 Perşembe kedi tüyü · 11 Cuma alkış · 12 Cumartesi radyoaktif · 13 Pazar Güneş yaklaşıyor. Her gün: TR uzun 08.50, EN uzun 16:50, TR merak Shorts'u 18:00, EN merak Shorts'u ertesi gün 02:00 (GMT+3).

## Takvim kuralı
- Her gün: 1 uzun video (TR 08.50, EN 16:50 GMT+3) + o bölümün bağımsız merak Shorts'u (sonu göstermez) (TR 18:00 GMT+3, EN 02:00 GMT+3 ertesi gün = 18:00 NY).
- Her zaman en az 2 gün ileriye planlanmış video olsun. Planlı kuyruk 2 günün altına düşerse yeni bölüm üret.
- Kredi/limit sıkışıksa: uzun video yerine sadece yeni Shorts (25–40 sn, dikey) üret; çok sıkışıksa mevcut uzun videolardan yeni kesit fragmanlar çıkar (trailer.py, farklı "pick").

## Üretim (bulut çalışma alanında)
```
git clone https://github.com/BombofficalAI/komur-videolar   # (add_repo push ile ekle)
cd komur-videolar/kod && bash kurulum.sh                       # paketler + ses modelleri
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
| 6 Ara 08:50 | TR | Eğer Her Saniye 1 CM Uzasaydım? 1 Yıl Sonra Nerede Oldum? (https://youtu.be/KIy2nblwYhI) | planlı |
| 6 Ara 16:50 | EN | What If I Grew 1 CM Every Second? Where Am I After 1 Year? (https://youtu.be/uysuBUsskVk, başlık/açıklama düzeltildi) | planlı |
| 6 Ara 18:00 | TR | Merak Shorts'u 1 (v/teaser001_tr.mp4) | planlı |
| 7 Ara 02:00 | EN | Teaser Short 1 (v/teaser001_en.mp4) | yapılacak |
| 7 Ara 08:50 | TR | Eğer Her Saat Kilom 2 Katına Çıksaydı? 83. Saatte Olanlara İnanamayacaksın (v/long002b_tr.mp4, yeni giriş) | planlı |
| 7 Ara 16:50 | EN | What If My Weight Doubled Every Hour? (v/long002b_en.mp4, yeni giriş) | yapılacak |
| 7 Ara 18:00 / 8 Ara 02:00 | TR/EN | Bölüm 2 merak Shorts'u — render_weight için dikey sürüm yok; yeni bir dikey kilo şablonu yaz (sonu göstermeden) | yapılacak |

## Fikirler
Fikirler artık FIKIRLER.md dosyasında. Saatlik araştırma görevi oraya ONAY BEKLİYOR olarak ekler; kullanıcı sohbette onaylar; günlük görev SADECE ONAYLANDI olanları üretir ve yayınlar.
