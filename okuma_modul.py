import pandas as pd
import os

def excel_oku(dosya_yolu):
    try:
        # engine='openpyxl' eklemek .xlsx dosyaları için daha güvenlidir
        df = pd.read_excel(dosya_yolu, engine='openpyxl')

        # Eğer ilk satırda veri varsa ve Pandas onu başlık sanıyorsa 
        # veya başlıklar karışıksa, direkt değerler üzerinden gidelim
        veriler = []
        
        for i in range(len(df)):
            # iloc[satır_no, sütun_no] kullanarak konumla okuyoruz
            ad_soyad = df.iloc[i, 0]
            kullanici_adi = df.iloc[i, 1]
            
            veriler.append({
                "ad_soyad": ad_soyad,
                "kullanici_adi": kullanici_adi
            })
            
        return veriler

    except Exception as e:
        # Hatanın ne olduğunu tam olarak görmek için:
        print(f"Detaylı Hata Mesajı: {str(e)}")
        return None
    
def txt_olarak_kaydet(veri_listesi, klasor_adi="Kayitlar"):
    """Aldığı listeyi tek tek txt dosyalarına yazar."""
    if not veri_listesi:
        print("Kaydedilecek veri bulunamadı.")
        return

    if not os.path.exists(klasor_adi):
        os.makedirs(klasor_adi)

    for kisi in veri_listesi:
        # Dosya adındaki boşlukları temizle ve güvenli hale getir
        dosya_adi = f"{kisi['ad_soyad'].replace(' ', '_')}.txt"
        yol = os.path.join(klasor_adi, dosya_adi)
        
        try:
            with open(yol, "w", encoding="utf-8") as f:
                f.write(f"Ad Soyad: {kisi['ad_soyad']}\n")
                f.write(f"Kullanıcı Adı: {kisi['kullanici_adi']}\n")
            print(f"[OK] {dosya_adi} oluşturuldu.")
        except Exception as e:
            print(f"Yazma hatası ({dosya_adi}): {e}")
