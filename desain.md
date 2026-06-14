# Design.md - UI/UX Specification for "SiLab Sipil" (Sistem Informasi Laboratorium Teknik Sipil)
## 1. Project Overview
- **Project Name:** SiLab Sipil (Sistem Informasi Laboratorium Teknik Sipil UM Parepare)
- **Target Audience:** Mahasiswa Teknik Sipil, Asisten Laboratorium, Dosen Koordinator, dan Kepala Laboratorium.
- **Core Purpose:** Sebuah platform web terpusat untuk akses modul praktikum, perhitungan/analisis data laboratorium (berbasis logika Python), penjadwalan, pengumpulan laporan, dan manajemen inventaris alat.
- **Design Vibe:** Professional, Academic, Data-Driven, Modern, Clean, dengan sentuhan interaktif yang mencerminkan dunia teknik sipil (konstruksi, material, dan pengukuran).
---
## 2. Design System & Style Guide
### 2.1. Color Palette (Terinspirasi dari Modul Struktur & Bahan & Nuansa Teknik Sipil)
- **Primary Color:** `#006837` (Emerald Green) - Melambangkan identitas Universitas Muhammadiyah, keselamatan (safety), dan pertumbuhan ilmu.
- **Secondary Color:** `#546E7A` (Concrete Grey) - Melambangkan material teknik sipil (beton, agregat, struktur) dan kesan profesional/teknis.
- **Accent Color:** `#F57C00` (Safety Orange) - Digunakan untuk tombol Call-to-Action (CTA), notifikasi, dan elemen interaktif (melambangkan rompi safety/construction).
- **Background:** `#F8F9FA` (Off-White / Light Gray) - Memberikan kesan bersih seperti kertas laporan laboratorium atau meja lab yang steril.
- **Surface/Card:** `#FFFFFF` (Pure White) dengan shadow halus (`box-shadow: 0 4px 6px rgba(0,0,0,0.05)`).
- **Text Primary:** `#212529` (Dark Charcoal) - Untuk keterbacaan data dan angka yang tinggi.
- **Text Secondary:** `#6C757D` (Muted Gray) - Untuk deskripsi dan label.
### 2.2. Typography
- **Heading Font:** `Inter` atau `Montserrat` (Bold, Modern, Tegap seperti struktur bangunan).
- **Body Font:** `Roboto` atau `Open Sans` (Sangat mudah dibaca untuk teks modul yang panjang dan tabel data).
- **Monospace Font (untuk kode/hasil hitungan):** `Fira Code` atau `JetBrains Mono` (Menegaskan aspek kalkulasi dan pemrograman Python).
### 2.3. Iconography & Interactive Elements
- **Style:** Line icons dengan ketebalan 1.5px (misal: Lucide Icons atau Material Symbols).
- **Interactivity (Micro-interactions):**
  - **Icon Struktur & Bahan:** Ikon kubus beton. *Hover effect:* Kubus sedikit "tertekan" (compress) dan muncul retakan halus animasi.
  - **Icon Mekanika Tanah:** Ikon lapisan tanah. *Hover effect:* Partikel tanah kecil jatuh atau bergeser.
  - **Icon Hidrolika:** Ikon tetesan air/saluran. *Hover effect:* Efek riak air (ripple effect) berwarna biru muda.
  - **Icon Ilmu Ukur Tanah:** Ikon Theodolite. *Hover effect:* Lensa theodolite berputar sedikit atau membidik.
  - **Icon Jalan & Aspal:** Ikon jalan raya. *Hover effect:* Garis jalan bergerak seperti animasi mobil melintas.
  - **Buttons:** Tombol utama memiliki efek `scale(1.02)` dan shadow yang dalam saat di-hover.
---
## 3. Information Architecture (Tabs & Navigation)
Sidebar Navigation (Collapsible) dengan Tab utama berikut:
1. **Dashboard (Beranda):** Ringkasan aktivitas, jadwal hari ini, dan notifikasi.
2. **Modul Praktikum:** Dropdown menu berisi 5 sub-tab:
   - Struktur dan Bahan
   - Mekanika Tanah
   - Hidrolika
   - Ilmu Ukur Tanah
   - Jalan dan Aspal
