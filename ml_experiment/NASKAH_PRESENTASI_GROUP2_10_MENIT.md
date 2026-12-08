# Naskah Detail & Panduan Pemahaman Tiap Slide — JagaFakta AI (Group 2)

> **Mengacu 100% pada 15 slide + gambar di:** `Data/JAGAFAKTA-GROUP 2.pptx`  
> **Dosen Pengampu:** Dr. Deffa Rahadiyan, S.Si. (Artificial Intelligence — President University)  
> **Aturan Presentasi dari Dosen:**
> 1. Wajib menampilkan & menjelaskan **Flowchart / Pipeline** sistem (**Slide 5** & **Slide 12**).
> 2. **Presentasi + Demo maksimal `10 menit`**, lalu lanjut **`7–8 menit` Q&A**.

---

## Cara Menggunakan Dokumen Ini

Untuk setiap slide (Slide 1 s.d. Slide 15), tersedia **4 bagian**:
1. **📌 Isi Teks & Gambar di Slide:** Apa saja yang tertulis di slide PowerPoint maupun yang ada di dalam gambar/kartu tempelan pada slide tersebut.
2. **🧠 Penjelasan Mendalam (Agar Kamu Paham 100%):** Penjelasan logika, kode sumber, rumus, dan alasan di balik setiap istilah teknis pada slide. Ini adalah "amunisi otak" supaya kalau ditanya dosen kamu tidak cuma baca teks slide.
3. **🎙️ Naskah Lengkap (Versi Pemahaman Detail):** Penjelasan mengalir lengkap untuk dipahami atau dibacakan saat latihan.
4. **⚡ Naskah Cepat (Target `10 Menit` Presentasi + Demo):** Versi padat agar Slide 1–14 selesai dalam **±6 menit**, memberi ruang **3,5 menit untuk Live Demo**, dan **30 detik penutup di Slide 15**.

---

## ⏱️ Peta Pembagian Waktu (Total `10:00`)

| Bagian | Slide / Aktivitas | Durasi | Timestamp |
|:---|:---|:---:|:---:|
| Pembukaan & Konteks Masalah | Slide 1 – Slide 4 | 1m 30s | `00:00 – 01:30` |
| **Flowchart Pipeline (Wajib!) & Ekosistem** | Slide 5 – Slide 6 | 1m 15s | `01:30 – 02:45` |
| Input, Keamanan, Expert System, SAW, CNN, A* | Slide 7 – Slide 10 | 1m 55s | `02:45 – 04:40` |
| Benchmark 6 Model ML, Arsitektur, Komparasi, Roadmap | Slide 11 – Slide 14 | 1m 20s | `04:40 – 06:00` |
| **LIVE DEMO** (Web `localhost:3000` + Colab/Output) | Cek Fakta, SAW, CNN, A*, & 11 Plot | 3m 30s | `06:00 – 09:30` |
| Penutup & Masuk Sesi Q&A | Slide 15 | 0m 30s | `09:30 – 10:00` |

---

## ⚠️ Daftar Typo di `JAGAFAKTA-GROUP 2.pptx` (Wajib Tahu Sebelum Maju!)

| Slide | Yang Tertulis di PPTX | Seharusnya / Fakta Kode | Cara Menyikapi |
|:---:|:---|:---|:---|
| **1** | `TRANSPARENT VERDIC` | `TRANSPARENT VERDICT` | Tambahkan huruf `T` sebelum export/tampil |
| **3** | Langkah 02 tertulis `Innovation` | `Image Search` (tertera di paragraf deskripsi) | Jika sempat ubah ke `Image Search`; saat bicara ucapkan *reverse image search* |
| **5** | `SANITIZA`, `vERIFY`, serta teks template *"Gather relevant data..." / "Choose and train..."* | `SANITIZE`, `VERIFY`, `SYNTHESIZE`, `EXPLAIN` | Hapus 2 teks sisa template itu; fokus jelaskan flowchart 4 tahapnya |
| **8** | `C5.Vote 100%` dan `Residual Uncertainly` | `C5.Vote 10%` (`30+35+15+10+10 = 100%`) dan `Uncertainty` | Segera ubah `100%` → `10%`! Di `dssConfidence.ts`, `C5 = 0.10` |
| **9** | Label `14/15` | Ini Slide `9/15` | Hapus label `14/15` |
| **11** | **2 paragraf `Lorem ipsum dolor sit amet...`** | Gambar kartu sebelah kanannya sudah benar (`PYTORCH & SCIKIT-LEARN BENCHMARK SUMMARY`), tapi teks sebelah kirinya masih *Lorem ipsum*! | **WAJIB DIGANTI** dengan ringkasan benchmark 6 model (`1.400` sampel, `6` model `1.00` F1 *proof-of-concept*) |
| **14** | `ROAADMAP` dan `Regioal Dialect Expansion` | `ROADMAP` dan `Regional Dialect Expansion` | Rapikan ejaannya |

---

## SLIDE 1 — Cover

### 📌 Isi Teks & Gambar di Slide
- Judul besar: **JAGAFAKTA** (`GROUP 2`)
- Subjudul: **AI-POWERED MULTI-MODAL FACT-CHECKING ENGINE**
- Tagline: **FROM VIRAL CLAIM TO TRANSPARENT VERDIC** *(harusnya VERDICT)*

### 🧠 Penjelasan Mendalam (Pahami Konsepnya)
- **Kenapa disebut *Multi-Modal*?** Karena sistem ini tidak hanya mengecek teks biasa, melainkan mampu memproses **3 jenis input (modalitas)**: Teks/klaim berita (`text`), Gambar/screenshot/meme (`image` Base64), dan Video URL/file (`video`).
- **Kenapa disebut *Transparent Verdict*?** Karena selain memberi label `HOAKS` atau `FAKTA`, aplikasi membongkar alasan di balik skor tersebut menggunakan algoritma kuliah AI (bobot kriteria SAW, aturan IF-THEN Expert System, dan telemetri ConvNet) + menyertakan tautan sumber berita resmi.

### 🎙️ Naskah Detail
> *"Selamat pagi Dr. Deffa Rahadiyan dan teman-teman sekalian. Kami dari **Group 2** mempersembahkan **JagaFakta AI**, sebuah mesin verifikasi fakta dan deteksi hoaks multi-modal berbasis kecerdasan buatan yang dirancang khusus untuk ekosistem informasi Indonesia. Fokus utama proyek kami adalah mengubah klaim viral yang meragukan menjadi **verdict yang transparan** — bukan hanya menebak hoaks atau fakta, tetapi juga memperlihatkan perhitungan matematis dan sumber rujukannya."*

### ⚡ Versi Cepat (`00:00 – 00:20`)
> *"Selamat pagi Dr. Deffa dan teman-teman. Kami dari **Group 2** mempresentasikan **JagaFakta AI** — AI-Powered Multi-Modal Fact-Checking Engine yang mengubah klaim viral menjadi **verdict transparan dan dapat diaudit**."*

---

## SLIDE 2 — The Problem

