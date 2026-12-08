"""
temizleme2.py
Lojistik regresyon icin veri setini ikinci kez temizler.

Yapilan islemler:
  1. yorum_id ve tarih sutunlarini siler
  2. Sadece övgü iceren (ihtiyac/sikayet tasimayan) yorumlari siler
  3. "Diğer" kategorisindeki satirlari siler
  4. "Kararlılık" ve "Hız/Performans" kategorilerini
     "Kararlılık/Performans" adli tek kategoride birlestirir
"""

import re
import pandas as pd

GIRDI_DOSYASI = "kategorize_yorumlar.csv"
CIKTI_DOSYASI = "son_yorumlar.csv"

# Yorum SADECE bu kelimelerden olusuyorsa "sadece övgü" sayilir
OVGU_KELIMELERI = [
    "çok", "gayet", "bence", "bu", "bir", "ve", "ama", "de", "da", "ben", "yani",
    "harika", "süper", "super", "güzel", "guzel", "iyi", "mükemmel", "mukemmel",
    "muhteşem", "seviyorum", "sevdim", "bayıldım", "bayildim", "memnunum",
    "teşekkürler", "tesekkurler", "teşekkür", "ederim", "sağol", "saol",
    "başarılı", "kullanışlı", "kullanisli", "ok", "tamam",
    "uygulama", "uygulaması", "uygulamasi", "program", "programı",
    "whatsapp", "watsap", "hizmet",
]
OVGU_DESENI = re.compile(
    r"^(?:\W|\d)*(?:(?:" + "|".join(OVGU_KELIMELERI) + r")\W*)+$",
    flags=re.IGNORECASE,
)


def sadece_ovgu_mu(metin: str) -> bool:
    return bool(OVGU_DESENI.match(str(metin).strip()))


def main():
    df = pd.read_csv(GIRDI_DOSYASI)
    print(f"Baslangic satir sayisi: {len(df)}")

    # 1) Gereksiz sutunlari sil
    df = df.drop(columns=["yorum_id", "tarih"], errors="ignore")

    # 2) Sadece övgü iceren yorumlari sil ("Diğer" olanlari sonraki adim zaten siliyor)
    ovgu_maskesi = df["yorum_metni"].apply(sadece_ovgu_mu)
    print(f"Sadece övgü iceren yorum: {ovgu_maskesi.sum()}")
    df = df[~ovgu_maskesi]

    # 3) "Diğer" kategorisini sil
    diger_sayisi = (df["kategori"] == "Diğer").sum()
    print(f"'Diğer' kategorisindeki satir: {diger_sayisi}")
    df = df[df["kategori"] != "Diğer"]

    # 4) Kararlılık + Hız/Performans -> Kararlılık/Performans
    df["kategori"] = df["kategori"].replace(
        {"Kararlılık": "Kararlılık/Performans", "Hız/Performans": "Kararlılık/Performans"}
    )

    df = df.reset_index(drop=True)
    df.to_csv(CIKTI_DOSYASI, index=False, encoding="utf-8-sig")

    print(f"\nSon satir sayisi: {len(df)}")
    print("\nKategori dagilimi:")
    print(df["kategori"].value_counts())
    print(f"\nKaydedildi: {CIKTI_DOSYASI}")


if __name__ == "__main__":
    main()