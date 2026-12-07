import re
import emoji
import pandas as pd
from langdetect import DetectorFactory, LangDetectException, detect

DetectorFactory.seed = 0

df = pd.read_csv(r"C:\Users\EXCALIBUR\Desktop\YGA-PRJ\ham_yorumlar.csv")
sutun_adi = "yorum_metni"

arapca_deseni = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
# Art arda 2'den fazla tekrar eden harfleri yakalamak için (örn: "ooo" -> "o")
uzatilmis_harf_deseni = re.compile(r"([a-zA-ZçğıöşüÇĞİÖŞÜ])\1{1,}")


def emoji_var_mi(metin):
    if pd.isna(metin):
        return False
    return emoji.emoji_count(str(metin)) > 0


def tek_kelimelik_mi(metin, min_kelime=2):
    """Kelime sayısı min_kelime değerinden az ise True döner."""
    if pd.isna(metin):
        return True
    temiz_metin = re.sub(r"[^\w\s]", " ", str(metin), flags=re.UNICODE)
    return len(temiz_metin.split()) < min_kelime


def turkce_mi(metin):
    if pd.isna(metin):
        return False

    metin_str = str(metin).strip()
    if not metin_str:
        return False

    if arapca_deseni.search(metin_str):
        return False

    harf_iceren = re.sub(r"[^a-zA-ZçğıöşüÇĞİÖŞÜ\s]", "", metin_str).strip()
    if not harf_iceren:
        return False

    try:
        return detect(harf_iceren) == "tr"
    except LangDetectException:
        return False


def tekrar_anahtari(metin):
    # "Çooook güzel!!!" -> "cok guzel" gibi ortak forma indirger
    s = str(metin).lower()
    s = s.translate(
        str.maketrans({"ç": "c", "ğ": "g", "ı": "i", "ö": "o", "ş": "s", "ü": "u"})
    )
    s = uzatilmis_harf_deseni.sub(r"\1", s)
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


# 1. Boş ve emoji içeren satırları çıkar
adim1_df = df[df[sutun_adi].notna() & ~df[sutun_adi].apply(emoji_var_mi)].copy()

# 2. Tek kelimelik yorumları çıkar
adim2_df = adim1_df[~adim1_df[sutun_adi].apply(lambda x: tek_kelimelik_mi(x, min_kelime=2))].copy()

# 3. Türkçe olmayan satırları çıkar
adim3_df = adim2_df[adim2_df[sutun_adi].apply(turkce_mi)].copy()

# 4. Uzatılmış harf / noktalama / büyük-küçük harf farkıyla tekrarlanan yorumları tekilleştir
adim3_df["_tekrar_anahtari"] = adim3_df[sutun_adi].apply(tekrar_anahtari)
adim3_df["_tekrar_anahtari"] = adim3_df.apply(
    lambda row: row["_tekrar_anahtari"]
    if row["_tekrar_anahtari"]
    else str(row[sutun_adi]).strip().lower(),
    axis=1,
)

temiz_df = adim3_df.drop_duplicates(subset=["_tekrar_anahtari"], keep="first").drop(
    columns=["_tekrar_anahtari"]
)

print(f"Başlangıç satır sayısı: {len(df)}")
print(f"Emoji sonrası: {len(adim1_df)}")
print(f"Tek kelimelik yorumlar sonrası: {len(adim2_df)}")
print(f"Yabancı dil sonrası: {len(adim3_df)}")
print(f"Tekrar temizliği sonrası (son): {len(temiz_df)}")

temiz_df.to_csv(
    r"C:\Users\EXCALIBUR\Desktop\YGA-PRJ\temiz_yorumlar.csv",
    index=False,
    encoding="utf-8-sig",
)