from flask import Flask, render_template
import unicodedata, re

app = Flask(__name__)

# --- SLUGIFY ---
def slugify(value):
    value = unicodedata.normalize('NFKD', value).encode('ascii', 'ignore').decode('utf-8')
    value = re.sub(r'[^a-z0-9]+', '-', value.lower())
    return value.strip('-')

app.jinja_env.filters['slugify'] = slugify

# --- GENEL AYARLAR ---
config = {
    "telefon": "0555 555 55 51",
    "telefon_link": "+905555555552"
}

# --- SİTE BİLGİLERİ ---
site_bilgileri = {
    "site_adi": "Softsa Teknik Servis",
    "site_mail": "iletisim@softsa.com",
    "site_adres": "Ankara, Türkiye",
    "site_url": "https://www.softsa.com",
    "site_telefon": "+90 555 555 55 51"
}

# --- VERİLER ---
veri = {
    "kayseri": {
        "aciklama": "Kayseri genelinde profesyonel teknik servis hizmetleri sunuyoruz.",
        "ilceler": ["Melikgazi", "Kocasinan", "Talas", "Hacılar", "İncesu"]
    },
    "izmir": {
        "aciklama": "İzmir'de tüm ilçelere aynı gün servis hizmeti sağlıyoruz.",
        "ilceler": ["Konak", "Bornova", "Karşıyaka", "Buca", "Gaziemir"]
    }
}

# --- MARKALAR ---
markalar = {
    "Arçelik": "Arçelik beyaz eşya ve elektronik ürünlerde Türkiye’nin öncü markalarındandır. "
               "Profesyonel teknik servis hizmetimizle Arçelik cihazlarınız için hızlı ve güvenilir çözümler sunuyoruz.",
    "Bosch": "Bosch ürünleri için uzman servis ekibimizle arızalara kalıcı çözümler üretiyoruz. "
             "Orijinal yedek parça ve garantili onarım desteği sağlıyoruz.",
    "Siemens": "Siemens teknik servisi olarak profesyonel bakım, onarım ve yedek parça desteği sunmaktayız. "
               "Cihaz performansınızı ilk günkü hale getiriyoruz.",
    "Vestel": "Vestel markalı cihazlarınız için hızlı servis çözümleri. "
              "Aynı gün servis, uygun fiyat ve müşteri memnuniyeti garantisiyle çalışıyoruz."
}

# --- MARKA SERVİSLERİ ---
marka_servisleri = {
    "Arçelik": [
        "Buzdolabı Servisi",
        "Bulaşık Makinesi Servisi",
        "Çamaşır Makinesi Servisi",
        "Kombi Servisi",
        "Klima Servisi",
        "Televizyon Servisi",
        "Kurutma Makinesi Servisi"
    ],
    "Bosch": [
        "Buzdolabı Servisi",
        "Bulaşık Makinesi Servisi",
        "Çamaşır Makinesi Servisi",
        "Kombi Servisi",
        "Klima Servisi",
        "Televizyon Servisi",
        "Kurutma Makinesi Servisi"
    ],
    # diğer markalar...
}

# --- ROUTES ---
@app.route("/")
def anasayfa():
    return render_template(
        "anasayfa.html",
        markalar=markalar,   # 🔥 markalar artık ana sayfaya gönderiliyor
        **site_bilgileri
    )

@app.route("/servis-bolgeleri")
def servis_bolgeleri():
    return render_template("servis_bolgeleri.html", veri=veri, **site_bilgileri)

@app.route("/il/<slug>")
def il_sayfa(slug):
    for il_adi in veri:
        if slugify(il_adi) == slug:
            il = veri[il_adi]
            return render_template(
                "il.html",
                il_adi=il_adi,
                aciklama=il["aciklama"],
                ilceler=il["ilceler"],
                telefon=config["telefon"],
                telefon_link=config["telefon_link"],
                **site_bilgileri
            )
    return "<h2>İl bulunamadı</h2>", 404

@app.route("/ilce/<slug>")
def ilce_sayfa(slug):
    ilce_adi = slug.replace("-", " ").title()
    il_adi = None
    for il, data in veri.items():
        if ilce_adi.lower() in [i.lower() for i in data["ilceler"]]:
            il_adi = il.title()
            break
    if not il_adi:
        il_adi = "Bilinmeyen İl"

    aciklama = (
        f"Gündelik hayatımızın vazgeçilmez bir parçası olan teknolojik ve ev aletleri, "
        f"zaman zaman arızalanarak yaşam konforumuzu olumsuz etkileyebilir. {il_adi} {ilce_adi} "
        f"bölgesinde profesyonel, hızlı ve güvenilir bir {il_adi} teknik servis hizmeti devreye giriyor. "
        f"Arızalanan cihazlarınız için endişelenmenize gerek yok; doğru servis desteği ile tüm cihazlarınız "
        f"ilk günkü performansına geri dönebilir."
    )

    return render_template(
        "ilce.html",
        il_adi=il_adi,
        ilce_adi=ilce_adi,
        aciklama=aciklama,
        telefon=config["telefon"],
        telefon_link=config["telefon_link"],
        **site_bilgileri
    )

@app.route("/markalar")
def markalar_sayfa():
    return render_template("markalar.html", markalar=markalar, **site_bilgileri)

@app.route("/marka/<slug>")
def marka_sayfa(slug):
    for marka_adi in markalar:
        if slugify(marka_adi) == slug:
            aciklama = markalar[marka_adi]
            servisler = marka_servisleri.get(marka_adi, [])
            return render_template(
                "marka.html",
                marka_adi=marka_adi,
                aciklama=aciklama,
                servisler=servisler,
                telefon=config["telefon"],
                telefon_link=config["telefon_link"],
                **site_bilgileri
            )
    return "<h2>Marka bulunamadı</h2>", 404

# --- SABİT SAYFALAR ---
@app.route("/kvkk")
def kvkk():
    return render_template("kvkk.html", **site_bilgileri)

@app.route("/gizlilik-politikasi")
def gizlilik():
    return render_template("gizlilik.html", **site_bilgileri)

@app.route("/garanti-politikasi")
def garanti():
    return render_template("garanti.html", **site_bilgileri)

@app.route("/hakkimizda")
def hakkimizda():
    return render_template("hakkimizda.html", **site_bilgileri)

@app.route("/iletisim")
def iletisim():
    return render_template("iletisim.html", **site_bilgileri)

# --- MAIN ---
if __name__ == "__main__":
    app.run(debug=True)