3. **Kalkulator & Analisis Data:** Fitur unggulan berbasis logika Python (Mix Design, Marshall, Poligon, dll).
4. **Jadwal & Presensi:** Kalender interaktif dan QR code presensi.
5. **E-Laporan:** Upload dan tracking status penilaian laporan (Pre-test, Post-test, Analisis Hitungan).
6. **Inventaris Lab:** Katalog alat (Teodolit, Mesin Uji Tekan, Marshall, dll) dengan status ketersediaan.
---
## 4. Page-by-Page UI Layout Specifications
### 4.1. Dashboard (Beranda)
- **Header:** "Selamat Datang, [Nama Praktikan/Asisten]". Menampilkan tanggal dan cuaca (relevan untuk praktikum lapangan seperti IUT).
- **Hero Section:** Kartu besar dengan ilustrasi isometrik laboratorium teknik sipil yang interaktif (bisa di-klik untuk tur virtual).
- **Quick Stats (3 Cards):** 
  1. Praktikum Berikutnya (dengan countdown timer).
  2. Status Laporan (Progress bar: e.g., "Analisis Hitungan: 14 hari deadline").
  3. Nilai Rata-rata (Pre-test & Post-test).
- **Recent Modules:** Grid 2 kolom menampilkan cover modul terbaru dengan tombol "Baca PDF" dan "Simulasi Interaktif".
### 4.2. Halaman Modul Praktikum (Detail View)
- **Layout:** Split screen atau Tabbed content.
- **Left Panel (Daftar Isi):** Navigasi cepat ke Maksud, Alat, Prosedur, Analisis Hitungan, Interpretasi (sesuai format modul).
- **Right Panel (Konten):** 
  - Teks modul yang rapi dengan highlight pada rumus penting (misal: $F_c = P / A$).
  - **Interactive Diagram:** Flowchart prosedur (misal: Diagram Alur Pengujian Marshall) yang bisa di-klik per langkahnya untuk melihat penjelasan detail atau video pendek.
  - **Floating Action Button (FAB):** Tombol "Buka Kalkulator Terkait" (misal: di modul Beton, ada tombol langsung ke Kalkulator Mix Design).
### 4.3. Halaman Kalkulator & Analisis Data (Fitur Unggulan)
- **Concept:** Mirip Jupyter Notebook atau Dashboard Data Science yang di-simplify untuk mahasiswa.
- **Layout:** 
  - **Left Column (Input):** Form input yang terstruktur (misal: Input Berat Agregat, Volume, Slump, dll). Menggunakan slider dan input field dengan validasi real-time.
  - **Right Column (Output):** 
    - Visualisasi Grafik (misal: Grafik Kadar Aspal vs Stabilitas & Flow untuk Marshall) yang di-render dinamis.
    - Tabel Hasil Perhitungan yang bisa di-export ke Excel/PDF.
    - *Badge:* "Powered by Python Analysis Engine" untuk memberikan kesan canggih.
### 4.4. Halaman E-Laporan & Penilaian
- **UI Component:** Kanban Board atau List View dengan status badge.
- **Status Colors:** 
  - `#F57C00` (Orange): "Menunggu Revisi"
  - `#006837` (Green): "Disetujui / Selesai"
  - `#DC3545` (Red): "Terlambat (Sesuai aturan keterlambatan 10 menit / deadline 14 hari)"
- **Detail View:** Menampilkan rubrik penilaian (Presensi 20%, Keaktifan 25%, Laporan 35%, Pre-test 5%, Post-test 15%) dengan progress ring visual.
---
## 5. Responsive & Accessibility Guidelines
- **Mobile First:** Sidebar berubah menjadi Bottom Navigation Bar pada tampilan mobile (penting untuk praktikum lapangan seperti Ilmu Ukur Tanah).
- **Contrast:** Pastikan rasio kontras antara teks `#212529` dan background `#F8F9FA` memenuhi standar WCAG AA.
- **Touch Targets:** Ukuran tombol minimal 44x44px untuk kemudahan penggunaan di lapangan (menggunakan tablet/HP).
---
## 6. AI Prompt Generator (Copy-Paste ini ke AI UI Tool)
> "Design a modern, professional web dashboard for a Civil Engineering Laboratory named 'SiLab Sipil'. The color palette must use Emerald Green (#006837) as primary, Concrete Grey (#546E7A) as secondary, and Safety Orange (#F57C00) for accents, on a clean Off-White (#F8F9FA) background. 
> 
> The UI must feature a left sidebar navigation with tabs: Dashboard, Lab Modules, Data Analysis Calculator, Schedule, Reports, and Inventory. 
> 
> Key visual elements: 
> 1. A hero section with an isometric illustration of a civil engineering lab. 
> 2. Interactive cards for 5 lab subjects: Structure & Materials, Soil Mechanics, Hydraulics, Land Surveying, and Road & Asphalt. Each card should have a unique, thematic icon. 
> 3. A 'Data Analysis' page layout showing a split-screen: left side for data input forms (like concrete mix design or Marshall test parameters), right side for dynamic charts and calculation results. 
> 
> Style: Clean, academic, data-driven, using Inter/Roboto fonts, subtle drop shadows, and rounded corners (8px). Make it look like a high-end SaaS application tailored for university engineering students."
