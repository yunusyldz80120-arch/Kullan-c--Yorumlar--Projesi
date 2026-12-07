"""Google Play'den kullanıcı yorumlarını çekip CSV'ye kaydeder (pandas gerekmez).

Kullanım:
    python yorum_cek.py                      # varsayılan uygulama
    python yorum_cek.py com.whatsapp 2000    # uygulama_id ve hedef yorum sayısı
"""
import csv
import sys
import time

from google_play_scraper import Sort, reviews

# --- Ayarlar (burayı değiştir) ---
APP_ID = "com.whatsapp"   # Play Store linkindeki id= değeri
LANG = "tr"               # yorum dili
COUNTRY = "tr"            # ülke mağazası
HEDEF = 3000              # toplam çekilecek yorum sayısı
PARCA = 200               # her istekte çekilecek yorum sayısı
CIKTI = "ham_yorumlar.csv"


def yorum_cek(app_id, hedef):
    tum_yorumlar = []
    token = None
    while len(tum_yorumlar) < hedef:
        sonuc, token = reviews(
            app_id,
            lang=LANG,
            country=COUNTRY,
            sort=Sort.NEWEST,          # en yeniden eskiye
            count=PARCA,
            continuation_token=token,  # kaldığı yerden devam eder
        )
        if not sonuc:
            break
        tum_yorumlar.extend(sonuc)
        print(f"{len(tum_yorumlar)} yorum çekildi...")
        if token is None:
            break
        time.sleep(1)  # siteyi yormamak için kısa bekleme
    return tum_yorumlar[:hedef]


def main():
    app_id = sys.argv[1] if len(sys.argv) > 1 else APP_ID
    hedef = int(sys.argv[2]) if len(sys.argv) > 2 else HEDEF

    yorumlar = yorum_cek(app_id, hedef)
    if not yorumlar:
        print("Hiç yorum çekilemedi. Uygulama id'sini kontrol et.")
        return

    gorulen = set()
    satirlar = []
    for y in yorumlar:
        if y["reviewId"] in gorulen:   # tekrar edenleri atla
            continue
        gorulen.add(y["reviewId"])
        satirlar.append([y["reviewId"], y["content"], y["score"], y["at"]])

    # utf-8-sig: Excel'de Türkçe karakterler bozulmasın
    with open(CIKTI, "w", newline="", encoding="utf-8-sig") as f:
        yazici = csv.writer(f)
        yazici.writerow(["yorum_id", "yorum_metni", "puan", "tarih"])
        yazici.writerows(satirlar)

    print(f"Bitti: {len(satirlar)} yorum '{CIKTI}' dosyasına kaydedildi.")


if __name__ == "__main__":
    main()