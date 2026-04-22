# Skill: Presentation to Test Generator

## Description
Bu skill, kullanıcı tarafından sağlanan sunum içeriklerinden (Google Slides, PDF, PPTX) akademik düzeyde test soruları üretir ve bunları profesyonel bir PDF formatında sunar.

## Workflow
1. **İçerik Analizi:** Sunumdaki metinleri ve görselleri tarayarak anahtar kavramları belirle.
2. **Soru Üretimi:** Belirlenen kavramlardan 5 şıklı, akademik dilde sorular hazırla.
3. **PDF Oluşturma:** `scripts/create_pdf.py` scriptini kullanarak şu formatta PDF üret:
   - A4 Boyutu
   - 2 Sütunlu Düzen
   - Soru numaraları **Bold**
   - Sayfa numaraları alt bilgi (footer) olarak
   - En sonda tablo şeklinde Cevap Anahtarı
4. **Teslimat:** Oluşturulan PDF dosyasını kullanıcıya sun.

## Requirements
- Python `fpdf2` kütüphanesi.
- Sunum erişim yetkisi.

---
**Author:** Ulu Hakan TAŞPINAR
