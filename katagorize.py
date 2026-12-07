
import pandas as pd
import torch
from transformers import pipeline
from tqdm import tqdm
from pathlib import Path

# Dosya yolları
klasor = Path(__file__).resolve().parent
giris_dosyasi = klasor / "temiz_yorumlar.csv"
cikis_dosyasi = klasor / "kategorize_yorumlar.csv"

# Dataset'i oku
df = pd.read_csv(giris_dosyasi)

# Hocanın istediği kategoriler
kategoriler = [
    "Hız/Performans",
    "Güvenlik",
    "Kullanım Kolaylığı",
    "Kararlılık",
    "Yeni Özellik İsteği",
    "Diğer"
]

# İşlemci veya ekran kartı seçimi
if torch.cuda.is_available():
    cihaz = 0
elif torch.backends.mps.is_available():
    cihaz = "mps"
else:
    cihaz = -1

# Önceden eğitilmiş çok dilli yapay zekâ modeli
print("Model yükleniyor...")

classifier = pipeline(
    "zero-shot-classification",
    model="MoritzLaurer/mDeBERTa-v3-base-mnli-xnli",
    device=cihaz
)

# Yorumları sınıflandıran fonksiyon
def kategorize_et(yorum):

    if pd.isna(yorum) or not str(yorum).strip():
        return "Diğer"

    sonuc = classifier(
        str(yorum),
        candidate_labels=kategoriler,
        hypothesis_template="Bu yorumun konusu {}.",
        multi_label=False
    )

    return sonuc["labels"][0]

# İlerleme çubuğunu etkinleştir
tqdm.pandas(desc="Yorumlar kategorize ediliyor")

# Yeni kategori sütununu oluştur
df["kategori"] = df["yorum_metni"].progress_apply(
    kategorize_et
)

# Yeni CSV dosyasını kaydet
df.to_csv(
    cikis_dosyasi,
    index=False,
    encoding="utf-8-sig"
)

# Sonuçları göster
print("\nKategorize işlemi tamamlandı!")
print(f"Toplam yorum sayısı: {len(df)}")

print("\nKategori dağılımı:")
print(df["kategori"].value_counts())

print(f"\nDosya kaydedildi: {cikis_dosyasi}")
