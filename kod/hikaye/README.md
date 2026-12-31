# Hikâye hattı (28 Ara 2026'dan beri yeni Shorts çizgisi)
1. `mekan.py <ad> <klasör>`: Blender (bpy) ile 3D mekân plakası + projeksiyon matrisi. `K=0.88 SM=12 TH=4` ile ~40 sn.
2. `kisi.py`: 2D karakter iskeleti (Kömür + 18 insan, 29 poz, 10 yüz). `esya.py`: nesneler (yüzlü nesne YOK). `efekt.py`: sentez ses efektleri.
3. `bolum/<id>.py`: bir video = sahne listesi (`S(mekân, TR söz, EN söz, çizim, kamera, efekt)`).
4. `sesler.py`: TR Supertonic 3 (Kömür = Ses 2, sid 5; diğerleri başka sid), EN Kokoro. Her TR satır konuşma tanımayla dinlenir, yanlışsa yeniden üretilir.
5. `python3 motor.py <id> <tr|en> --kare k.jpg` (kare tablosu, her videoda bakılır), `python3 motor.py <id> <tr|en> cikti.mp4`.
6. `meta.py`: başlık + açıklamalar, YUKLEME_PLANI.md'ye yazar.
