from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time
import okuma_modul as oku

def etkilesimi_kapat(driver):
    """Kullanıcının sayfaya tıklamasını engeller."""
    driver.execute_script("document.body.style.pointerEvents = 'none';")
    print("Sistem Kilidini Devreye Aldı: Manuel tıklama engellendi.")

def etkilesimi_ac(driver):
    """Sayfayı tekrar tıklamaya açar."""
    driver.execute_script("document.body.style.pointerEvents = 'auto';")
    print("Sistem Kilidi Kaldırıldı: Manuel kontrol aktif.")

def formu_doldur(ad_soyad, tc_no , ogr_ad_soyad , ogr_tc , url):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    wait = WebDriverWait(driver, 20)

    try:
        driver.get(url)


        ## --------------------------------------------------------------------------------------
        # 1.İLK SAYFAYI GEÇ
        print("Sayfa geçiliyor...")
        # 'Sonraki' butonunu bekle ve tıkla
        sonraki = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'Sonraki')] | //span[contains(text(), 'Next')]")))
        driver.execute_script("arguments[0].click();", sonraki) # JS ile tıklama daha güvenlidir
        # Animasyonun bitmesi için kısa bir es
        time.sleep(1)

        ## --------------------------------------------------------------------------------------
        # 2. TÜM TEXT INPUTLARI BUL
        # Google Formlar'daki tüm yazı yazılabilecek kutuları listeye alıyoruz
        inputlar = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//input[@type='text']")))
    
        print(f"Sistemde {len(inputlar)} adet metin kutusu bulundu.")
        # 3. SIRAYLA DOLDUR
        # İlk kutu: Ad Soyad
        print("Ad Soyad giriliyor...")
        driver.execute_script("arguments[0].value = arguments[1];", inputlar[0], ad_soyad)
        driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", inputlar[0])

        # İkinci kutu: TC No
        if len(inputlar) > 1:
            print("TC giriliyor...")
            driver.execute_script("arguments[0].value = arguments[1];", inputlar[1], tc_no)
            driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", inputlar[1])
        else:
            print("Hata: TC No kutusu bulunamadı!")

        ## --------------------------------------------------------------------------------------
        # 3. ATÖLYE SEÇİMİ 
        dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='listbox']")))
        dropdown.click()
        time.sleep(0.2) # Listenin yüklenmesi için bekle

        # 2. Açılan listedeki tüm seçenekleri (genellikle 'div', 'li' veya 'span' olur) yakala
        # Sayfa yapısına göre 'li' yerine 'div[role="option"]' da olabilir
        secenekler = driver.find_elements(By.XPATH, "//*[@role='option'] | //li | //span")

        found = False
        for secenek in secenekler:
            text = secenek.text.strip()
            # Metin boş değilse ve içinde İZMİT geçiyorsa (Büyük harf duyarlılığına dikkat)
            if "İZMİT" in text.upper():
                print(f"Hedef bulundu: {text}. Tıklanıyor...")
                driver.execute_script("arguments[0].scrollIntoView(true);", secenek)
                time.sleep(0.2)
                secenek.click() # Normal tıkla
                # Eğer yukarıdaki tıklama çalışmazsa: driver.execute_script("arguments[0].click();", secenek)
                found = True
                break

        if not found:
            print("Maalesef listede İZMİT içeren bir seçenek bulunamadı.")

        ## --------------------------------------------------------------------------------------
        # 4.ikinci SAYFAYA GEÇ
        print("2. Sayfa geçiliyor...")
        time.sleep(1.5)
        # 'Sonraki' butonunu bekle ve tıkla
        sonraki2 = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'Sonraki')] | //span[contains(text(), 'Next')]")))
        driver.execute_script("arguments[0].click();", sonraki2) # JS ile tıklama daha güvenlidir

        ## --------------------------------------------------------------------------------------
        # 5. TÜM TEXT INPUTLARI BUL
        # Google Formlar'daki tüm yazı yazılabilecek kutuları listeye alıyoruz
        inputlar = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//input[@type='text']")))
    
        print(f"Sistemde {len(inputlar)} adet metin kutusu bulundu.")
        # 3. SIRAYLA DOLDUR
        # İlk kutu: Ad Soyad
        print("Ogr Ad Soyad giriliyor...")
        driver.execute_script("arguments[0].value = arguments[1];", inputlar[0], ogr_ad_soyad)
        driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", inputlar[0])

        # İkinci kutu: TC No
        if len(inputlar) > 1:
            print("OgrTC giriliyor...")
            driver.execute_script("arguments[0].value = arguments[1];", inputlar[1], ogr_tc)
            driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", inputlar[1])
        else:
            print("Hata: TC No kutusu bulunamadı!")

        ## --------------------------------------------------------------------------------------
        # 6. ATÖLYE SEÇİMİ 
        dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='listbox']")))
        dropdown.click()
        time.sleep(0.2) # Listenin yüklenmesi için bekle

        # 2. Açılan listedeki tüm seçenekleri (genellikle 'div', 'li' veya 'span' olur) yakala
        # Sayfa yapısına göre 'li' yerine 'div[role="option"]' da olabilir
        secenekler2 = driver.find_elements(By.XPATH, "//*[@role='option'] | //li | //span")

        found = False
        for secenek2 in secenekler2:
            text = secenek2.text.strip()
            # Metin boş değilse ve içinde İZMİT geçiyorsa (Büyük harf duyarlılığına dikkat)
            if "İZMİT" in text.upper():
                print(f"Hedef bulundu: {text}. Tıklanıyor...")
                driver.execute_script("arguments[0].scrollIntoView(true);", secenek2)
                time.sleep(0.2)
                secenek2.click() # Normal tıkla
                # Eğer yukarıdaki tıklama çalışmazsa: driver.execute_script("arguments[0].click();", secenek2)
                found = True
                break

        if not found:
            print("Maalesef listede İZMİT içeren bir seçenek bulunamadı.")

        ## --------------------------------------------------------------------------------------
        # 7.ikinci SAYFAYA GEÇ
        print("2. Sayfa geçiliyor...")
        time.sleep(1)
        # 'Sonraki' butonunu bekle ve tıkla
        sonraki3 = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'Sonraki')] | //span[contains(text(), 'Next')]")))
        driver.execute_script("arguments[0].click();", sonraki3) # JS ile tıklama daha güvenlidir
        print("2. Sayfaya Geçildi")

        
        ## --------------------------------------------------------------------------------------
        # 8.Anket Seçimleri (Radyo Düğmeleri)
    

        print("Anket doldurma işlemi başlatılıyor...")

        try:
            wait = WebDriverWait(driver, 10)
            xpath_query = "//*[@data-value='2 İyi'] | //label[contains(., '2 İyi')] | //div[contains(@aria-label, '2 İyi')]"
            
            # 1. Metod ismini düzelttik: presence_of_all_elements_located
            iyi_secenekleri = wait.until(EC.presence_of_all_elements_located((By.XPATH, xpath_query))) 

            for index, secenek in enumerate(iyi_secenekleri):
                try:
                    # Elemana odaklan
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", secenek)
                    time.sleep(0.1) # Sayfanın oturması için çok kısa bir es
                    
                    # Sadece JS ile tıkla (En garantisidir, önünde engel olsa da tıklar)
                    driver.execute_script("arguments[0].click();", secenek)
                    
                    # Opsiyonel: Tıklandığını teyit et (Kontrol Mühendisliği yaklaşımı)
                    # Bazı sitelerde class değişir: 'selected', 'checked' vb. 
                    # Eğer tıklama başarısız oluyorsa buraya bir check eklenebilir.
                    
                except Exception as inner_e:
                    print(f"{index+1}. satırda hata: {inner_e}")

            print(f"Toplam {len(iyi_secenekleri)} adet seçim yapıldı.")

        except Exception as e:
            print(f"Sistemsel hata: {e}")



    except Exception as e:
        print(f"Mühendislik Hatası: {e}")
        return False
    finally:
        
        print("Tarayıcıyı kapatmanız bekleniyor...")
        return True
        """
        try:
            # Pencereler açık olduğu sürece döngüde kal
            while True:
                if not driver.window_handles: # Liste boşsa
                    break
                time.sleep(1) # 3 saniye çok uzun, 1 saniye daha akıcı hissettirir
        except Exception:
            # Pencere kapandığında veya bağlantı koptuğunda hata fırlatırsa buraya düşer
            print("Tarayıcı bağlantısı kesildi.")
        
        print("Sürücü kapatılıyor...")
        driver.quit()
        """