### 📌 Isi Teks di Slide
- **PROBLEM — Indonesian misinformation outpaces manual checking**
- Poin paragraf:
  1. Forward WhatsApp, screenshot editan, dan video pendek menyebar lintas bahasa daerah lebih cepat daripada tim redaksi mengeceknya.
  2. Chatbot AI generik bersifat **black box** — memberi opini lancar tanpa bobot kriteria terkalibrasi atau jejak audit simbolik.
  3. Verifikasi manual memakan waktu **berjam-jam hingga berhari-hari**, membuat masyarakat rentan termakan narasi manipulatif.

### 🧠 Penjelasan Mendalam (Pahami Konsepnya)
- Ada **dua celah besar** yang dipecahkan JagaFakta:
  1. **Masalah Kecepatan & Bahasa:** Masyarakat Indonesia banyak meneruskan broadcast WhatsApp berisi teks campuran bahasa Indonesia dan daerah (Jawa, Sunda, Melayu, Batak) serta screenshot yang dipotong konteksnya. Media pemeriksa fakta manusia (seperti Mafindo/jurnalis) butuh investigasi manual berjam-jam.
  2. **Masalah *Black-Box LLM*:** Kalau pengguna langsung copy-paste ke ChatGPT/Gemini biasa tanpa arsitektur sistem, LLM hanya memberi paragraf opini + angka persentase acak (sering *hallucinate* / terlalu percaya diri) tanpa standar bobot jurnalistik yang jelas.

### 🎙️ Naskah Detail
> *"Pada Slide 2 ini, kami merangkum akar masalah misinformasi di Indonesia. Pertama, penyebaran hoaks lewat pesan berantai WhatsApp, tangkapan layar yang diedit, dan video pendek lintas bahasa daerah jauh lebih cepat dibanding kapasitas cek fakta manual yang memakan waktu berjam-jam bahkan berhari-hari. Kedua, ketika pengguna beralih ke chatbot AI generik, chatbot tersebut bekerja sebagai **kotak hitam (black box)**: ia memberikan jawaban meyakinkan tanpa bobot kriteria penilaian yang terukur dan tanpa aturan logika yang bisa diaudit. Akibatnya, masyarakat tetap kesulitan membedakan mana kesimpulan AI yang valid dan mana yang sekadar tebakan bahasa."*

### ⚡ Versi Cepat (`00:20 – 00:45`)
> *"Di Slide 2, misinformasi di Indonesia — lewat WhatsApp, screenshot editan, dan bahasa daerah — menyebar jauh lebih cepat daripada cek fakta manual yang butuh berjam-jam. Di sisi lain, chatbot AI biasa bersifat **black-box**: memberi opini tanpa bobot kriteria dan tanpa audit trail."*

---

## SLIDE 3 — The Old Flow

### 📌 Isi Teks di Slide
- Judul: **The Old Flow — 5 Fragmented Step, 0 Audit trail**
- 5 node: **01 WhatsApp**, **02 Innovation** *(maksudnya Image Search)*, **03 Google Tab**, **04 Keyword Filter**, **05 Generic Chat**.
- Deskripsi: Pengguna berpindah-pindah secara manual antar forward WhatsApp, tab Google tak terverifikasi, pencarian gambar terbalik (*reverse image lookup*), filter kata kunci regex, dan chatbot *black-box* — kehilangan konteks, waktu, dan akuntabilitas matematis di tiap perpindahan.

### 🧠 Penjelasan Mendalam (Pahami Konsepnya)
- Slide ini membandingkan **alur konvensional** sebelum ada JagaFakta AI:
  - **Keyword/Regex Filter** gampang dikelabui (kalau kata `"VIRAL"` diganti sinonimnya atau hoaks ditulis dengan gaya bahasa ilmiah yang rapi, filter regex langsung lolos/gagal).
  - **Reverse Image Lookup & Google Tab** menuntut pengguna membuka banyak tab terpisah secara manual dan menilai sendiri mana situs blog abal-abal vs portal berita tepercaya.
  - Tidak ada **jejak audit (*audit trail*)**: tidak tersimpan di database, tidak ada skor pembobotan, dan tidak ada peta keterkaitan antar-isu hoaks.

### 🎙️ Naskah Detail
> *"Slide 3 memperlihatkan alur lama masyarakat saat menerima berita mencurigakan. Mereka harus melewati lima langkah terpisah tanpa koneksi satu sama lain: menerima forward di **WhatsApp**, lalu mencari manual gambarnya (*reverse image search*), membuka banyak **tab Google**, mungkin mengandalkan **filter kata kunci** sederhana yang mudah diakali, hingga bertanya ke **chatbot generik**. Setiap perpindahan antar-alat ini membuang waktu, menghilangkan konteks asli pesan, dan tidak meninggalkan **jejak audit matematis** sama sekali."*

### ⚡ Versi Cepat (`00:45 – 01:10`)
> *"Pada Slide 3, alur pengecekan lama terpecah menjadi lima langkah manual: dari WhatsApp, pencarian gambar, tab Google, filter keyword kaku, sampai chat AI generik — membuang waktu dan menghasilkan **nol jejak audit**."*

---

## SLIDE 4 — The Solution

### 📌 Isi Teks & Gambar di Slide
- Judul: **ONE PLATFORM, WHITE-BOX AI**
- Deskripsi: JagaFakta AI menyatukan real-time Gemini fact grounding, Forward Chaining rules, SAW decision weighting, Week 12 ConvNet telemetry, dan A* cluster tracing dalam satu sistem teraudit.
- **Gambar Kartu Kanan (`image18.png` — *Live VerdictCard*):**
  - Header: `JagaFakta AI · Live VerdictCard` | Badge merah: `HOAKS TERDETEKSI · 87%`
  - Kotak **DSS SAW CONFIDENCE BREAKDOWN (WEEK 7)**: bar warna 5 segmen: `C1 Source (30%) · C2 AI Match (35%) · C3 Neutrality (15%) · C4 Hoax DNA (10%) · C5 Consensus (10%)`
  - Kotak kiri **HOAX DNA (WEEK 6 CF)**: `Urgency Rule R1: CF 0.85`, `Unverified Authority R2: CF 0.78`
  - Kotak kanan **CONVNET TELEMETRY (W12)**: `Mode: 1D Text-CNN (F=3, K=64)`, `Output Vol O = ⌊(W−F+2P)/S⌋+1`

### 🧠 Penjelasan Mendalam (Pahami Konsepnya)
- **Apa bedanya *Black-Box AI* dan *White-Box AI*?**
  - *Black-Box*: Input masuk → keluar hasil `"Hoaks 87%"`, selesai. Kita tidak tahu dari mana `87%` itu.
  - *White-Box* (seperti terlihat di gambar kartu Slide 4): Angka `87%` dipecah langsung di hadapan pengguna menjadi **5 komponen SAW**, lalu dijelaskan pola retorikanya lewat **Hoax DNA (`R1 CF 0.85`, `R2 CF 0.78`)**, dan dijelaskan struktur n-gram-nya lewat **ConvNet Telemetry (`1D Text-CNN`)**.

