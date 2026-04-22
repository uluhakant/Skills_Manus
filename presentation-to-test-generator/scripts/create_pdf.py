from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 14)
        self.cell(0, 10, 'Dis Hekimligi Universite Sinavi - Minimal Invaziv Yaklasimlar', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.cell(0, 10, f'Sayfa {self.page_no()}', 0, 0, 'C')

def create_test_pdf():
    pdf = PDF(orientation='P', unit='mm', format='A4')
    pdf.add_page()
    
    # Sütun genişliği ve boşluk
    col_width = 90
    col_gap = 10
    margin_left = 10
    
    questions = [
        ("1. Atravmatik Restoratif Tedavi (ART) yonteminde curuk dokusunun uzaklastirilmasi icin asagidakilerden hangisi temel prensiptir?", 
         ["A) Yuksek devirli aerotor kullanimi", "B) Sadece el aletleri ile curuk dokusunun temizlenmesi", "C) Lazer ile doku ablasyonu", "D) Kimyasal ajanlarla dokunun tamamen eritilmesi", "E) Mikromotor ve frez yardimiyla preparasyon yapilmasi"]),
        ("2. ART uygulamasinda en sik tercih edilen restoratif materyal asagidakilerden hangisidir?", 
         ["A) Kompozit rezin", "B) Amalgam", "C) Yuksek viskoziteli cam iyonomer siman", "D) Kompomer", "E) Cinko fosfat siman"]),
        ("3. Asagidakilerden hangisi ART yonteminin temel endikasyonlarindan biri degildir?", 
         ["A) Kooperasyon problemi olan kucuk cocuklar", "B) Fiziksel veya mental engelli hastalar", "C) Dental unitin bulunmadigi saha calismalari", "D) Derin pulpal tutulumu olan ve kanal tedavisi gereken disler", "E) Aerotor kullaniminin hastada asiri kaygi yarattigi durumlar"]),
        ("4. ART yonteminin en onemli mikrobiyolojik amaci asagidakilerden hangisidir?", 
         ["A) Tum agiz florasini tamamen yok etmek", "B) S. mutans ve L. casei gibi karyojenik bakteri miktarini azaltmak", "C) Sadece Candida albicans miktarini kontrol altina almak", "D) Dis eti altindaki anaerobik bakterileri temizlemek", "E) Tukuruk pH'ini kalici olarak 8.0 uzerine cikarmak"]),
        ("5. Kemo-mekanik curuk uzaklastirma yontemlerinde kullanilan kimyasal ajanlar arasinda asagidakilerden hangisi yer almaz?", 
         ["A) Sodyum hipoklorit", "B) Kloramin", "C) Papain", "D) Fosforik asit (%37)", "E) Karizolv"]),
        ("6. Kemo-mekanik yontemlerin en buyuk avantaji asagidakilerden hangisidir?", 
         ["A) Tedavi suresini geleneksel yontemlere gore yari yariya kisaltmasi", "B) Saglikli dentin ile enfekte dentini ayirt ederek selektif temizlik saglamasi", "C) Tum dislerde kanal tedavisi ihtiyacini ortadan kaldirmasi", "D) Restoratif materyalin polimerizasyonunu hizlandirmasi", "E) Dis beyazlatma etkisi yaratmasi"]),
        ("7. Hall Teknik ile ilgili asagidakilerden hangisi dogrudur?", 
         ["A) Curuk dokusunun tamamen uzaklastirilmasi zorunludur.", "B) Lokal anestezi altinda uygulanmasi sarttir.", "C) Sut molar dislerde preparasyon yapmadan PCK uygulanmasidir.", "D) Sadece daimi dislerde uygulanan bir yontemdir.", "E) Yuksek devirli el aletleri ile disin kucultulmesi gerekir."]),
        ("8. Hall Teknik hangi durumlarda kontrendikedir (uygulanmamalidir)?", 
         ["A) Sinif I kavitasyonu olan sut molarlarda", "B) Sinif II kavitasyonu olan sut molarlarda", "C) Pulpal lezyon veya intraradikuler patoloji gorulen dislerde", "D) Kooperasyon guclugu olan cocuklarda", "E) Izolasyonun zor oldugu klinik durumlarda"]),
        ("9. Gecici Terapotik Restorasyonlar (ITR) ile ilgili asagidakilerden hangisi yanlistir?", 
         ["A) Dental tedavinin ideal saglanamadigi durumlarda uygulanir.", "B) Amaci curuk ilerlemesini durdurmak ve florayi dengelemektir.", "C) Sadece sut dislerinde uygulanabilir, daimi dislerde yeri yoktur.", "D) ART benzeri bir yaklasimdir.", "E) Vital oldugu tespit edilen dislerde uygulanir."]),
        ("10. Cam iyonomer simanlarin (CIS) antibakteriyel ozelliklerini artirmak icin eklenen 'dogal' bilesen asagidakilerden hangisidir?", 
         ["A) Gumus", "B) Propolis", "C) Cinko sulfat", "D) Stronsiyum", "E) Klorheksidin"]),
        ("11. ART yonteminde 'dentin conditioner' (dentin duzenleyici) kullaniminin temel amaci nedir?", 
         ["A) Disi uyusturmak", "B) Disin rengini acmak", "C) Restorasyonun basarisini ve adeziv baglantiyi artirmak", "D) Curugu tamamen eritmek", "E) Kanama kontrolu saglamak"]),
        ("12. Hall Teknik uygulanan bir diste curugun ilerlemesinin durma sebebi nedir?", 
         ["A) PCK'nin icindeki ilacin curugu oldurmesi", "B) Disin agiz ortami ve karyojenik flora ile iliskisinin kesilmesi", "C) Cocugun artik sekerli gida tuketmemesi", "D) Tukurugun PCK altindaki curugu remineralize etmesi", "E) Disin koklerinin erimeye baslamasi"]),
        ("13. Asagidaki materyallerden hangisi ART uygulamalarinda 'modifiye' edilerek basariyi artirmak icin kullanilabilir?", 
         ["A) Rezin modifiye cam iyonomer simanlar", "B) Isikla sertlesen kompozitler", "C) Kimyasal sertlesen amalgamlar", "D) Polikarboksilat simanlar", "E) Silikat simanlar"]),
        ("14. Kemo-mekanik yontemler sonrasi olusan yuzey ozelligi asagidakilerden hangisidir?", 
         ["A) Kalin bir smear tabakasi olusur.", "B) Smear tabakasi kaldirilarak adeziv materyaller icin avantaj saglanir.", "C) Dis yuzeyi tamamen puruzsuz hale gelir.", "D) Dentin tubulleri tamamen tikanir.", "E) Dis yuzeyinde asit yanigi olusur."]),
        ("15. ART yonteminin uygulanmasi sirasinda agri hissedilmemesinin temel nedeni nedir?", 
         ["A) Hastaya genel anestezi yapilmasi", "B) Isi, basinc ve vibrasyon olusturan doner aletlerin kullanilmamasi", "C) Kullanilan simanin uyusturucu etkisi olmasi", "D) Curugun zaten sinirlere ulasmamis olmasi", "E) Islemin cok hizli bitmesi"]),
        ("16. Sut dislerinde ART basarisini etkileyen en onemli faktorlerden biri asagidakilerden hangisidir?", 
         ["A) Cocugun cinsiyeti", "B) Restorasyonun tek yuzeyli veya cok yuzeyli olmasi", "C) Klinigin bulundugu sehir", "D) Hekimin yasi", "E) Kullanilan el aletinin markasi"]),
        ("17. Biyomimetik dis hekimligi kapsaminda CIS'e eklenen ve S. mutans gelisimini inhibe eden kompleks asagidakilerden hangisidir?", 
         ["A) EDTA", "B) CPP-ACP", "C) Sodyum Florur", "D) Hidrojen Peroksit", "E) Alkol"]),
        ("18. Hall Teknik ilk olarak hangi ulkede tanimlanmis ve yayginlasmistir?", 
         ["A) Turkiye", "B) ABD", "C) Iskocya", "D) Japonya", "E) Almanya"]),
        ("19. ART yonteminde kullanilan el aletleri ile ilgili asagidakilerden hangisi dogrudur?", 
         ["A) Sadece cok keskin ekskavatorler ve mine keskileri kullanilir.", "B) El aletleri ile calismak imkansizdir.", "C) Sadece plastik aletler kullanilir.", "D) El aletleri dis minesini kesmek icin tasarlanmistir.", "E) El aletleri sadece dolguyu duzeltmek icin kullanilir."]),
        ("20. Minimal invaziv dis hekimligi felsefesinin temel dayanagi nedir?", 
         ["A) Disi en kisa surede cekmek", "B) Mumkun oldugunca saglikli dokuyu koruyarak sadece enfekte dokuyu uzaklastirmak", "C) Tum dislere porselen kaplama yapmak", "D) Sadece estetik kaygilari gidermek", "E) Hastayi hic koltuga oturtmadan tedavi etmek"])
    ]
    
    answers = [
        ("1", "B"), ("2", "C"), ("3", "D"), ("4", "B"), ("5", "D"),
        ("6", "B"), ("7", "C"), ("8", "C"), ("9", "C"), ("10", "B"),
        ("11", "C"), ("12", "B"), ("13", "A"), ("14", "B"), ("15", "B"),
        ("16", "B"), ("17", "B"), ("18", "C"), ("19", "A"), ("20", "B")
    ]

    # İki sütunlu düzen için koordinatları yönetme
    current_col = 0
    y_start = 30
    y_pos = y_start
    
    for i, (q_text, options) in enumerate(questions):
        # Soru numarası ve metni
        pdf.set_font('helvetica', 'B', 10)
        num_str = q_text.split('.')[0] + "."
        rest_text = q_text.split('.', 1)[1].strip()
        
        # Sütun seçimi
        x_pos = margin_left + (current_col * (col_width + col_gap))
        
        # Sayfa sonu kontrolü
        if y_pos > 250:
            if current_col == 0:
                current_col = 1
                y_pos = y_start
            else:
                pdf.add_page()
                current_col = 0
                y_pos = y_start
            x_pos = margin_left + (current_col * (col_width + col_gap))

        pdf.set_xy(x_pos, y_pos)
        pdf.set_font('helvetica', 'B', 10)
        pdf.write(5, num_str + " ")
        pdf.set_font('helvetica', '', 10)
        
        # Çok satırlı soru metni
        pdf.multi_cell(col_width - 5, 5, rest_text)
        y_pos = pdf.get_y() + 2
        
        # Şıklar
        for opt in options:
            pdf.set_xy(x_pos + 2, y_pos)
            pdf.multi_cell(col_width - 7, 5, opt)
            y_pos = pdf.get_y()
        
        y_pos += 5

    # Cevap Anahtarı
    pdf.add_page()
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, 'CEVAP ANAHTARI', 0, 1, 'C')
    pdf.ln(5)
    
    pdf.set_font('helvetica', 'B', 10)
    # Tablo başlığı
    pdf.cell(40, 10, 'Soru No', 1, 0, 'C')
    pdf.cell(40, 10, 'Cevap', 1, 1, 'C')
    
    pdf.set_font('helvetica', '', 10)
    for q_no, ans in answers:
        pdf.cell(40, 8, q_no, 1, 0, 'C')
        pdf.cell(40, 8, ans, 1, 1, 'C')

    pdf.output("/home/ubuntu/Dis_Hekimligi_Test.pdf")

if __name__ == "__main__":
    create_test_pdf()