if __name__ == "__main__":

    input("Başlamak için Enter'a basın...")
    URL = str(input("Lütfen formun URL'sini girin (örneğin: https://forms.gle/RfCCDt27DeLi7emz9): "))
    egitmen_adi = str(input("Lütfen eğitmenin adını girin: "))
    egitmen_tc = str(input("Lütfen eğitmenin TC'sini girin: "))

    # --- Kullanımı ---
    dosya = "ogrenci_bilgi.xlsx"  # Excel dosyanın tam adı
    sonuclar = oku.excel_oku(dosya)

    son_yazilanlar = []

    if sonuclar:
        for kisi in sonuclar:
            print("---------------------------------------------")
            print(f"İsim: {kisi['ad_soyad']} - Kullanıcı Adı: {kisi['kullanici_adi']} ile form dolduruluyor...")
            flag = formu_doldur(egitmen_adi, egitmen_tc, str(kisi['ad_soyad']), str(kisi['kullanici_adi']), URL)
            if flag:
                print(f"İsim: {kisi['ad_soyad']} - Kullanıcı Adı: {kisi['kullanici_adi']} FORMU DOLDURULDU...")
                son_yazilanlar.append(kisi)
                oku.txt_olarak_kaydet(son_yazilanlar)
                input("Devam etmek için Enter'a basın...")
            else:
                print("hata oluştu çıkılıyor")
                print("!!!!---------------------------------------------!!!!")
                break
            #input("Bir sonraki kişi için Enter'a basın şu kadar kişi kaldı: " + str(len(sonuclar)-1) + "..." + "\n kalanlar: " + str(sonuclar[1:]) + "\n")
    else:
        print("Veriler okunamadı veya dosya bulunamadı.")

    