### 🎙️ Naskah Detail
> *"Untuk menjawab masalah tersebut, Slide 4 memperkenalkan solusi kami: **One Platform, White-Box AI**. Seperti terlihat pada pratinjau **VerdictCard** di sisi kanan, saat suatu klaim mendapat status **Hoaks Terdeteksi 87%**, pengguna tidak hanya menerima angka mentah. Di bawahnya langsung tampil rincian **DSS SAW 5 kriteria** dari Week 7 (`C1` sampai `C5`), kartu **Hoax DNA Week 6** yang menunjukkan aturan mana yang terpicu beserta nilai Certainty Factor-nya (`0.85` dan `0.78`), serta **ConvNet Telemetry Week 12** yang memperlihatkan kalkulasi arsitektur CNN-nya."*

### ⚡ Versi Cepat (`01:10 – 01:30`)
> *"Slide 4 adalah solusi kami: **One Platform, White-Box AI**. Seperti di kartu kanan, skor `87%` dibedah terbuka lewat rincian **SAW Week 7**, aturan **Hoax DNA Week 6**, dan telemetri **ConvNet Week 12**."*

---

## SLIDE 5 — Flowchart / Pipeline Sistem ⭐ (SYARAT WAJIB DOSEN!)

### 📌 Isi Teks di Slide
- Judul: **1 Close-Loop Pipeline, 4 Stages**
- 4 Tahapan Flowchart:
  1. **SANITIZE** *(di PPTX masih tertulis `SANITIZA`)* — OWASP XSS & null-byte guard
  2. **VERIFY** *(di PPTX tertulis `vERIFY`)* — Gemini grounding + Redis cache
  3. **SYNTHESIZE** — `Expert CF + SAW + ConvNet`
  4. **EXPLAIN** — `VerdictCard, A* & AI Chat`
- *(Catatan: abaikan 2 kalimat sisa template di bagian atas slide: "Gather relevant data..." / "Choose and train..." atau hapus sebelum tampil).*

### 🧠 Penjelasan Mendalam (Pahami Konsepnya — Mengacu `src/app/api/check/route.ts`)
Ini adalah **flowchart eksekusi kode nyata** di backend `/api/check`:
- **Tahap 1 — SANITIZE:** Sebelum menyentuh AI atau database, request dicek **IP Rate Limiter** (Upstash Redis), lalu fungsi `sanitizeInput()` (`src/lib/security.ts`) membersihkan tag `<script>`, URI `javascript:`, *event handler* `onerror=`, dan *null bytes* `\0`, serta membatasi teks maks `3.000` karakter. Lalu input di-hash menjadi kunci unik **SHA-256** (`hashContent()`).
- **Tahap 2 — VERIFY:** Backend mengecek apakah hash SHA-256 sudah ada di **Redis Cache** (`getCached`). Jika ada, langsung kembalikan dengan flag `is_cached: true`. Jika belum, panggil Gemini API (`gemini-3.5-flash-lite` dengan fallback otomatis ke `gemini-3.8-flash`) dengan timeout guard (`30 detik` teks/gambar, `60 detik` video) untuk menghasilkan analisis semantik + daftar sumber awal.
- **Tahap 3 — SYNTHESIZE:** Di sinilah penggabungan algoritma kuliah AI terjadi secara berurutan:
  1. `runHoaxDNAExpertSystem(content)` (**Week 6**) mencari pola manipulatif lokal dan menggabungkannya dengan temuan Gemini.
  2. `calculateDSSConfidenceScore(dssInput)` (**Week 7 SAW**) menghitung ulang `confidence_score` akhir dari 5 kriteria berbobot (`C1–C5`) menggantikan angka mentah Gemini!
  3. `runCNNAnalysis(...)` (**Week 12**) menghitung dimensi & fitur ConvNet (1D Text-CNN atau 2D Visual Forensics).
- **Tahap 4 — EXPLAIN:** Hasil akhir disimpan ke tabel `fact_checks` di **Supabase PostgreSQL** + disimpan ke Redis cache, lalu dikirim ke UI untuk merender **VerdictCard**, terhubung ke peta **Jaringan A\***, dan bisa ditindaklanjuti di **AI Chat Mode**.

### 🎙️ Naskah Detail
> *"Masuk ke Slide 5 yang merupakan **flowchart/pipeline inti** dari JagaFakta AI — alur tertutup empat tahap yang dijalankan setiap kali klaim masuk ke endpoint `POST /api/check`.*
> *Pertama adalah **Sanitize**: input dari pengguna melewati rate limiter IP berbasis Redis, dibersihkan dari ancaman injeksi XSS maupun null-byte oleh `security.ts`, divalidasi batas 3.000 karakter, lalu di-hash dengan **SHA-256**.*
> *Kedua adalah **Verify**: sistem memeriksa cache Redis menggunakan hash SHA-256 tersebut. Jika belum tersimpan, klaim diteruskan ke **Gemini 3.5 Flash-Lite** dengan cadangan **Gemini 3.8 Flash** di bawah batas waktu 30 detik untuk teks/gambar dan 60 detik untuk video guna mengevaluasi klaim dan mengekstrak sumber berita.*
> *Ketiga adalah **Synthesize**: output Gemini masuk ke proses sintesis algoritma AI kita — aturan **Expert System Forward Chaining (Week 6)** dijalankan dan digabungkan, **SAW DSS (Week 7)** menghitung ulang skor keyakinan akhir yang objektif, dan **CNN Analyzer (Week 12)** menghasilkan telemetri layer ConvNet.*
> *Keempat adalah **Explain**: seluruh paket data disimpan ke Supabase, di-cache ke Redis, lalu ditampilkan melalui **VerdictCard**, dihubung-petakan ke graf **Jaringan Hoaks A\***, dan siap didiskusikan melalui **AI Chat**."*

### ⚡ Versi Cepat (`01:30 – 02:15`)
> *"Slide 5 menampilkan **flowchart pipeline 4 tahap** di backend `/api/check`. Tahap 1 **Sanitize**: cek rate limit Redis, bersihkan XSS/null-byte, dan buat hash SHA-256. Tahap 2 **Verify**: cek cache Redis atau jalankan Gemini dual-fallback. Tahap 3 **Synthesize**: gabungkan **Expert System Week 6**, **SAW Week 7**, dan **CNN Week 12**. Tahap 4 **Explain**: simpan ke Supabase dan tampilkan di **VerdictCard**, graf **A\***, serta **AI Chat**."*

---

## SLIDE 6 — The Ecosystem

### 📌 Isi Teks di Slide
- Hub Pusat: **JAGA FAKTA AI**
- 5 Engine di sekeliling hub:
  1. **Expert System (W6)** — *Forward Chaining · CF Rules*
  2. **SAW DSS (W7)** — *5-Criteria Weighted Utility*
  3. **ConvNet (W12)** — *1D Text-CNN & 2D Visual*
  4. **A\* Graph (W4)** — *28 Clusters · Super-Spreaders*
  5. **Gemini & Guard** — *Dual-Model + OWASP 6/6*

