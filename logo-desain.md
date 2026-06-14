# Design.md - Brand Identity & Logo Guideline (SiLab Sipil UMP)

## 1. Brand Overview & Logo Philosophy
- **Institusi:** Universitas Muhammadiyah Parepare (UMP)
- **Konteks Penggunaan:** Sistem Informasi Laboratorium Teknik Sipil (SiLab Sipil)
- **Filosofi Visual:** Logo menggabungkan identitas keislaman/Muhammadiyah (Matahari, Masjid/Kaaba) dengan nilai akademis. Dalam konteks Lab Teknik Sipil, logo ini merepresentasikan fondasi yang kuat, pencerahan ilmu, dan keselamatan kerja.
- **Karakter Desain:** Otoritatif, Akademis, Terpercaya, dan Terstruktur.

---

## 2. Color Palette (Diekstrak dari Logo)
Palet warna ini wajib digunakan sebagai *base color* untuk elemen-elemen yang bersentuhan langsung dengan logo (seperti Header, Sidebar, dan Footer) agar terjadi harmoni visual.

- **UMP Primary Green:** `#006837` (Hijau Tua)
  - *Penggunaan:* Background header, teks utama pada mode terang, border aktif.
- **UMP Accent Gold:** `#F4B400` atau `#FFC107` (Kuning Emas/Matahari)
  - *Penggunaan:* Aksen pada ikon, highlight teks penting, garis pemisah (divider), atau tombol sekunder.
- **Pure White:** `#FFFFFF`
  - *Penggunaan:* Background logo (clear space), teks di atas background hijau.
- **Deep Charcoal:** `#1A1A1A`
  - *Penggunaan:* Teks logo pada versi monokrom/putih, footer.

---

## 3. Logo Anatomy & Variations
Logo universitas biasanya memiliki detail yang rumit. Oleh karena itu, dalam desain UI web, kita harus menggunakan variasi logo yang tepat sesuai konteks layar.

### 3.1. Variasi Logo yang Harus Disiapkan (Aset SVG)
1. **Full Logo (Horizontal):** Logo utuh dengan teks "UNIVERSITAS MUHAMMADIYAH PAREPARE". Digunakan di **Header Desktop** dan **Halaman Login**.
2. **Icon/Mark Only (Simbol):** Hanya lambang/sun/mosque motif tanpa teks. Digunakan untuk **Favicon**, **Sidebar Mobile (Collapsed)**, dan **Splash Screen**.
3. **Monochrome White:** Logo full warna putih. Digunakan untuk background gelap atau foto banner.
4. **Monochrome Green:** Logo full warna hijau. Digunakan untuk dokumen cetak atau background terang.

### 3.2. Clear Space (Ruang Aman)
- Berikan jarak kosong (clear space) di sekeliling logo minimal setara dengan **ketinggian huruf "U"** pada teks universitas.
- **DILARANG:** Menempatkan elemen UI (tombol, teks, garis) yang menabrak atau memotong area clear space logo.

### 3.3. Minimum Size
- **Desktop Header:** Lebar minimal `140px`.
- **Mobile Header / Sidebar:** Lebar minimal `40px` (Gunakan *Icon Only*).
- *Catatan:* Jangan pernah memperkecil logo full di bawah 100px karena teks akan menjadi tidak terbaca (pixelated).

---

## 4. UI Integration Guidelines (Tata Letak di Website)

### 4.1. Top Navigation Bar (Header)
- **Layout:** Logo ditempatkan di **kiri atas** (Left-aligned).
- **Height:** Header memiliki tinggi tetap `64px` atau `72px`. Logo disesuaikan tingginya (misal `48px`) dan diposisikan di tengah secara vertikal.
- **Background:** Putih bersih (`#FFFFFF`) dengan *bottom border* tipis `#E5E7EB` atau *shadow* halus. Logo menggunakan warna asli (Full Color).

### 4.2. Sidebar Navigation (Menu Samping)
- **Expanded State (Desktop):** Logo full (Horizontal) berada di paling atas sidebar dengan padding `24px`. Background sidebar bisa menggunakan `#006837` (Hijau UMP) dengan logo versi putih, ATAU background putih dengan logo warna asli.
- **Collapsed State (Mini Sidebar):** Saat sidebar di-minimize, logo full **harus otomatis berubah** menjadi *Icon/Mark Only*.

### 4.3. Loading State & Splash Screen
- **Animasi:** Saat website pertama kali dibuka atau saat loading data kalkulator Python, tampilkan *Icon Only* logo di tengah layar.
- **Micro-interaction:** Berikan animasi *pulse* atau *rotate* halus pada elemen matahari di logo dengan warna emas (`#F4B400`) untuk memberikan kesan "sistem sedang memproses data".

### 4.4. Favicon & PWA Icon
- Gunakan *Icon/Mark Only* dari logo.
- Pastikan background favicon transparan atau menggunakan hijau UMP (`#006837`) agar ikon terlihat jelas di tab browser.

---

## 5. Do's and Don'ts (Aturan Mutlak)

✅ **DO (Lakukan):**
- Gunakan format **SVG** untuk semua implementasi logo di web agar tetap tajam di layar Retina/4K.
- Pastikan kontras antara logo dan background minimal 4.5:1 (Standar WCAG).
- Gunakan logo sebagai watermark transparan (opacity 5-10%) di halaman cetak laporan praktikum (PDF).

❌ **DON'T (Jangan):**
- **Jangan** mengubah proporsi logo (stretch/mengepaskan secara paksa).
- **Jangan** menambahkan efek *drop shadow*, *glow*, atau *outline* di luar logo.
- **Jangan** meletakkan logo di atas background yang ramai (seperti foto kegiatan lab) tanpa memberikan *overlay* atau *container* putih di belakangnya.
- **Jangan** mengubah warna logo di luar palet yang diizinkan (misal: membuat logo berwarna biru atau merah).

---

## 6. Catatan Teknis untuk Developer (Python/Backend)
Sebagai panduan implementasi teknis (misal menggunakan Django/Flask/FastAPI + React/Vue):
1. **Asset Management:** Simpan aset logo di folder `/static/assets/logo/`.
2. **Theming:** Definisikan warna logo sebagai CSS Variables di root agar mudah di-maintain.
   ```css
   :root {
     --ump-green: #006837;
     --ump-gold: #F4B400;
     --ump-white: #FFFFFF;
   }
   ```
