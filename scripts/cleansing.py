import pandas as pd
import os

def bersihkan_data_halodoc(input_file, output_file):
    print(f"1. Membaca data mentah dari: {input_file}...")
    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        print(f"Error: File {input_file} tidak ditemukan. Pastikan path-nya benar.")
        return

    print("2. Memulai proses Data Cleaning...")

    # A. Membersihkan Kolom Pengalaman (Contoh: "20 tahun" -> 20)
    # r'[^\d]' artinya: buang semua karakter yang BUKAN angka (\d).
    df['Pengalaman_Tahun'] = df['Pengalaman'].str.replace(r'[^\d]', '', regex=True)
    # Jika ada data kosong (NaN), isi dengan angka 0, lalu ubah ke format Integer
    df['Pengalaman_Tahun'] = pd.to_numeric(df['Pengalaman_Tahun']).fillna(0).astype(int)

    # B. Membersihkan Kolom Rating (Contoh: "94%" -> 94)
    df['Rating_Suka_Persen'] = df['Rating_Suka'].str.replace(r'[^\d]', '', regex=True)
    df['Rating_Suka_Persen'] = pd.to_numeric(df['Rating_Suka_Persen']).fillna(0).astype(int)

    # C. Membersihkan Kolom Harga Terkini (Contoh: "Rp 25.000" -> 25000)
    df['Harga_Terkini_Rp'] = df['Harga_Terkini'].str.replace(r'[^\d]', '', regex=True)
    df['Harga_Terkini_Rp'] = pd.to_numeric(df['Harga_Terkini_Rp']).fillna(0).astype(int)

    # D. Membersihkan Kolom Harga Lama (Contoh: "Rp 28.000" -> 28000)
    df['Harga_Lama_Rp'] = df['Harga_Lama'].str.replace(r'[^\d]', '', regex=True)
    df['Harga_Lama_Rp'] = pd.to_numeric(df['Harga_Lama_Rp']).fillna(0).astype(int)

    # 3. Merapikan Struktur Tabel
    print("3. Menyusun ulang struktur tabel...")
    # Membuang kolom teks lama yang kotor dan sudah tidak terpakai
    df_clean = df.drop(columns=['Pengalaman', 'Rating_Suka', 'Harga_Terkini', 'Harga_Lama'])
    
    # Mengurutkan kolom agar rapi saat dibaca di Tableau
    kolom_rapi = [
        'Kategori', 'Nama_Dokter', 'Spesialisasi', 
        'Pengalaman_Tahun', 'Rating_Suka_Persen', 
        'Harga_Terkini_Rp', 'Harga_Lama_Rp', 'Status'
    ]
    df_clean = df_clean[kolom_rapi]

    # 4. Menyimpan Data Bersih
    print(f"4. Menyimpan data bersih ke: {output_file}...")
    # Pastikan folder 'clean' sudah ada, jika belum maka buat otomatis
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    # Ekspor ke CSV baru
    df_clean.to_csv(output_file, index=False)
    
    print("\n[V] DATA CLEANING SELESAI!")
    print(f"Data siap dihubungkan ke Tableau.")

if __name__ == "__main__":
    # Sesuaikan dengan lokasi file mentah Anda
    INPUT_PATH = "data/raw/datascrappinghalodoc.csv"
    
    # Data bersih akan disimpan di folder terpisah
    OUTPUT_PATH = "data/processed/clean_halodoc_data.csv"
    
    # PERBAIKAN: Gunakan nama fungsi yang sesuai dengan def di atas
    bersihkan_data_halodoc(INPUT_PATH, OUTPUT_PATH)