### 🧠 Penjelasan Mendalam (Pahami Konsepnya)
- Mengapa arsitekturnya berbentuk **ekosistem 5 mesin** dan bukan 1 model saja? Karena **setiap engine menambal kelemahan engine lainnya**:
  - *Gemini LLM* unggul memahami bahasa daerah & konteks luas, tapi bersifat *black-box* dan tidak bisa melacak jaringan antar-topik.
  - *Expert System (W6)* menangkap pola retorika manipulasi secara deterministik (`IF-THEN`).
  - *SAW DSS (W7)* memaksa skor keyakinan dikalibrasi oleh bukti sumber dan netralitas bahasa.
  - *ConvNet (W12)* menganalisis pola lokal n-gram / forensik dimensi gambar.
  - *A\* Graph (W4)* menganalisis struktur makro: bagaimana topik ini terhubung dengan kluster hoaks lain di masyarakat.

### 🎙️ Naskah Detail
> *"Slide 6 merangkum arsitektur ekosistem JagaFakta AI yang mengintegrasikan lima modul kecerdasan buatan menjadi satu kesatuan. Di sekeliling inti JagaFakta ada: **Gemini & Security Guard** sebagai gerbang verifikasi dan pelindung OWASP; **Expert System Week 6** untuk mendeteksi Hoax DNA berbasis aturan; **SAW DSS Week 7** untuk pembobotan skor yang adil; **ConvNet Week 12** untuk analisis fitur lokal 1D teks dan 2D citra; serta **A\* Graph Search Week 4** untuk memetakan jalur penyebaran di antara 28 kluster topik hoaks."*

### ⚡ Versi Cepat (`02:15 – 02:45`)
> *"Di Slide 6, kelima modul AI kita bekerja saling melengkapi di sekitar inti JagaFakta: keamanan **OWASP + Gemini**, **Expert System (W6)**, **SAW DSS (W7)**, **ConvNet (W12)**, dan **A\* Graph (W4)**."*

---

## SLIDE 7 — Multi-Modal Ingestion & Defense-in-Depth Security

### 📌 Isi Teks & Gambar di Slide
- Judul: **Multi-modal ingestion with defense-in-depth**
- 3 Jalur Input (kiri):
  1. **Text & Regional Dialects:** Indonesian, Javanese, Sundanese, Malay, Batak, Tagalog & English (`≤3,000 chars`)
  2. **Screenshot & Meme Upload:** Base64 MIME validation + Sharp image normalization for 2D Forensics
  3. **Video & WhatsApp Webhook:** Meta WABA & Twilio ingestion returning cited Bahasa Indonesia verdicts
- **Gambar Kartu Kanan (`image29.png` — `OWASP SANITIZATION SUITE · 6/6 INJECTION TESTS PASSED`):**
  - `XSS Script Tag Removal (<script>)` → **BLOCKED**
  - `Event Handler Sanitizer (onerror=)` → **BLOCKED**
  - `JavaScript URI Neutralizer (javascript:)` → **BLOCKED**
  - `Null-Byte & Control Char Purge (\0)` → **BLOCKED**
  - `Upstash Redis Sliding Rate Limiter` → **ACTIVE**
  - `SHA-256 Deduplication Key Cache` → **<5ms HIT**
  - Catatan bawah gambar: `Verified via ml_experiment/test_security_sanitization.py & src/lib/security.ts`

### 🧠 Penjelasan Mendalam (Pahami Konsepnya)
- **Defense-in-Depth (Modul 09 & 11 Keamanan AI):** Input dari publik tidak boleh langsung dimasukkan ke dalam *prompt* AI atau *query* SQL karena rawan **XSS / Prompt Injection / DoS Kuota API**.
- Maka ada beberapa lapis pengaman:
  1. `sanitizeInput()` di `src/lib/security.ts` membersihkan 4 vektor serangan (sudah terbukti lewat skrip Python `test_security_sanitization.py` dengan **6 dari 6 payload injeksi diblokir**).
  2. **Rate Limiter Redis** mencegah satu IP mengebom endpoint dan menghabiskan kuota Gemini.
  3. **Validasi MIME Base64 & library `sharp`** memastikan upload gambar benar-benar file citra valid.
  4. **WhatsApp Webhook (`/api/whatsapp/webhook`)** sudah mendukung verifikasi `hub.verify_token` Meta WABA dan parser form Twilio (`application/x-www-form-urlencoded`).

### 🎙️ Naskah Detail
> *"Slide 7 membahas kemampuan input multi-modal sekaligus keamanannya sesuai Modul 09 dan 11. Di sisi kiri, JagaFakta mampu menerima teks hingga 3.000 karakter dalam bahasa Indonesia, daerah seperti Jawa, Sunda, Melayu, Batak, hingga Tagalog dan Inggris; menerima unggahan screenshot atau meme dengan validasi MIME Base64 dan normalisasi gambar via `sharp`; serta menerima video dan pesan terusan lewat webhook WhatsApp Meta WABA/Twilio.*
> *Di kartu kanan, seluruh input tersebut dijaga lapisan **defense-in-depth**: penghapusan tag `<script>`, sanitasi event handler `onerror=`, netralisasi `javascript:` URI, penghapusan *null-byte* (`\0`) — semuanya lulus **6 dari 6 uji injeksi** pada `test_security_sanitization.py` — ditambah sliding rate limiter Upstash Redis dan deduplikasi SHA-256."*

### ⚡ Versi Cepat (`02:45 – 03:15`)
> *"Slide 7 menunjukkan input multi-modal kita — teks lintas bahasa daerah (≤3.000 karakter), gambar meme, hingga video & WhatsApp webhook — yang seluruhnya diamankan sanitasi OWASP (`6/6` uji XSS dan null-byte terblokir) serta rate limiter Redis."*

---

## SLIDE 8 — Transparent Scoring from Expert Rules & SAW

### 📌 Isi Teks & Gambar di Slide
- Judul: **Transparent scoring from Expert Rules & SAW**
- **SAW Confidence Weights:** $V_i = \sum (w_j \times r_{ij}), \sum w_j = 1.00$
  - `C1-Source 30%`, `C2. AI Match 35%`, `C3. Neutrality 15%`, `C4. DNA 10%`, `C5. Vote 10%` *(perbaiki typo `100%` di PPTX!)*
- **Certainty Factor Combination (Week 6):** $\text{CF}_{\text{comb}} = \text{CF}_1 + \text{CF}_2(1 - \text{CF}_1)$
  - Contoh bar di slide: `Primary Rule CF1 (0.70)` + `Combination CF2(1-CF1) (+0.24)` + `Residual Uncertainty 6%` *(maksudnya jika `CF1 = 0.70` dan `CF2 = 0.80`, maka `0.70 + 0.80 × (1 - 0.70) = 0.70 + 0.24 = 0.94`, tersisa ketidakpastian `6%`!).*
