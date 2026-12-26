# Gradio ile Model Arayüzü: Iris Çiçek Sınıflandırma

**Öğrenci:** Cudi Halebiye | **Proje no:** 18

## Problem
Bir iris çiçeğinin dört ölçüsünden (çanak ve taç yaprağın uzunluğu ve genişliği) türünü tahmin eden bir model eğitmek ve bu modeli Gradio ile web arayüzüne dönüştürmek. Arayüz tahmini, güven skorunu ve olasılık çubuklarını gösterir. Eşik ayarı, güven düşükse "Emin değil" cevabı verilmesini sağlar.

## Veri kaynağı
scikit-learn içindeki Iris veri seti: 150 örnek, 4 özellik, 3 tür (setosa, versicolor, virginica).
- https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html
- https://archive.ics.uci.edu/dataset/53/iris

## Çalıştırma adımları
**Colab:** `iris_gradio.ipynb` dosyasını açın ve hücreyi çalıştırın. Gradio bulunamazsa önce `!pip install -q gradio` komutunu çalıştırın. Çıkan `gradio.live` bağlantısını açın.

**Bilgisayar:**
```
pip install -r requirements.txt
python app.py
```
`share=True` ile oluşan bağlantı geçicidir; kod her çalıştığında yeni bağlantı oluşur.

## Sonuçlar
Test doğruluğu: **%96,7** (30 test örneğinden 29'u doğru).

| Çanak uz. | Çanak gen. | Taç uz. | Taç gen. | Tahmin (güven) |
|---|---|---|---|---|
| 5.1 | 3.5 | 1.4 | 0.2 | setosa (%98) |
| 6.0 | 2.9 | 4.5 | 1.5 | versicolor (%79) |
| 6.9 | 3.1 | 5.4 | 2.1 | virginica (%90) |
| 5.9 | 3.0 | 4.9 | 1.8 | virginica (%63) |
| 4.8 | 3.0 | 1.4 | 0.1 | setosa (%97) |

Tablo dosyası: `outputs/sonuclar.csv`

![Arayüz](outputs/arayuz.png)

## Akış şeması
![Akış şeması](akis_semasi.png)

## Sınırlılıklar
1. Veri seti küçüktür (150 örnek); test kümesinde yalnızca 30 örnek vardır, tek bir hata doğruluğu yaklaşık 3,3 puan değiştirir.
2. Model yalnızca üç türü tanır; başka bir çiçeğin ölçüleri girilse de bu üç türden birini seçer.
3. Arayüz girdileri denetlemez; negatif veya gerçek dışı ölçüler için de tahmin üretir.
4. `share=True` bağlantısı geçicidir ve Colab oturumu kapanınca çalışmaz.

## Notlar
Ne denediğim, ne yanlış gittiği ve nasıl düzelttiğim: [NOTLAR.md](NOTLAR.md)
