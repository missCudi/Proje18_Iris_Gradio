# Notlar

## 1. Ne denedim?
scikit-learn içindeki Iris veri setini (150 örnek, 4 ölçü, 3 tür) kullandım. Küçük ve temiz bir veri seti olduğu için asıl işe, yani arayüz kısmına odaklanabildim. Model olarak lojistik regresyonu seçtim. Basit bir model ve `predict_proba()` ile her tür için olasılık veriyor; arayüzde güven skorunu ve olasılık çubuklarını göstermek için buna ihtiyacım vardı. Arayüzü Gradio'nun `gr.Interface` yapısıyla kurdum: girdi olarak dört `gr.Number` ve bir eşik kaydırıcısı, çıktı olarak da bir metin kutusu ve bir `gr.Label` var.

## 2. Colab'da kodu çalıştırınca ne gördüm, neyi anlamadım?
Hücreyi çalıştırınca önce `Accuracy: 0.9666666666666667` yazdı. Ardından `gradio.live` ile biten geçici bir bağlantı çıktı ve arayüz not defterinin içinde açıldı. İlk başta 0.9667'nin ne anlama geldiğini tam anlamadım; sonra bunun 30 test örneğinden 29'unun doğru tahmin edilmesi demek olduğunu hesapladım. `stratify` parametresinin ne işe yaradığını da başta bilmiyordum.

## 3. Ne yanlış gitti veya beni ne zorladı?
Dosyaları ilk başta `1_kod`, `2_ciktilar`, `3_aciklama` ve `4_notlar` adında ayrı klasörlere koymuştum. Bu düzende README içindeki `outputs/arayuz.png` ve `akis_semasi.png` resim bağlantıları çalışmıyordu. Ayrıca `app.py` sonuçları kendi yanındaki `outputs/` klasörüne yazdığı için CSV dosyası beklenen yerde oluşmuyordu. Bir de `share=True` bağlantısının geçici olduğunu fark ettim. Colab'daki mesaja göre bağlantı en fazla bir hafta açık kalıyor, yani sunum günü eski bağlantı çalışmayabilir.

## 4. Nasıl düzelttim ya da nasıl anladım?
Tüm dosyaları deponun ana klasörüne taşıdım ve çıktıları tek bir `outputs/` klasöründe topladım. Böylece README'deki bağlantılar ve `python app.py` komutu doğru çalışır hale geldi. `stratify=iris.target` parametresini anlamak için test kümesindeki tür sayılarına baktım; her türden 10 örnek vardı. Yani bu parametre tür oranlarını eğitim ve test kümelerinde aynı tutuyor. Geçici bağlantı sorunu için sunumda hücreyi yeniden çalıştırıp yeni bir bağlantı alacağım; açılmazsa yedek olarak `outputs/arayuz.png` ekran görüntüsünü göstereceğim.

## 5. Eşiği veya test_size değerini değiştirince ne oldu?
Eşiği 0,6'dan 0,7'ye çıkarınca dördüncü örnek (5.9, 3.0, 4.9, 1.8) için "virginica (63%)" yerine "Emin değil" yazdı. Bunun sebebi, bu örneğin en yüksek olasılığının 0,632 olması. Diğer dört örnek değişmedi, çünkü güvenleri %79 ve üstündeydi. Buradan eşiğin modeli değiştirmediğini, yalnızca cevabın gösterilip gösterilmeyeceğine karar verdiğini anladım.

`test_size` değerini 0,3 yapınca test kümesi 45 örneğe çıktı ve doğruluk %93,3'e düştü (3 hata). 0,5 yapınca 75 test örneğinde doğruluk %94,7 oldu (4 hata). `random_state` değerini 0 yapınca doğruluk %100 oldu. Bu da veri küçük olduğu için sonucun hangi örneklerin teste düştüğüne bağlı olduğunu gösterdi. `max_iter` değerini 10'a düşürünce `ConvergenceWarning` uyarısı çıktı, ama doğruluk yine %96,7 kaldı.

## 6. Yapay zekâdan hangi konuda yardım aldım?
Yapay zekâdan Gradio arayüz kodunun iskeletini yazmada, README ve rapor metnini düzenlemede ve klasör yapısındaki hatayı bulmada yardım aldım. Kodun her satırının ne yaptığını tek tek inceledim ve yukarıdaki denemeleri kendim yeniden çalıştırarak sonuçları kontrol ettim.