- **Gambar Kartu (`image37.png` — `Active Hoax DNA Rules (src/lib/expertSystem.ts)`):**
  - `R1 · Urgency & Viral Forward`
  - `R2 · Unverified Fake Authority`
  - `R3 · Fear & Emotional Framing`
  - `R4 · Conspiracy Pattern`
  - `R5 · Sensational All-Caps / !!!`
  - `R6 · Out-of-Context Archive`
  - `R7 · Synthetic / Edited Claim`
  - `R8 · Credible Source Mitigation`

### 🧠 Penjelasan Mendalam (Pahami Konsepnya)
- **Bagaimana angka contoh `0.70 + 0.24 = 0.94` (sisa `6%`) itu didapat?**
  - Misal Aturan 1 terpicu dengan keyakinan `CF1 = 0.70` (70%), dan Aturan 2 dengan pola sama terpicu dengan `CF2 = 0.80` (80%).
  - Tidak boleh langsung dijumlah (`0.70 + 0.80 = 1.50` / 150% itu mustahil!).
  - Maka di `expertSystem.ts` dipakai rumus Week 6: $\text{CF}_{\text{comb}} = 0.70 + 0.80 \times (1 - 0.70) = 0.70 + 0.24 = \mathbf{0.94}$ (`94%`), dengan sisa ketidakpastian (`residual uncertainty`) `1 - 0.94 = 6%`.
- **Kenapa di SAW (`dssConfidence.ts`), bobot `C2 (35%)` dan `C1 (30%)` paling besar?**
  - Karena keputusan hoaks atau fakta paling ditentukan oleh **kecocokan fakta semantik AI (`35%`)** dan **kredibilitas sumber resmi (`30%`)**, sementara gaya bahasa (`C3 = 15%`), inversi pola Hoax DNA (`C4 = 10%`), dan voting komunitas (`C5 = 10%`, default `50%` sebelum ada vote) berfungsi sebagai pengimbang agar tidak bias satu faktor.

### 🎙️ Naskah Detail
> *"Slide 8 menjelaskan logika matematis dua materi inti: **Expert System Week 6** dan **Decision Support System SAW Week 7**.*
> *Pada blok Expert System di `expertSystem.ts`, mesin **Forward Chaining** mencocokkan teks input terhadap basis aturan `IF-THEN` (`R1` sampai `R8`, seperti urgensi viral, pencatutan figur otoritas palsu, pemancingan emosi/ketakutan, hingga narasi konspirasi). Bila lebih dari satu aturan mendeteksi pola yang sama, bobotnya digabung dengan rumus **Certainty Factor**: misalnya aturan utama `CF₁ = 0.70` dikombinasikan dengan aturan kedua memberi tambahan `0.24` menjadi `94%`, menyisakan `6%` ketidakpastian — terjamin tidak pernah melampaui 100%.*
> *Selanjutnya pada **DSS SAW**, hasil tersebut dimasukkan ke lima kriteria ternormalisasi: `C1` kredibilitas sumber (`30%`), `C2` konsistensi konten AI (`35%`), `C3` netralitas bahasa (`15%`), `C4` pola Hoax DNA (`10%`), dan `C5` konsensus komunitas (`10%`) — seluruh bobot berjumlah tepat `1.00` untuk menghasilkan skor keyakinan akhir yang terbuka."*

### ⚡ Versi Cepat (`03:15 – 03:45`)
> *"Di Slide 8, sistem pakar **Week 6 Forward Chaining** mendeteksi aturan `R1–R8` dan menggabungkan keyakinannya lewat rumus **Certainty Factor** (seperti contoh `0.70 + 0.24 = 94%`, sisa `6%`). Lalu **DSS SAW Week 7** menggabungkan 5 kriteria (`C1 30%`, `C2 35%`, `C3 15%`, `C4 10%`, `C5 10%`) untuk menghasilkan skor keyakinan akhir yang transparan."*

---

## SLIDE 9 — Deep Learning ConvNet Modalities (Week 12)

### 📌 Isi Teks & Gambar di Slide
- Judul: **Two ConvNet modalities. Exact spatial math.** *(abaikan teks `14/15` di pojok)*
- Arsitektur ringkas: `Conv1D/Conv2D → BatchNorm + ReLU + MaxPool → Flatten + Fully Connected + Dropout` | `Parameters: 14,465 | Best F1: 1.00`.
- **2 Gambar Kartu (`image40.png` & `image41.png`):**
  1. **1D TEXT-CNN ENGINE:** `Tokens × 64 Embed` → `Conv1D(K=64, F=3)` → `Max-Over-Time Pool` → `FC(64→1) Sigmoid` → **`14,465 Params`**.
  2. **2D VISUAL FORENSICS:** `128×128×3 RGB Tensor` → `Conv2D(32, 5×5)` → `MaxPool(2×2)` → `Conv2D(64, 3×3)` → **`Flatten(65,536)→FC`**.

### 🧠 Penjelasan Mendalam (Pahami Rumus & Asal Angka `14,465` & `65,536` — Mengacu `src/lib/cnnAnalysis.ts`)
Jika dosen bertanya **"Dari mana angka `14.465` dan `65.536` itu?!"**, ini dia hitungannya:
- **Pada 1D Text-CNN (`14.465` parameter):**
  - Layer `Conv1D` punya `K = 64` filter, `kernel F = 3`, input channels `D_in = 64`:
    $$\text{Params Conv1D} = (F \times D_{\text{in}} + 1) \times K = (3 \times 64 + 1) \times 64 = 193 \times 64 = \mathbf{12.352}$$
  - Layer `FC` (`64 → 32` lalu `32 → 1`):
    $$(64 + 1) \times 32 + (32 + 1) \times 1 = 2.080 + 33 = \mathbf{2.113}$$
  - **Total = $12.352 + 2.113 = \mathbf{14.465}$ parameter!**
- **Pada 2D Visual Forensics (`Flatten 65,536`):**
  - Gambar diresize ke $W = 128 \times 128 \times 3$.
  - Setelah `Conv2D_1` (`F=5, P=2, S=1`, pakai rumus Slide 40 $O = \lfloor(128 - 5 + 4)/1\rfloor + 1 = 128$) → jadi `128×128×32`.
  - Setelah `MaxPool 1` (`2×2, stride 2`) → dimensi turun 50% jadi `64×64×32`.
  - Setelah `Conv2D_2` (`F=3, P=1, S=1, K=64`) → `64×64×64`.
  - Setelah `MaxPool 2` (`2×2, stride 2`) → `32×32×64`.
  - Saat di-**Flatten**: $32 \times 32 \times 64 = \mathbf{65.536}$ elemen!
- **Dan untuk PyTorch CNN sungguhan (`FakeNewsClassifierCNN` di `jagafakta_ml_pipeline.py`):** Ditraining dengan data TF-IDF `3000` fitur → `Conv1d(32, k=5)` → `MaxPool(2)` (`1500`) → `Conv1d(64, k=3)` → `MaxPool(2)` (`750`) → `Flatten(48.000)` → `FC(64)` → `Dropout(0.3)` → `FC(1, Sigmoid)` hingga meraih **Best F1: 1.00**.

