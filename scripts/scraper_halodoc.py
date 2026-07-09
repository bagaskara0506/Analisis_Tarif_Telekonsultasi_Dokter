from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

def ekstrak_dokter_di_layar(html, nama_kategori, dict_penyimpanan):
    """Mengekstrak data dokter, mendukung kartu kategori umum & mental health"""
    soup = BeautifulSoup(html, "html.parser")
    
    kartu_dokter = soup.find_all(lambda tag: tag.name == 'div' and (
        (tag.has_attr('datatestid') and tag['datatestid'] == 'doctor-card') or 
        (tag.has_attr('class') and 'hd-base-horizontal-card' in tag.get('class', []))
    ))
    
    for kartu in kartu_dokter:
        try:
            nama_elem = kartu.find(class_=lambda x: x and 'horizontal-card__title' in x)
            nama_dokter = nama_elem.get_text(strip=True) if nama_elem else None
            if not nama_dokter: 
                continue
            
            spesialis_elem = kartu.find(class_=lambda x: x and 'horizontal-card__subtitle' in x)
            spesialis = spesialis_elem.get_text(strip=True) if spesialis_elem else "Umum"
            
            kunci_unik = f"{nama_dokter}_{spesialis}"
            
            if kunci_unik not in dict_penyimpanan:
                # Harga (Terkini & Coret)
                harga_terkini_elem = kartu.find('span', class_=lambda x: x and 'price' in x)
                harga_terkini = harga_terkini_elem.get_text(strip=True) if harga_terkini_elem else None
                
                harga_lama_elem = kartu.find('div', class_=lambda x: x and 'price--old-price' in x)
                harga_lama = harga_lama_elem.get_text(strip=True) if harga_lama_elem else harga_terkini
                
                # Label Pengalaman
                labels = kartu.find_all('span', class_=lambda x: x and 'doctor-card__label' in x)
                pengalaman = labels[0].get_text(strip=True) if len(labels) >= 1 else None
                rating = labels[1].get_text(strip=True) if len(labels) >= 2 else None
                
                # Status
                status_elem = kartu.find('label', class_=lambda x: x and 'button-label' in x)
                status = status_elem.get_text(strip=True) if status_elem else "Online"
                
                if harga_terkini:
                    dict_penyimpanan[kunci_unik] = {
                        "Kategori": nama_kategori,
                        "Nama_Dokter": nama_dokter,
                        "Spesialisasi": spesialis,
                        "Pengalaman": pengalaman,
                        "Rating_Suka": rating,
                        "Harga_Terkini": harga_terkini,
                        "Harga_Lama": harga_lama,
                        "Status": status
                    }
        except Exception as e:
            continue

