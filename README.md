# ANALISIS TARIF TELEKONSULTASI DOKTER

Seiring dengan pesatnya adopsi layanan telemedicine di Indonesia, pemahaman tentang lanskap harga layanan kesehatan digital menjadi sangat penting. Proyek ini dilatarbelakangi oleh kebutuhan untuk membedah struktur tarif telekonsultasi dokter di salah satu platform telemedis terbesar di Indonesia (Halodoc). Mengingat jumlah dokter yang mencapai ribuan dan data yang terus diperbarui, pengambilan data secara manual sangat tidak efisien. Oleh karena itu, proyek ini memanfaatkan teknik Web Scraping otomatis berpadu bantuan AI untuk menembus batasan UI website (seperti lazy loading) guna mengekstrak ribuan titik data dokter. Data ini kemudian dibersihkan dan dianalisis untuk menemukan insight seputar strategi pricing, rasio supply/demand, dan pengaruh senioritas dokter terhadap tarif layanan.

# Pertanyaan Bisnis (Business Questions)

1. Pemetaan Harga: Dari total dokter yang tersedia, seberapa banyak yang tarifnya ramah di kantong pasien (< Rp 50.000) dibandingkan yang bertarif premium atau > Rp. 50.000?

2. Efisiensi Kategori (Supply & Demand): Layanan medis apa yang paling banyak disediakan di platform, dan di mana posisi harganya? Apakah layanan kesehatan mental lebih mahal dari kesehatan fisik?

3. Pengaruh Senioritas terhadap Tarif: Apakah platform menetapkan harga yang sangat jauh berbeda untuk dokter muda dibandingkan dokter yang sudah sangat senior (> 20 tahun)?

4. Pemetaan Tarif Spesifik: Berapa rata-rata tarif yang harus dibayar oleh pasien berdasarkan kombinasi "Kategori Layanan" yang dipilih dan "Spesialisasi Dokter" yang menanganinya?

# Alat & Teknologi yang Digunakan (Tech Stack)

- Bahasa Pemrograman: Python
- Library Web Scraping & Otomatisasi: Selenium, webdriver_manager, & BeautifulSoup4 (bs4)
- Library Data Wrangling: Pandas
- Data Cleansing (Pembersihan Data): Microsoft Excel dan Power Query
- Visualisasi Data: Tableau Public
- Code Editor: Visual Studio Code (VSCode).

# Key Insight & Recomendation

1. Pemetaan Harga: Ramah Kantong vs Premium
   Key Insights:
   Dominasi Kelas Premium: Layanan di platform ini sangat didominasi oleh tarif premium. Sebanyak 2.266 dokter (89,6%) mematok tarif di atas atau sama dengan Rp 50.000.
   Kekurangan Pilihan Murah: Hanya 263 dokter (10,4%) yang melayani di rentang harga ramah kantong (di bawah Rp 50.000).

Rekomendasi:
Akuisisi Dokter Umum Tambahan: Platform perlu memperbanyak pasokan (supply) Dokter Umum atau Bidan di rentang harga Rp 25.000 - Rp 35.000. Ini sangat krusial untuk menarik segmen pengguna baru (pengguna yang sensitif terhadap harga) agar mereka masuk ke dalam funnel aplikasi sebelum di-upsell ke dokter spesialis.

2. Efisiensi Kategori (Supply & Demand) & Perbandingan Layanan
   Key Insights:
   Top 5 Layanan Terbanyak (Supply): Layanan yang paling banyak disediakan adalah Spesialis Kulit (183 dokter), Psikolog Klinis (176), Dokter Umum (171), Spesialis Anak (136), dan layanan terkait Gangguan Kecemasan (136).
   Mental Health Jauh Lebih Mahal: Layanan kesehatan mental mematok harga yang jauh lebih tinggi daripada kesehatan fisik standar. Rata-rata layanan mental seperti Gangguan Kecemasan, Stres, Depresi, dan Keluarga & Hubungan berada di kisaran Rp 100.000 - Rp 106.000. Sebagai perbandingan, layanan fisik lini pertama seperti Dokter Umum hanya di kisaran Rp 30.000, dan Dokter Gigi Rp 38.000.

