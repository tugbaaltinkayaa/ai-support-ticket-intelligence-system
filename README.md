# AI Support Ticket Intelligence System

Müşteri destek mesajlarını analiz eden, ekip öneren ve benzer geçmiş ticket'ları bulan, Python tabanlı bir V1 demo projesi. Arayüz Streamlit, REST servisi FastAPI kullanır. Model çıktıları destek ekibine karar desteği sağlar; insan incelemesinin yerini almaz.

## Özellikler

- Ticket kategorisi: `Billing`, `Technical`, `Account`, `Shipping`, `Other`
- Öncelik: `Low`, `Medium`, `High`
- Kural tabanlı, çevrimdışı sentiment: `Positive`, `Neutral`, `Negative`
- TF-IDF + cosine similarity ile en yakın geçmiş ticket'lar
- Category ve priority için TF-IDF + Logistic Regression
- Kategoriye göre ekip önerisi; gerekçeli aciliyet ve sentiment göstergeleri
- FastAPI (`POST /predict`, `GET /health`) ve Streamlit arayüzü
- Veri profili, sınıflandırma metrikleri, confusion matrix ve similarity Precision@K/Recall@K değerlendirmesi

## Hızlı başlangıç

Python 3.10+ önerilir. PowerShell örnekleri:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Uygulama:

```powershell
streamlit run app.py
```

API ayrı terminalde:

```powershell
uvicorn api:app --reload
```

Swagger: <http://127.0.0.1:8000/docs>. API örneği:

```json
{"text": "My card was charged twice and I need a refund."}
```

Yanıt; category, öncelik, model güvenleri, sentiment, önerilen ekip, öncelik gerekçeleri ve benzer ticket kayıtlarını içerir. `GET /health` veri/model durumunu verir. Boş veya çok uzun girdiler `422` ile reddedilir.

## Veri ve yeniden üretilebilirlik

`data/support_tickets.csv`, alanları `ticket_id,text,category,priority` olan, bu demo için yazılmış sentetik İngilizce örnek ticket'lardan oluşur. Gerçek şirket ya da müşteri verisi değildir ve üretim doğruluğunu temsil etmez. Daha anlamlı sonuçlar için lisans ve gizlilik koşullarını denetleyerek etiketli, temsil edici bir veri kümesi ekleyin. Beklenen etiketler `src/config.py` içindedir.

Veriyi incele ve raporla:

```powershell
python -m src.explore_data
```

Çıktı `reports/data_profile.json` içine yazılır; eksik değer, tam yinelenen satır ve yinelenen metin özeti verir. Eğitimde boş alanlı kayıtlar atılır; normalize edilmiş metin tekrarları tekilleştirilir. CSV'yi değiştirdiğinizde uygulama başlatılırken modeller yeniden eğitilir. Model dosyaları varsayılan olarak diske kaydedilmez.

## Metin işleme kararları

Metin küçük harfe çevrilir, Unicode korunur ve tekrarlı boşluklar normalleştirilir. Seçilmiş noktalama işaretleri (`!`, `?`, apostrof) ön işlemede tutulur; lojistik regresyonun word TF-IDF tokenizer'ı esas olarak kelime n-gram'larını kullanır. Negasyon (`not`, `can't`) stopword temizliğiyle silinmez. Bu yaklaşım çeviri veya çok dilli semantik anlayış sağlamaz. Sentiment sözlüğü sınırlı ve İngilizce odaklıdır.

## Değerlendirme

```powershell
python -m src.evaluate
```

Category ve priority için stratified holdout üzerinde accuracy, macro precision/recall/F1 ve confusion matrix; benzer ticket araması için sınıfı bilinen sorgularda Precision@K ve Recall@K hesaplanır. Rapor `reports/evaluation.json` olarak üretilir. Küçük/sentetik veri üzerindeki skorlar genellenebilir performans iddiası değildir. Similarity ölçümü sınıf eşleşmesini alaka için yaklaşık ölçüt kabul eder; gerçek etiketli relevance değerlendirmesi değildir.

Testler:

```powershell
python -m pytest
```

## Proje yapısı

```text
app.py                 Streamlit uygulaması
api.py                 FastAPI uygulaması
src/                   Model, ön işleme, sentiment, veri ve değerlendirme
data/support_tickets.csv  Sentetik demo verisi
tests/                 Temel fonksiyon ve endpoint testleri
reports/               Üretilen veri profili ve metrikler
```

## V2 / V3 yol haritası

- V2: Sentence Transformers embedding'leri, FAISS veya başka bir vektör indeksi; etiketli relevance benchmark'ı ile karşılaştırma.
- V3: Gizlilik ve maliyet kontrolleriyle ticket özeti ve taslak yanıt üreten isteğe bağlı LLM katmanı.
- Gerçek ortamdan önce: kimlik doğrulama, hız sınırı, gözlemlenebilirlik, veri saklama politikası, insan geri bildirimi ve zaman bazlı dış doğrulama ekleyin.

## Lisans

Varsayılan olarak MIT lisansı eklenmiştir; projeyi yayınlamadan önce lisans tercihinizi gözden geçirin.