def scrape_halodoc_final_45():
    print("1. Mempersiapkan Web Driver (Deep Scroll Mode)...")
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument("--log-level=3") 
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    url_utama = "https://www.halodoc.com/tanya-dokter"
    
    # =========================================================================
    # FASE 1: MEMBACA SELURUH 45 KATEGORI (DEEP SCROLL)
    # =========================================================================
    driver.get(url_utama)
    driver.maximize_window()
    time.sleep(5)
    
    print("2. Mencari Kategori di Kelompok Umum & Mental Health...")
    
    try:
        wadah_scroll = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div.doctor-search__content"))
        )
        for _ in range(35):
            driver.execute_script("arguments[0].scrollBy(0, 500);", wadah_scroll)
            time.sleep(0.3)
    except:
        print("   [-] Wadah scroll tidak ditemukan.")

    soup_utama = BeautifulSoup(driver.page_source, "html.parser")
    
    # PERBAIKAN: Kata "Lab" dan "Tes" DIHAPUS agar "Pemeriksaan Lab" tidak terblokir
    kategori_dilarang = ["Peduli Kesehatan Mental", "Cari Dokter atau Spesialisasi", "Layanan Khusus", "Cek Kesehatan Mandiri", "Layanan Utama"]
    daftar_45_kategori = []

    wadah_kelompok_1 = soup_utama.find("section", class_=lambda x: x and "category-container" in x)
    wadah_kelompok_2 = soup_utama.find("div", class_=lambda x: x and "doctor-sub-specialist" in x)
    
    for wadah in [wadah_kelompok_1, wadah_kelompok_2]:
        if wadah:
            tiles = wadah.find_all("hd-base-service-tile")
            for tile in tiles:
                judul_elem = tile.find(class_=lambda x: x and "service-tile__title" in x)
                if judul_elem:
                    nama = judul_elem.get_text(strip=True).replace('\xa0', ' ')
                    if nama and not any(larangan in nama for larangan in kategori_dilarang):
                        if nama not in daftar_45_kategori:
                            daftar_45_kategori.append(nama)

    print(f"\n[+] Total Kategori Terkunci: {len(daftar_45_kategori)} Kategori\n")
    
    # =========================================================================
    # FASE 2: LOOPING KLIK -> TUNGGU TAMPIL -> SCROLL MENTOK -> SEDOT -> KEMBALI
    # =========================================================================
    semua_data_dokter = []

    for index, nama_kat in enumerate(daftar_45_kategori, start=1):
        print(f"[{index}/{len(daftar_45_kategori)}] Membuka Kategori: {nama_kat}")
        
        driver.get(url_utama)
        time.sleep(3)
        
        try:
            wadah_scroll = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div.doctor-search__content"))
            )
            
            tombol_target = None
            for _ in range(40):
                try:
                    xpath_target = f"//section[contains(@class, 'category-container')]//hd-base-service-tile[.//div[contains(normalize-space(), '{nama_kat}')]] | //div[contains(@class, 'doctor-sub-specialist')]//hd-base-service-tile[.//div[contains(normalize-space(), '{nama_kat}')]]"
                    tombol_target = driver.find_element(By.XPATH, xpath_target)
                    break
                except:
                    driver.execute_script("arguments[0].scrollBy(0, 400);", wadah_scroll)
                    time.sleep(0.3)

            if tombol_target:
                driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", tombol_target)
                time.sleep(1)
                
                try:
                    tombol_target.click()
                except:
                    driver.execute_script("arguments[0].click();", tombol_target)
            else:
                print(f"      [-] Gagal menemukan tombol {nama_kat}.")
                continue
                
        except Exception as e:
            print(f"      [-] Error navigasi di kategori {nama_kat}.")
            continue
            
        # -------------------------------------------------------------
        # ANTI-SKELETON LOADER
        # -------------------------------------------------------------
        try:
            WebDriverWait(driver, 15).until(
                lambda d: d.find_elements(By.XPATH, '//*[contains(@class, "horizontal-card__title") and string-length(normalize-space(text())) > 0]')
            )
            time.sleep(2) 
        except:
            print("      [-] Halaman kosong atau dokter sedang offline.")
            continue
            
        dokter_kategori_ini = {}
        driver.execute_script("document.body.style.zoom = '50%';")
        time.sleep(1)
        
        stagnant_count = 0
        last_count = 0
        
        print("      Menggulung halaman untuk menarik semua data...")
        for scroll_attempt in range(45): 
            ekstrak_dokter_di_layar(driver.page_source, nama_kat, dokter_kategori_ini)
            
            current_count = len(dokter_kategori_ini)
            if current_count == last_count:
                stagnant_count += 1
                if stagnant_count >= 4:
                    break
            else:
                stagnant_count = 0
            last_count = current_count
            
            try:
                cards_elements = driver.find_elements(By.XPATH, '//*[@datatestid="doctor-card"] | //div[contains(@class, "hd-base-horizontal-card")]')
                if cards_elements:
                    driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'end'});", cards_elements[-1])
                    time.sleep(2.5)
            except:
                pass
                
        print(f"      [V] Total data {nama_kat}: {len(dokter_kategori_ini)} dokter.")
        semua_data_dokter.extend(list(dokter_kategori_ini.values()))

    print("\n3. Menyimpan Seluruh Data ke CSV...")
    df = pd.DataFrame(semua_data_dokter)
    os.makedirs('data/raw', exist_ok=True)
    output_path = 'data/raw/datascrappinghalodoc.csv'
    df.to_csv(output_path, index=False)
    
    print(f"SELESAI! {len(df)} baris data dari seluruh kategori berhasil disimpan di {output_path}")
    driver.quit()

if __name__ == "__main__":
    scrape_halodoc_final_45()