Rekomendasi:
Paket Langganan Mental Health: Karena konsultasi kesehatan mental (psikologi/psikiatri) jarang selesai dalam 1 sesi, harga Rp 100.000+ per sesi bisa mengakibatkan tingkat gugur (drop-off rate) pengguna yang tinggi. Buatlah opsi "Paket Bundling" (misal: Beli 4 Sesi Diskon 20%) untuk menstabilkan retensi pengguna di kategori mental health.

3. Pengaruh Senioritas terhadap Tarif
   Key Insights:
   Tarif Stagnan di 20 Tahun Pertama: Platform ini menunjukkan pola harga yang unik. Harga rata-rata dokter Muda (0-5 tahun), Menengah (6-10 tahun), dan Senior (11-20 tahun) hampir tidak memiliki perbedaan signifikan (berkisar datar di angka Rp 75.000 hingga Rp 78.000).
   Lonjakan Harga Sangat Senior: Status "premium" yang sesungguhnya baru terjadi ketika dokter menembus pengalaman di atas 20 tahun, di mana rata-rata tarif melonjak tajam sekitar 32% menjadi Rp 103.394.

Rekomendasi:
Strategi Pemasaran "Sweet Spot": Promosikan dokter di kategori pengalaman 11-20 tahun. Ini adalah titik ideal bagi pasien (sweet spot), di mana pasien bisa mendapatkan dokter yang sudah sangat berpengalaman tetapi masih mematok harga yang sama dengan dokter yang baru lulus 5 tahun.

4. Pemetaan Tarif Spesifik Berdasarkan Kombinasi
   Key Insights:
   Sub-Spesialis Memegang Tarif Tertinggi: Tarif termahal tidak dipegang oleh kategori umum, melainkan sub-spesialisasi penyakit dalam dan bedah tingkat lanjut.
   Kombinasi termahal adalah Spesialis Anak (Nefrologi / Ginjal Anak) yang mencapai Rp 450.000, disusul Spesialis Bedah Toraks Kardiovaskular (Rp 279.500), dan Sp. Gastroenterologi - Hepatologi (Rp 250.000).

Rekomendasi:
Sistem Triage (Penyaringan) di Aplikasi: Jangan langsung memaparkan pengguna yang baru mencari keluhan umum dengan dokter spesialis bertarif Rp 250.000 - Rp 450.000, karena bisa menyebabkan User Drop-off akibat kaget harga (price shock). Pastikan sistem UI/UX merekomendasikan pengguna berobat ke Dokter Umum dahulu untuk diagnosis awal, sebelum diarahkan ke rujukan Konsulen Sub-Spesialis ini.

# Tautan Resource :

- **GitHub Repository:** [Analisis Tarif Telekonsultasi Dokter](https://github.com/bagaskara0506/Analisis_Tarif_Telekonsultasi_Dokter.git)
- **Tableau Interactive Dashboard:** [View on Tableau Public](https://public.tableau.com/views/Analisis_Tarif_Telekonsultasi_Dokter/DS-ANALISATARIFTELEKONSULTASI?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)
- **Artikel Pembahasan (Medium):** [Web Scraping Data Telemedis Halodoc dengan AI](https://medium.com/@satriadevopsindonesia/web-scraping-data-telemedis-halodoc-dengan-ai-fadcaa11df78)
- **Dataset (File Excel):** [Google Sheets Raw/Clean Data](https://docs.google.com/spreadsheets/d/1h862JWN6DIYSbyxVO2n14eeXNoiza3BA/edit?usp=sharing&ouid=112871988134392858833&rtpof=true&sd=true)
- **Connect with Me (LinkedIn):** [Satria Bagaskara](https://www.linkedin.com/in/satria-bagaskara/)