### 🎙️ Naskah Detail
> *"Slide 9 memaparkan implementasi **Week 12 CNN**. Di kartu kiri, modalitas **1D Text-CNN** menggunakan 64 filter ber-kernel 3 (*sliding n-gram window*) yang diikuti *Max-Over-Time Pooling* sehingga tetap bisa mendeteksi frasa hoaks di mana pun posisinya di kalimat (*spatial invariance*), dengan total tepat **14.465 parameter**. Di kartu kanan, modalitas **2D Visual Forensics** memodelkan citra input `128×128×3` melewati dua tahap konvolusi (`5×5` lalu `3×3`) dan dua *Max Pooling 2×2* hingga menghasilkan vektor Flatten **65.536 dimensi** untuk memeriksa ketidaksesuaian tepi dan noise kompresi pada meme editan. Sementara di eksperimen Python/Colab, model PyTorch `FakeNewsClassifierCNN` kami telah dilatih langsung hingga mencatat **F1 1.00**."*

### ⚡ Versi Cepat (`03:45 – 04:15`)
> *"Slide 9 menerapkan materi **Week 12 CNN** pada dua modalitas: **1D Text-CNN** (`14.465` parameter) dengan *Max-Over-Time Pooling* untuk pola n-gram teks, dan **2D Visual Forensics** (`128×128×3` → Flatten `65.536`) untuk gambar/meme, didukung model PyTorch terlatih di Colab dengan F1 `1.00`."*

---

## SLIDE 10 — Hoax Network Graph (A* vs Dijkstra — Week 4)

### 📌 Isi Teks di Slide
- Judul: **From Dijkstra to A\* across 28 clusters — Searching Hoax Connections with A\***
- Poin Proses:
  - Menganalisis **28 kluster topik hoaks** (lintas 7 kategori: kesehatan, politik, ekonomi, teknologi, agama, bencana, sosial).
  - Mengukur kekuatan relasi antar-topik (`weight = 1 - strength`).
  - Menggunakan algoritma **A\*** untuk mencari jalur paling relevan, menyaring topik tidak terkait secara otomatis, dan menemukan penghubung lintas kategori.
- **Result:** Lebih cepat & fokus dibanding Dijkstra, menemukan koneksi hoaks lintas kategori, dan mendeteksi topik **"super-spreader"**.

### 🧠 Penjelasan Mendalam (Pahami Konsepnya — Mengacu `src/lib/graphSearch.ts`)
- **Perbedaan Formula Week 4:**
  - **Dijkstra:** $f(n) = g(n)$ (hanya menghitung biaya kumulatif nyata dari node awal). Akibatnya node dieksplorasi melebar ke semua arah (*blind*).
  - **A\*:** $f(n) = g(n) + h(n)$ (menambahkan heuristik estimasi jarak sisa ke tujuan: $h = 0.1$ jika satu kategori, $h = 0.8$ jika beda kategori). Akibatnya node yang menjauhi kategori target otomatis kalah prioritas di *Priority Queue*, sehingga `nodesExplored` jauh lebih kecil!
- **Bagaimana Super-Spreader dihitung (`detectSuperSpreaders`)?**
  - Menggunakan kombinasi **60% Degree Centrality** (banyaknya koneksi langsung ke topik lain) + **40% Betweenness Centrality** (berapa sering topik tersebut dilewati oleh jalur terpendek antar topik).

### 🎙️ Naskah Detail
> *"Slide 10 mengangkat materi **Week 4 Search** pada fitur Peta Jaringan Hoaks. Kami memodelkan **28 kluster topik hoaks** lintas 7 kategori dalam graf berbobot, di mana biaya edge berbanding terbalik dengan kekuatan keterkaitan topik (`1 - strength`). Saat melacak hubungan antar-isu — misalnya dari kluster kesehatan ke kluster teknologi — algoritma **A\*** memanfaatkan heuristik kategori (`h(n) = 0.1` untuk satu kategori dan `0.8` untuk lintas kategori) sehingga mengeksplorasi jauh lebih sedikit node dibandingkan **Dijkstra** yang bersifat blind. Selain itu, fungsi sentralitas mendeteksi node **super-spreader** berdasarkan 60% degree dan 40% betweenness centrality."*

### ⚡ Versi Cepat (`04:15 – 04:40`)
> *"Pada Slide 10 (Week 4), kami memetakan **28 kluster topik hoaks**. Algoritma **A\*** menggunakan heuristik kategori (`h = 0.1 / 0.8`) agar pencarian koneksi hoaks lintas kategori lebih hemat eksplorasi dibanding Dijkstra, sekaligus mengidentifikasi topik **super-spreader**."*

---

## SLIDE 11 — Six Models Benchmarked on Indonesian NLP

### 📌 Isi Teks & Gambar di Slide
- Judul besar: **SIX MODELS BENCHMARKED ON INDONESIAN NLP.**
- *(Catatan: Teks di sisi kiri masih berisi 2 blok placeholder **`Lorem ipsum...`** — segera ganti sebelum presentasi!)*
- **Gambar Kartu Kanan (`image51.png` — `PYTORCH & SCIKIT-LEARN BENCHMARK SUMMARY`):**
  - `Stratified Split: 70% Train · 15% Val · 15% Test`
  - `Preprocessing: PySastrawi stemming + TF-IDF n-gram(1,2), 3,000 features`
  - `Models Tested: Naïve Bayes, Logistic Regression, SVM Linear, Random Forest, PyTorch DNN (3000→128→64→1), PyTorch Conv1D CNN`
  - `Artifacts Generated: 11 diagnostic PNG charts + best_cnn_model.pt + Colab Notebook`
  - `Scientific Note (kotak kuning): Controlled dataset yields 1.00 F1 proof-of-concept; real noisy TurnBackHoax corpora target 85–94% F1 with IndoBERT fine-tuning.`

### 🧠 Penjelasan Mendalam (Pahami Detail Training-nya!)
Ini adalah **bukti proses training AI** yang hampir pasti ditanyakan dosen:
- **Dataset:** `dataset_hoaks_indonesia.csv` berisi **1.400 sampel seimbang (`700 HOAKS`, `700 FAKTA`)**, dilengkapi `15%` *hard-cases* (hoaks bergaya formal & fakta bergaya santai) dan *noise*.
- **Split Data:** `980` Train (`70%`), `210` Validation (`15%`), `210` Test (`15%`) memakai `stratify=y` agar seimbang.
- **Preprocessing & Fitur:** Lowercase, buang URL/mention, ubah tanda seru berulang menjadi token fitur (`seru_berulang` / `sangat_mendesak`), **pertahankan kata negasi (`tidak, bukan, jangan, tanpa, belum`)** saat stopword removal, stemming **PySastrawi**, lalu diekstrak dengan `TfidfVectorizer(ngram_range=(1, 2), max_features=3000, min_df=2, sublinear_tf=True)` — hanya di-`fit` pada `X_train` agar **tidak ada data leakage**.
- **6 Model:** Naïve Bayes (`alpha=1.0`, Week 9), Logistic Regression (`C=1.0`, Week 10), SVM (`LinearSVC` + `CalibratedClassifierCV`, Week 10), Random Forest (`100` trees, Week 10), PyTorch DNN (`3000→128→64→1` pakai `BatchNorm1d` & `Dropout`, Week 10), dan PyTorch CNN (`Conv1D` 32→64 filters, Week 12). Kedua model PyTorch dilatih `20 epochs`, `batch_size=32`, `BCELoss`, `Adam(lr=0.001)`.
- **Scientific Note (Kotak Kuning):** Kenapa nilainya `1.00`? Karena dataset uji coba disintesis dengan struktur leksikal yang cukup terpisah untuk memvalidasi kelayakan pipeline (*proof-of-concept*); jika nanti memakai data liar TurnBackHoax/Mafindo, target performa realistis adalah **85–94% F1** dengan fine-tuning **IndoBERT**.

