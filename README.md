Çalışma Modellerinin Çalışan Verimliliği Üzerindeki Etkisi

Projenin Amacı

Bu projede uzaktan, hibrit ve ofisten çalışma modellerinin çalışan verimliliği üzerindeki etkisi incelenmektedir. Üç farklı çalışma modeli verimlilik puanları üzerinden karşılaştırılmaktadır.

Kullanılan Veri Seti

- Veri seti: Remote Worker Productivity Dataset
- Dosya biçimi: CSV
- Gözlem sayısı: 1500 (kod çıktısıyla doğrulanmalıdır)
- Değişken sayısı: 30 (kod çıktısıyla doğrulanmalıdır)
- Veri kaynağı: https://huggingface.co/datasets/nprak26/remote-worker-productivity

Çalışma Modellerinin Sınıflandırılması

- 0 gün: Ofisten çalışma
- 1–4 gün: Hibrit çalışma
- 5 gün: Uzaktan çalışma

Kullanılan Araçlar

- Python
- Google Colab
- Pandas
- Matplotlib

Yapılan Analizler

- Veri setinin incelenmesi
- Eksik verilerin kontrol edilmesi
- Çalışma modellerinin sınıflandırılması
- Çalışma modellerine göre ortalama verimlilik analizi
- Verimlilik puanlarının karşılaştırılması
- Grafik ve tabloların oluşturulması

UML Diyagramları

Use Case Diyagramı

"Use Case Diagram" (use_case_verimlilik.png)

Activity Diyagramı

"Activity Diagram" (activity_verimlilik.png)

Class Diyagramı

"Class Diagram" (class_verimlilik.png)

Proje Çıktıları

- Veri analizi ve karşılaştırma grafikleri
- Verimlilik analiz tabloları
- UML diyagramları
- Google Colab üzerinde çalışan Python kodları

Google Colab

"Projeyi Google Colab üzerinde açmak için tıklayın" (https://colab.research.google.com/drive/1OWMvFELFzFT26XcXyUo4UBdLdM_gnqi6)

Projenin Kapsamı

Bu araştırma yalnızca çalışma modellerinin çalışan verimliliği üzerindeki etkisine odaklanmaktadır.
Yazılım Testleri

Projede yazılım testleri için PyTest aracı kullanılmıştır.

Toplam 6 test gerçekleştirilmiştir:

1. Ofisten çalışma modelinin sınıflandırılması
2. Hibrit çalışma modelinin sınıflandırılması
3. Uzaktan çalışma modelinin sınıflandırılması
4. Eksik değer kontrolü
5. Geçersiz değer kontrolü
6. Verimlilik hesaplama kontrolü

Test sonucu: 6 test başarılı (6 passed).

Test aracı: PyTest
