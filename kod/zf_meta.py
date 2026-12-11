# Zombi Salgını yükleme bilgileri
import datetime as dt
NAMES = {1: ("İlk Gece", "The First Night"), 2: ("Karanlık", "Darkness"), 3: ("Kapı", "The Door"), 4: ("Ses", "The Voice"), 5: ("Parola", "The Password"),
         6: ("Çatı", "The Roof"), 7: ("Kuzen", "Cousin"), 8: ("Kural Değişti", "The Rules Changed"), 9: ("Metro", "The Subway"), 10: ("Jeneratör", "The Generator"),
         11: ("Taklit", "The Mimic"), 12: ("Gündüz", "Daylight"), 13: ("Stadyum", "The Stadium"), 14: ("Sürü", "The Horde"), 15: ("Anne", "Mom"),
         16: ("Son Işık", "The Last Light"), 17: ("Şafak", "Dawn")}
HOOK = {
 1: ("Elektrikler gittiğinde kapıyı çalan ilk kişi, en tanıdık olanıydı.", "When the power went out, the first knock came from someone he knew."),
 2: ("Gündüz sokaklar bomboştu. Peki onlar nereye gidiyordu?", "In daylight the streets were empty. So where did they go?"),
 3: ("Karşı binanın penceresinde tek bir uyarı vardı.", "There was a single warning taped to a window across the street."),
 4: ("Radyoda tek bir ses kalmıştı. Kapıda ise bambaşka biri.", "Only one voice was left on the radio. And someone else was at the door."),
 5: ("Bir kelimenin hayat kurtaracağını hiç düşünmemişti.", "He never thought a single word could save his life."),
 6: ("Çatılar tek güvenli yoldu. Şimdilik.", "The rooftops were the only safe path. For now."),
 7: ("Ailen bile olsa, kontrol et.", "Even if it's family. Check them."),
 8: ("Dün bilmedikleri bir şeyi bu gece öğrendiler.", "Tonight they learned something they didn't know yesterday."),
 9: ("Şehrin altındaki karanlık, tek yoldu.", "The darkness under the city was the only way through."),
 10: ("Işık onları uzak tutar. Gürültü onları çağırır.", "Light keeps them away. Noise calls them in."),
 11: ("Hangi ses gerçek?", "Which voice is real?"),
 12: ("Artık güvenli saat yok.", "There is no safe hour anymore."),
 13: ("Herkes oraya gitti. Peki herkes nerede?", "Everyone went there. So where is everyone?"),
 14: ("Bazı kahramanlar karanlığa fişekle girer.", "Some heroes walk into the dark with nothing but flares."),
 15: ("On beş gün yürüdü. Ve sonunda buldu.", "He walked for fifteen days. And finally, he found her."),
 16: ("Sekiz saat. Üç saatlik pil. Tek bir gece.", "Eight hours. Three hours of battery. One night."),
 17: ("Final. Şafağa kadar dayanabilecek mi?", "The finale. Can he last until dawn?"),
}
def title(n, lang):
    nm = NAMES[n][0 if lang == "tr" else 1]
    return f"Zombi Salgını | Bölüm {n}: {nm} #shorts" if lang == "tr" else f"Zombie Outbreak | Episode {n}: {nm} #shorts"
def desc(n, lang, prev_id=None):
    h = HOOK[n][0 if lang == "tr" else 1]
    if lang == "tr":
        s = h + "\n\nZombi Salgını, 17 bölümlük karanlık bir hayatta kalma serisi. Her bölümde zombiler biraz daha güçleniyor ve her bölümde yeni bir hayatta kalma kuralı var.\n\n"
        if prev_id: s += f"▶ Önceki bölüm: https://youtu.be/{prev_id}\n\n"
        s += "Sen olsan ne yapardın? Yorumlara yaz. Yeni bölümleri kaçırmamak için abone ol.\n\nMüzik: Komiku, HoliznaCC0 (CC0)\n\n#zombi #animasyon #hikaye #korku #hayattakalma"
    else:
        s = h + "\n\nZombie Outbreak is a dark 17-episode survival series. Every episode, the zombies get a little stronger, and every episode has a new survival rule.\n\n"
        if prev_id: s += f"▶ Previous episode: https://youtu.be/{prev_id}\n\n"
        s += "What would you do? Tell me in the comments. Subscribe so you don't miss the next episode.\n\nMusic: Komiku, HoliznaCC0 (CC0)\n\n#zombie #animation #story #horror #survival"
    return s
def when(n, lang):
    if lang == "tr": d = dt.date(2026, 12, 13) + dt.timedelta(days=n - 1); return d, "20:50"
    d = dt.date(2026, 12, 14) + dt.timedelta(days=n - 1); return d, "03:50"
AY = {12: "Ara", 1: "Oca"}
def when_str(n, lang):
    d, hm = when(n, lang); return f"{d.day} {AY[d.month]} {d.year}", hm

# ---- Ya Olsaydı 3D Shorts (101-114): TR 08:50, EN 16:50, 20 Ara - 2 Oca
import runpy as _rp, os as _os
_Y = _rp.run_path(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "episodes", "ya_a.py"))["EPS"]
def ya_title(n, lang):
    nm = _Y[n]["name"][0 if lang == "tr" else 1]
    return (f"{nm}? 😳 #shorts" if lang == "tr" else f"What If {nm}? 😳 #shorts")
def ya_desc(n, lang):
    if lang == "tr":
        return "Ya olsaydı? Kömür'ün gözünden bir ihtimal. Sen olsan ne yapardın? Yorumlara yaz 👇\n\nHer gün yeni bir Ya Olsaydı için abone ol.\n\n#shorts #yaolsaydı #animasyon #hikaye"
    return "What if? One possibility, through Inky's eyes. What would you do? Tell me in the comments 👇\n\nSubscribe for a new What If every day.\n\n#shorts #whatif #animation #story"
def ya_when_str(n, lang):
    d = dt.date(2026, 12, 20) + dt.timedelta(days=n - 101)
    return f"{d.day} {AY[d.month]} {d.year}", ("08:50" if lang == "tr" else "16:50")