### 🎙️ Naskah Detail
> *"Slide 11 merangkum proses **training dan benchmarking 6 model Machine Learning dan Deep Learning** di Python dan Google Colab seperti terlihat pada kotak ringkasan di kanan. Kami menggunakan 1.400 sampel seimbang (700 Hoaks dan 700 Fakta) yang dibagi secara stratified menjadi **70% Train (980), 15% Validation (210), dan 15% Test (210)**. Setiap teks dibersihkan, dipertahankan kata negasinya, di-stem dengan **PySastrawi**, lalu diubah menjadi **3.000 fitur TF-IDF unigram-bigram**.*
> *Keenam model — Naïve Bayes, Logistic Regression, SVM Linear, Random Forest, PyTorch DNN (`3000→128→64→1`), dan PyTorch Conv1D CNN — dilatih dan dievaluasi menghasilkan 11 grafik diagnostik serta model tersimpan `best_cnn_model.pt`. Sesuai catatan ilmiah di kotak kuning, skor `1.00` diperoleh pada dataset terkontrol sebagai validasi pipeline (*proof-of-concept*), sedangkan pada korpus nyata TurnBackHoax yang lebih ambigu target realistisnya adalah `85–94%` F1 dengan IndoBERT."*

### ⚡ Versi Cepat (`04:40 – 05:05`)
> *"Di Slide 11, kami melatih dan membandingkan **6 model** (Week 9–12) di Google Colab pada 1.400 data split **70/15/15**, preprocessing **PySastrawi + TF-IDF 3.000 fitur**. Seluruhnya meraih `1.00` sebagai validasi pipeline (*proof-of-concept*), dan akan ditujukan ke `85–94%` F1 pada data asli TurnBackHoax lewat IndoBERT."*

---

## SLIDE 12 — How JagaFakta AI Is Built (System Architecture)

### 📌 Isi Teks & Gambar di Slide
- Judul: **How JagaFakta AI is built.**
- 3 Kolom Utama:
  - **Frontend UI:** `Next.js 16.2.6 · React 19 · Tailwind CSS · Recharts` *(hapus typo huruf `r` di `Rechartsr`)*
  - **Next.js Route API:** `/api/check · /api/graph · /api/chat · Security Sanitizer`
  - **Hybrid AI Core:** `Expert Rules (W6) · SAW (W7) · ConvNet (W12) · A* (W4)`
- **Gambar Kartu Kanan (`image53.png`) — 3 Lapisan Infrastruktur:**
  1. **Primary Storage:** `Supabase PostgreSQL ORM (fact_checks, app_stats)`
  2. **AI Grounding:** `Gemini 3.5 Flash-Lite → Gemini 3.8 Flash Fallback`
  3. **Cache & Channels:** `Upstash Redis Rate-Limit · Twilio/Meta WhatsApp`

### 🧠 Penjelasan Mendalam (Pahami Konsepnya)
- Ini adalah **diagram arsitektur perangkat lunak (*deployment architecture*)** lengkap dari depan ke belakang:
  - **Client Layer:** React 19 + Recharts (grafik tren) + Framer Motion (animasi VerdictCard).
  - **API Layer:** Next.js Serverless Route Handlers (`/api/check`, `/api/graph`, `/api/chat`, `/api/heatmap`, `/api/trends`, `/api/community`, `/api/leaderboard`, `/api/whatsapp/webhook`).
  - **Logic & AI Layer:** Eksekusi lokal deterministic (`expertSystem.ts`, `dssConfidence.ts`, `cnnAnalysis.ts`, `graphSearch.ts`, `security.ts`) + AI eksternal (`Gemini 3.5/3.8` dengan fallback otomatis kalau salah satu model error/rate-limit).
  - **Data & Cache Layer:** Supabase PostgreSQL menyimpan riwayat pengecekan permanen & voting komunitas; Upstash Redis bertugas untuk rate-limiting, cache SHA-256 `/api/check`, cache `heatmap` 5 menit, dan Sorted Set `lb:ranking` leaderboard mingguan.

### 🎙️ Naskah Detail
> *"Slide 12 melengkapi flowchart pipeline tadi dari sisi **arsitektur teknologi**. Lapisan antarmuka dibangun memakai **Next.js 16.2.6, React 19, Tailwind CSS, dan Recharts**. Request ditangani oleh Route API Next.js lengkap dengan Security Sanitizer, lalu diproses oleh **Hybrid AI Core** yang menggabungkan kode aturan Week 4, 6, 7, dan 12 dengan **Gemini 3.5 Flash-Lite serta fallback otomatis ke Gemini 3.8 Flash**. Untuk penyimpanan dan kecepatan, kami memakai **Supabase PostgreSQL** untuk riwayat dan voting, **Upstash Redis** untuk caching SHA-256 dan rate-limit, serta integrasi kanal **Twilio/Meta WhatsApp**."*

### ⚡ Versi Cepat (`05:05 – 05:25`)
> *"Slide 12 menunjukkan arsitektur sistem kami: Frontend **Next.js 16 + React 19**, backend API berproteksi OWASP, **Hybrid AI Core** yang terhubung ke **Gemini 3.5/3.8 fallback**, penyimpanan **Supabase PostgreSQL**, cache **Upstash Redis**, serta webhook **WhatsApp**."*

---

## SLIDE 13 — Competitive Comparison

### 📌 Isi Teks di Slide
- Judul: **Built for transparent verification, not black-box guesses.**
- Tabel 4 Kolom (*Manual Check*, *Keyword Filter*, *Generic LLM*, **JagaFakta AI**) vs 4 Baris:
  1. **Response Latency:** Hours to Days vs Milliseconds vs Seconds (Text) vs **`< 3s Hybrid Cache`**
  2. **Scoring Transparency:** Editorial Essay vs None (Binary) vs Black-Box Text vs **`SAW C1–C5 + CF%`**
  3. **Multi-Modal Forensics:** Manual Search vs Text Only vs Generic Vision vs **`1D/2D ConvNet + Gemini`**
  4. **Network & Security:** None vs Regex Only vs None vs **`28-Node A* + OWASP 6/6`**

### 🎙️ Naskah Detail
> *"Slide 13 membandingkan JagaFakta AI dengan tiga pendekatan umum. Pengecekan manual memakan waktu berjam-jam hingga berhari-hari. Filter keyword memang sangat cepat dalam milidetik, tetapi hanya bisa mengecek teks mentah tanpa konteks. Chatbot LLM generik cepat namun bersifat black-box. Hanya **JagaFakta AI** yang memadukan kecepatan di bawah 3 detik lewat cache Redis, transparansi matematis **SAW dan Certainty Factor**, forensik **1D/2D ConvNet**, sekaligus pemetaan jaringan **28-node A\*** dan proteksi **OWASP 6/6**."*

### ⚡ Versi Cepat (`05:25 – 05:40`)
> *"Di Slide 13, dibanding cek manual, filter keyword, atau LLM biasa, hanya JagaFakta AI yang memberi kecepatan `< 3 detik`, skor transparan **SAW + CF%**, forensik **1D/2D ConvNet**, dan pemetaan graf **A\***."*

---

## SLIDE 14 — Roadmap

### 📌 Isi Teks di Slide
- Judul: **The future of JagaFakta AI.** *(perbaiki typo `ROAADMAP` & `Regioal`)*
- **01 — Phase 1 · Academic & Prod Baseline:** Next.js 16 + Supabase + Redis, Expert System (W6) + SAW (W7), ConvNet 1D/2D Telemetry (W12), A* 28-Cluster Graph (W4), 6-Model ML & 11 Charts (`1.00` F1), OWASP 6/6 Sanitization Pass.
- **02 — Phase 2 · 3–6 Months:** IndoBERT Real-World Corpus, TurnBackHoax Live Sync (`85–94%` F1), Full WhatsApp Media Fact-Bot, Regional Dialect Expansion.
- **03 — Phase 3 · 6–12 Months:** National Anti-Hoax API Gateway, Multi-Newsroom Verification Portal, Provincial Trend Alert Hooks, Real-Time Video Frame Forensics.

### 🎙️ Naskah Detail
> *"Pada Slide 14 kami memetakan peta jalan pengembangan. **Phase 1** adalah seluruh sistem baseline saat ini yang sudah selesai dan terverifikasi. Pada **Phase 2 (3–6 bulan ke depan)**, kami akan melatih ulang model dengan **IndoBERT** pada korpus nyata **TurnBackHoax** dengan target realistis F1 `85–94%`, mengaktifkan RAG/Search Grounding terkini, dan memperluas bot media WhatsApp. Pada **Phase 3 (6–12 bulan)**, platform dibuka menjadi API nasional untuk ruang redaksi media dan pemantauan video frame-by-frame."*

### ⚡ Versi Cepat (`05:40 – 06:00`)
> *"Slide 14 menunjukkan roadmap kami: **Phase 1** telah tuntas sebagai baseline saat ini; **Phase 2** berfokus pada **IndoBERT** dengan data asli TurnBackHoax (`85–94%` F1) serta bot WhatsApp penuh; dan **Phase 3** menuju API anti-hoaks nasional bagi portal berita."*

---

## 💻 SKRIP LIVE DEMO — 3,5 Menit (`06:00 – 09:30`)

*Siapkan 2 tab terlebih dahulu sebelum mulai presentasi: Tab 1 = `http://localhost:3000`, Tab 2 = Google Colab / folder `ml_experiment/output/`.*

1. **[06:00 – 07:30 | 1m 30s] Demo Aplikasi Web (`http://localhost:3000`):**
   - Ketik/paste teks hoaks contoh (misal: `"SEGERA SEBARKAN!!! Menurut dokter ternama, minum air garam hangat menyembuhkan diabetes total tanpa obat, ini dirahasiakan pemerintah!!!"`).
   - Klik **Cek Fakta**. Saat kartu hasil muncul, ucapkan:
     > *"Di sini sistem langsung mengeluarkan status beserta skor **DSS SAW** (Week 7). Jika kita klik **`Lihat Pembobotan Kriteria`**, terlihat transparan kontribusi C1–C5. Di bagian **Hoax DNA** (Week 6), aturan urgensi, otoritas palsu, dan konspirasi langsung terdeteksi dengan nilai Certainty Factor-nya. Lalu di kotak ungu **ConvNet Deep Learning** (Week 12), jika kita klik **`Formula Konvolusi`**, muncul rumus perhitungan dimensi spasial `O` dan Receptive Field `RF`. Di bawahnya juga tersedia sumber rujukan dan **AI Chat Mode** untuk tanya-jawab kontekstual."*
2. **[07:30 – 08:20 | 50s] Demo Jaringan Hoaks (`/jaringan-hoaks`):**
   - Pindah ke menu **Jaringan Hoaks** → pilih dua topik lintas kategori (misal `vaksin` ke `5g`) → jalankan perbandingan jalur:
     > *"Di halaman Jaringan Hoaks, terlihat bagaimana algoritma **A\*** menemukan jalur terpendek dengan jumlah node dieksplorasi yang lebih sedikit dibanding **Dijkstra**, sekaligus menampilkan daftar topik **Super-Spreader** teratas. Fitur pendukung lain di navbar antara lain Peta Hoaks Provinsi (cache Redis 5 menit), Tren Mingguan, Leaderboard Redis Sorted Set, dan Riwayat."*
3. **[08:20 – 09:30 | 1m 10s] Demo Proses Training AI (`Google Colab / ml_experiment/output/`):**
   - Pindah ke tab Google Colab / folder grafik output:
     > *"Terakhir, ini adalah lingkungan eksperimen training 6 model kami di Google Colab / Python. Di folder `output/` tersimpan tabel `hasil_komparasi_model.csv`, grafik `03_komparasi_metrik.png`, `10_cnn_training_curve.png` yang memperlihatkan kurva konvergensi loss & akurasi selama 20 epoch, dan `11_cnn_filters_feature_maps.png` yang memvisualisasikan aktivasi nyata filter Conv1D Layer 1 dan Layer 2 beserta file bobot `best_cnn_model.pt`."*

---

## SLIDE 15 — Closing (`09:30 – 10:00` | 30 detik)

### 📌 Isi Teks di Slide
- **FROM VIRAL CLAIM TO VERIFIED TRUTH**
- **JAGAFAKTA AI**
- **EXPLAINABLE AI FACT-CHECKING FOR INDONESIA · DR. DEFFA RAHADIYAN, S.SI.**

### 🎙️ Naskah Siap Ucap
> *"Sebagai penutup pada Slide 15, JagaFakta AI membuktikan bahwa kecerdasan buatan untuk melawan hoaks di Indonesia tidak harus berhenti sebagai black box atau chatbot biasa, melainkan bisa diintegrasikan secara transparan bersama Expert System, SAW Decision Support, ConvNet Deep Learning, dan A\* Graph Search dalam satu sistem nyata.*
> *Sekian presentasi dan demo dari Group 2, terima kasih atas perhatian Bapak/Ibu dan teman-teman. Kami siap membuka sesi tanya jawab selama 7–8 menit ke depan."*
