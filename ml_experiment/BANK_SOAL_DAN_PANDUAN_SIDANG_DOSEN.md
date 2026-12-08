# Bank Soal & Panduan Persiapan Tanya Jawab Dosen — JagaFakta AI

> **Mata Kuliah:** Artificial Intelligence  
> **Dosen Pengampu:** Dr. Deffa Rahadiyan, S.Si. (President University)  
> **Tujuan Dokumen:** Mempersiapkan pemahaman mendalam dan jujur terhadap **semua hal yang terlihat di layar demo** (Web App, Slide Presentasi, Google Colab) maupun **proses training model AI & Machine Learning di balik layar**.

---

## Daftar Isi

1. [Peta Angka & Fakta Kunci (Wajib Hafal di Luar Kepala)](#1-peta-angka--fakta-kunci-wajib-hafal-di-luar-kepala)
2. [Pertanyaan dari Apa yang Terlihat Langsung di Layar Web (`localhost:3000`)](#2-pertanyaan-dari-apa-yang-terlihat-langsung-di-layar-web-localhost3000)
3. [Pertanyaan Seputar Training AI, Dataset, Preprocessing NLP & Google Colab](#3-pertanyaan-seputar-training-ai-dataset-preprocessing-nlp--google-colab)
4. [Pertanyaan Teknis per Materi Kuliah (Week 2, 4, 6, 7, 9, 10, 12 & Security)](#4-pertanyaan-teknis-per-materi-kuliah-week-2-4-6-7-9-10-12--security)
5. [Pertanyaan Evaluasi, Pembacaan 11 Grafik Output & "Pertanyaan Jebakan"](#5-pertanyaan-evaluasi-pembacaan-11-grafik-output--pertanyaan-jebakan)
6. [Pertanyaan Khusus untuk Setiap Fitur di Aplikasi (11 Fitur Lengkap)](#6-pertanyaan-khusus-untuk-setiap-fitur-di-aplikasi-11-fitur-lengkap)
7. [Checklist Siap Demo di Depan Dosen](#7-checklist-siap-demo-di-depan-dosen)

---

## 1. Peta Angka & Fakta Kunci (Wajib Hafal di Luar Kepala)

| Komponen | Angka / Konfigurasi Nyata di Kode | Lokasi File |
|:---|:---|:---|
| **Dataset Eksperimen** | **1.400 sampel** seimbang (**700 HOAKS**, **700 FAKTA**), plus 15% *hard-cases* & injeksi *noise* | `ml_experiment/dataset_generator.py` & `dataset_hoaks_indonesia.csv` |
| **Pembagian Data (Split)** | **70% Train (980)** / **15% Validation (210)** / **15% Test (210)** dengan `stratify=y` & `random_state=42` | `ml_experiment/jagafakta_ml_pipeline.py` |
| **Vektorisasi Teks** | `TfidfVectorizer(ngram_range=(1, 2), max_features=3000, min_df=2, sublinear_tf=True)` | `ml_experiment/jagafakta_ml_pipeline.py` |
| **Jumlah Model Eksperimen** | **6 Model** (Naïve Bayes, Logistic Regression, SVM Linear, Random Forest, PyTorch DNN, PyTorch CNN) | `ml_experiment/jagafakta_ml_pipeline.py` |
| **Training Hyperparameter (DNN & CNN)** | `BCELoss`, `Adam(lr=0.001)`, `batch_size=32`, `20 epochs`, simpan bobot saat `val_loss` terendah | `ml_experiment/jagafakta_ml_pipeline.py` |
| **Validasi Silang (Klasik)** | **5-Fold Stratified Cross-Validation** pada data training | `ml_experiment/jagafakta_ml_pipeline.py` |
| **LLM Web Runtime** | Gemini API: prioritas `gemini-3.5-flash-lite` → fallback `gemini-3.8-flash` (`temperature=0.1`, JSON schema) | `src/lib/gemini.ts` |
| **Expert System (Week 6)** | Forward Chaining + kombinasi Certainty Factor `CF_comb = CF1 + CF2 × (1 - CF1)` | `src/lib/expertSystem.ts` |
| **DSS Confidence (Week 7)** | SAW 5 Kriteria: `C1=0.30`, `C2=0.35`, `C3=0.15`, `C4=0.10`, `C5=0.10` (`Σ = 1.00`) | `src/lib/dssConfidence.ts` |
| **Graph Search (Week 4)** | **28 cluster topik**, 7 kategori, `Dijkstra` vs `A*` (`h=0.1` satu kategori, `h=0.8` beda kategori) | `src/lib/graphSearch.ts` & `src/app/api/graph/route.ts` |
| **CNN Web Telemetry (Week 12)** | Rumus Slide 40–44 (`O`, `Params`, `RF`) — 1D Text-CNN (`14.465` params) & 2D Visual (`128×128×3`) | `src/lib/cnnAnalysis.ts` & `CNNAnalyzer.tsx` |
| **Keamanan Input (Mod 09/11)** | Sanitasi XSS, `<script>`, `javascript:`, `on*=`, `\0`, Upstash Redis rate limit, Supabase ORM (**6/6 PASS**) | `src/lib/security.ts` & `test_security_sanitization.py` |

---

## 2. Pertanyaan dari Apa yang Terlihat Langsung di Layar Web (`localhost:3000`)

Dosen sering menunjuk elemen yang tampil di layar saat demo berjalan dan langsung bertanya: *"Ini maksudnya apa? Angka ini dari mana?"*

### Q1: "Saat kita cek berita di web, di bagian atas muncul badge `Cache` dan hasil langsung keluar dalam 1 detik. Bagaimana cara kerjanya?"
**Jawaban Tepat:**
- Di `src/app/api/check/route.ts`, input yang sudah disanitasi diubah menjadi sidik jari unik **SHA-256** lewat fungsi `hashContent()`.
- Sebelum memanggil Gemini API, backend mengecek **Upstash Redis** (`getCached(contentKey)`).
- Jika klaim yang sama persis pernah dicek sebelumnya, sistem langsung mengembalikan hasil dari cache Redis dengan flag `is_cached: true` (badge `Cache` muncul di pojok kanan banner), sehingga hemat kuota API dan latensi di bawah 1 detik.

### Q2: "Angka keyakinan `87%` ini dan bar hijau `DSS • SAW` datangnya dari mana? Apakah ini angka tebakan dari Gemini saja?"
**Jawaban Tepat (Klik tombol `Lihat Pembobotan Kriteria (Metode SAW)` di UI untuk membuktikannya):**
- Tidak hanya dari Gemini! Skor mentah dari Gemini (`C2`, bobot `35%`) hanya salah satu dari **5 kriteria metode Simple Additive Weighting (SAW)** dari Week 7 di `src/lib/dssConfidence.ts`:
  1. **C1 — Kredibilitas Sumber (`30%`)**: Dihitung dari kredibilitas sumber rujukan yang ditemukan (`deriveSourceCredibility`).
  2. **C2 — Konsistensi Konten AI (`35%`)**: Skor keyakinan semantik awal dari Gemini.
  3. **C3 — Netralitas Bahasa (`15%`)**: Dihitung secara lokal oleh `analyzeLinguisticNeutrality()` (mengecek rasio huruf kapital/ALL-CAPS, jumlah tanda seru, dan kata provokatif).
  4. **C4 — Pola Hoax DNA (`10%`)**: Kriteria *cost* yang diinversi (`100 - hoaxDNAScore`) berdasarkan hasil aturan Expert System Week 6.
  5. **C5 — Konsensus Komunitas (`10%`)**: Persentase vote setuju pengguna (untuk pengecekan pertama kali bernilai default `50%`).
- Rumusnya: $V_i = \sum (w_j \times r_{ij})$ dengan $r_{ij} = \text{rawScore} / 100$. Jadi angka `87%` punya rincian matematis yang transparan, bukan sekadar *black box*.

### Q3: "Di bawah meteran SAW ada kotak ungu bertuliskan `Analisis ConvNet Deep Learning — Week 12 CNN` lengkap dengan `Receptive Field`, `Spatial Invariance`, `Total Parameters`. Apakah website Next.js ini benar-benar menjalankan file model `.pt` PyTorch?"
**Jawaban Jujur & Akademis (SANGAT PENTING — jangan mengarang!):**
- Kita punya **dua implementasi yang saling melengkapi**:
  1. **Model CNN PyTorch yang benar-benar di-training**: Ada di `ml_experiment/jagafakta_ml_pipeline.py` (dan Google Colab) lewat kelas `FakeNewsClassifierCNN` (`Conv1d → BatchNorm → ReLU → MaxPool1d → Conv1d → MaxPool1d → Flatten → FC → Dropout → Sigmoid`) yang menghasilkan file bobot terlatih `best_cnn_model.pt` serta grafik aktivasi filter di `11_cnn_filters_feature_maps.png`.
  2. **Modul Telemetry di Web Runtime (`src/lib/cnnAnalysis.ts`)**: Karena web Next.js berjalan di lingkungan TypeScript/Node.js tanpa runtime Python PyTorch, fungsi `runCNNAnalysis()` memodelkan struktur arsitektur Week 12 secara deterministik (menghitung volume output spasial $O$, total parameter *shared weights* $14.465$ untuk 1D Text-CNN atau $8.442.369$ untuk 2D Visual `128×128×3`, serta *Receptive Field* $RF$) dan menandai pola n-gram yang terdeteksi dari teks/gambar.
- **Jika ditanya dosen *'Bagaimana kalau mau menghubungkan model `.pt` asli ke web production?'*:** Jelaskan bahwa model `best_cnn_model.pt` bisa diekspor ke format **ONNX** untuk dijalankan di Node.js via `onnxruntime-node`, atau disajikan lewat **microservice FastAPI/Python** tersendiri yang dipanggil oleh endpoint `/api/check`.

### Q4: "Kemarin saat berita terbaru diuji (misalnya kasus pengunduran diri pejabat November 2026), kenapa web sempat menandai sebagai HOAKS padahal di Google sudah ada beritanya?"
**Jawaban Kritis (Menunjukkan kamu paham mekanisme LLM di kodemu):**
- Di `src/lib/gemini.ts`, instruksi sistem memang meminta Gemini mencari fakta terkini, tetapi pada pemanggilan `genAI.getGenerativeModel({ model, systemInstruction, generationConfig })` dengan `responseMimeType: "application/json"`, **konfigurasi `tools: [{ googleSearch: {} }]` (live Google Search Grounding) tidak diaktifkan sebagai tool API aktif**.
- Akibatnya, model `gemini-3.5-flash-lite` / `gemini-3.8-flash` menjawab menggunakan **pengetahuan statis hingga batas *training cutoff* modelnya**. Peristiwa politik sangat baru yang terjadi setelah *cutoff* belum ada di memori parameter model, sehingga model menganggap klaim tersebut tidak berdasar.
- **Solusinya untuk pengembangan berikutnya:** Memisahkan tahap pencarian (memanggil API Search eksternal seperti Google Custom Search / Tavily / Serper) terlebih dahulu sebagai konteks RAG (*Retrieval-Augmented Generation*), baru menyuruh Gemini mengekstrak JSON verdict dari artikel berita terbaru tersebut.

### Q5: "Di bagian `Elemen Menyesatkan` dan `Hoax DNA`, bagaimana sistem membedakan temuan Gemini dan aturan Expert System?"
**Jawaban Tepat:**
- Di `src/app/api/check/route.ts` (Step 5A), untuk input teks:
  1. Gemini menghasilkan daftar `hoax_dna` berdasarkan pemahaman konteks semantik.
  2. Secara paralel, fungsi lokal `runHoaxDNAExpertSystem(content)` (`src/lib/expertSystem.ts`) menjalankan aturan `IF-THEN` deterministik.
  3. Keduanya **digabung (`merge`)**: hasil Gemini dipertahankan, lalu pola dari Expert System lokal yang belum ditemukan Gemini (`!existingPatterns.has(d.pattern)`) ditambahkan ke array `hoax_dna`.

### Q6: "Input saya coba isi `<script>alert(1)</script>` atau simbol aneh dari WhatsApp, apa yang terjadi di web?"
**Jawaban Tepat:**
- Di sisi browser (`InputTabs` / utilitas pembersih WA), karakter format tersembunyi WhatsApp dibersihkan.
- Di sisi server (`POST /api/check`), input pertama kali melewati `sanitizeInput()` di `src/lib/security.ts`: menghapus tag HTML/script (`<[^>]*>`), membuang skema `javascript:`, menghapus *event handler* seperti `onerror=`, dan menghapus *null bytes* (`\0`) serta karakter kontrol ASCII (`0x00–0x1F`) sebelum panjangnya dibatasi maks **3.000 karakter** dan masuk ke prompt Gemini maupun database Supabase.
- Ini sudah diuji secara otomatis pada `ml_experiment/test_security_sanitization.py` dengan hasil **6/6 skenario injeksi berhasil dinetralkan (100% PASS)**.

### Q7: "Di halaman `Jaringan Hoaks` (`/jaringan-hoaks`), apa makna garis penghubung, angka biaya (`Cost`), dan tombol perbandingan `Dijkstra` vs `A*`?"
**Jawaban Tepat:**
- Setiap **node** merepresentasikan satu kluster/topik hoaks (ada **28 kluster topik** dalam 7 kategori: Kesehatan, Politik, Ekonomi, Teknologi, Agama, Bencana, Sosial).
- Setiap **edge** punya bobot traversal (`weight`) yang berbanding terbalik dengan kekuatan kemiripan/penyebaran (`weight = 1 - strength` — makin kuat relasi hoaksnya, makin kecil biaya loncatannya).
- Saat pengguna memilih node asal & tujuan:
  - **Dijkstra** mencari jalur termurah secara *blind* ($f(n) = g(n)$) ke berbagai arah.
  - **A\*** menambahkan estimasi heuristik ($f(n) = g(n) + h(n)$), sehingga jumlah node yang perlu dieksplorasi (`nodesExplored`) lebih sedikit untuk mencapai target.

---

## 3. Pertanyaan Seputar Training AI, Dataset, Preprocessing NLP & Google Colab

Bagian ini menjawab pertanyaan khas dosen tentang: *"Gimana kalian ngelatih AI-nya?"*

### Q8: "Datanya ambil dari mana? Berapa banyak? Seimbang tidak?"
**Jawaban Tepat & Jujur:**
- Untuk eksperimen Machine Learning & Deep Learning di Google Colab / `jagafakta_ml_pipeline.py`, kami membangun dataset terstruktur `dataset_hoaks_indonesia.csv` menggunakan generator di `ml_experiment/dataset_generator.py`.
- Total data: **1.400 sampel teks berita berbahasa Indonesia**, seimbang sempurna **50:50** (**700 kelas `HOAKS` [label `1`]** dan **700 kelas `FAKTA` [label `0`]**).
- Untuk mencegah model hanya menghafal kata seru atau template kaku, generator menyuntikkan **15% *hard cases*** (hoaks yang ditulis dengan gaya bahasa formal ilmiah agar menipu filter naif, dan fakta yang ditulis dengan gaya santai/informal seperti `"Kata BPOM sih..."`), serta **injeksi *noise* kalimat** (`FYI:`, lowercase acak, tanda baca).

### Q9: "Kenapa data dibagi `70% / 15% / 15%`, dan kenapa di kode `train_test_split` kedua angkanya `0.176`?"
**Jawaban Tepat (Detail yang sering ditanya dosen saat baca kode!):**
- Pembagian dilakukan dua tahap dengan `stratify=y` (agar rasio HOAKS:FAKTA tetap 50:50 di setiap pecahan) dan `random_state=42` (agar eksperimen *reproducible*):
  1. Tahap 1: Memisah **15% (`210` sampel)** sebagai **Test Set** murni yang tidak boleh disentuh saat training/tuning (`test_size=0.15`), menyisakan **85% (`1.190` sampel)** di `X_train_val`.
  2. Tahap 2: Agar **Validation Set** bernilai **15% dari total keseluruhan (`210` sampel)**, maka proporsinya terhadap `85%` sisa adalah $0.15 / 0.85 \approx 0.17647 \rightarrow 0.176$.
  3. Hasil akhirnya: **Train = 980 sampel (70%)**, **Validation = 210 sampel (15%)**, **Test = 210 sampel (15%)**.
- **Fungsi Validation Set:** Untuk memilih checkpoint bobot terbaik (*early stopping / best checkpoint* berdasarkan `best_val_loss`) pada DNN & CNN serta mengecek overfitting, sementara **Test Set** murni dipakai untuk evaluasi akhir di Step 5.

### Q10: "Apa saja langkah *NLP Preprocessing* di `preprocess_text()` dan kenapa urutannya seperti itu?"
**Jawaban Tepat:**
1. **Case Folding**: Mengubah semua huruf ke huruf kecil (`text.lower()`).
2. **Noise Cleaning**: Menghapus URL (`https?://...`) dan mention/hashtag (`@user`, `#tag`).
3. **Punctuation Feature Engineering**: Sebelum tanda seru dihapus, jika `count("!") >= 3` ditambahkan token sintetik `seru_berulang`, dan jika `>= 5` ditambahkan `sangat_mendesak`. Ini mempertahankan sinyal gaya penulisan clickbait/hoaks agar tetap terbaca TF-IDF.
4. **Penghapusan Angka & Tanda Baca**, lalu normalisasi spasi.
5. **Stopword Removal dengan Pengecualian Negasi**: Kata umum seperti *"yang, di, dan, ke, dari"* dibuang berdasarkan `STOPWORDS_ID`, **TETAPI kata negasi (`tidak, bukan, jangan, tanpa, belum`) sengaja dipertahankan** (`or t in negasi`), karena membuang kata `"tidak"` akan membalikkan makna fakta menjadi kebalikannya.
6. **Stemming Bahasa Indonesia (`PySastrawi`)**: Mengubah kata berimbuhan menjadi kata dasar (misalnya *"menyebarkan, disebarkan, tersebar"* → *"sebar"*) agar dimensi fitur tidak membengkak dan sinonim morfologis disatukan.

### Q11: "Apa itu TF-IDF dan arti parameter `ngram_range=(1, 2), max_features=3000, min_df=2, sublinear_tf=True`?"
**Jawaban Tepat:**
- **TF-IDF (*Term Frequency–Inverse Document Frequency*)** mengubah teks menjadi vektor angka berbobot: kata yang sering muncul di satu dokumen tetapi jarang di seluruh korpus mendapat bobot tinggi, sedangkan kata yang muncul di hampir semua dokumen diberi bobot kecil.
- Arti parameternya:
  - `ngram_range=(1, 2)`: Mengambil kata tunggal (**unigram**, misal `"vaksin"`) sekaligus pasangan 2 kata berurutan (**bigram**, misal `"sebarkan sebelum"`, `"uji klinis"`) untuk menangkap frasa kontekstual.
  - `max_features=3000`: Membatasi dimensi vektor menjadi maksimal **3.000 fitur** paling informatif (sesuai `input_dim = 3000` pada DNN & CNN).
  - `min_df=2`: Membuang kata yang hanya muncul 1 kali di seluruh data latih (mencegah *noise/typo*).
  - `sublinear_tf=True`: Memakai $1 + \log(\text{TF})$ daripada TF mentah agar kemunculan berulang satu kata dalam satu berita panjang tidak mendominasi bobot.
- **Aturan Emas Anti-Data Leakage:** `vectorizer.fit_transform(X_train)` HANYA di-fit pada **data training (`X_train`)**, lalu data validasi dan test hanya dipanggil dengan `.transform()`, sehingga statistik IDF data test tidak membocor ke proses training.

### Q12: "Bagaimana proses training DNN dan CNN di PyTorch dilakukan? Apa fungsi Loss dan Optimizer-nya?"
**Jawaban Tepat:**
- Kedua model dilatih pada matriks TF-IDF ukuran `3000` dengan `DataLoader(batch_size=32, shuffle=True)` selama **`20 epochs`**.
- **Loss Function**: `nn.BCELoss()` (*Binary Cross-Entropy Loss*) karena output terakhir memakai aktivasi `Sigmoid()` bernilai probabilitas $[0, 1]$ untuk klasifikasi biner (0 = FAKTA, 1 = HOAKS).
- **Optimizer**: `optim.Adam(model.parameters(), lr=0.001)` yang menyesuaikan *learning rate* adaptif per parameter menggunakan momentum orde pertama dan kedua.
- **Checkpointing**: Pada setiap epoch, setelah fase training (`model.train()`), model masuk fase evaluasi (`model.eval()` dengan `torch.no_grad()`) menghitung `val_loss`. Jika `val_loss < best_val_loss`, bobot disalin (`best_state`). Di akhir 20 epoch, bobot terbaik tersebut di-load kembali dan disimpan ke `output/best_dnn_model.pt` dan `output/best_cnn_model.pt`.

---

## 4. Pertanyaan Teknis per Materi Kuliah (Week 2, 4, 6, 7, 9, 10, 12 & Security)

### Q13: "Week 2 — Di mana konsep *Intelligent Agent* dan *PEAS* di sistem ini?"
**Jawaban Tepat:**
- JagaFakta AI adalah **Learning & Hybrid Agent**:
  - **P (Performance Measure):** Akurasi & F1-score klasifikasi, tingkat kepercayaan SAW terkalibrasi, serta latensi respon `< 3 detik`.
  - **E (Environment):** Ekosistem informasi digital Indonesia (klaim WhatsApp, teks berita, gambar/meme, tautan video) yang dinamis & sebagian teramati (*partially observable*).
  - **A (Actuators):** Kartu `VerdictCard`, rincian SAW & Hoax DNA, peta `Jaringan Hoaks`, balasan `ChatMode`, dan webhook WhatsApp.
  - **S (Sensors):** Endpoint API `/api/check` yang menerima teks/gambar/video dan data pencarian sumber berita.

### Q14: "Week 4 — Jelaskan perbedaan `Dijkstra` dan `A*` di `graphSearch.ts`, serta kapan heuristik `h(n)` disebut *Admissible*?"
**Jawaban Tepat:**
- **Dijkstra** menghitung prioritas eksplorasi berdasarkan $f(n) = g(n)$ saja (biaya kumulatif riil dari start), sehingga menjelajah seragam ke segala arah (*blind uniform-cost search*).
- **A\*** menghitung $f(n) = g(n) + h(n)$, di mana $h(n)$ adalah estimasi sisa jarak ke tujuan.
- Di `src/lib/graphSearch.ts`:
  - `h(n) = 0.1` jika node dan target berada di **kategori yang sama**.
  - `h(n) = 0.8` jika **berbeda kategori**.
- **Syarat Admissible:** Heuristik $h(n)$ tidak boleh melebih-lebihkan biaya riil sebenarnya ke goal ($h(n) \le h^*(n)$).
- **Catatan Kritis (Jika Dosen Menguji Detail Matematika!):** Di `/api/graph/route.ts`, bobot edge adalah `1 - strength`. Selama jarak riil terpendek lintas kategori bernilai $\ge 0.8$ (misal butuh minimal 2–3 lompatan dengan bobot per lompatan $\ge 0.3$), $h=0.8$ bersifat *admissible*. Namun jika ada satu edge lintas kategori yang *strength*-nya sangat tinggi (misal `strength = 0.9` sehingga `weight = 0.1 < 0.8`), maka secara matematis ketat `h = 0.8` bisa *overestimate* untuk edge tunggal tersebut — memperbaikinya bisa dengan menetapkan `h(n)` berbasis jarak *minimum edge weight* $\times$ minimum hop (misal `0.05` dan `0.1`). Mengakui nuansa ini menunjukkan pemahaman A* yang sangat matang!
- **Super-Spreader (`detectSuperSpreaders`):** Dihitung dari **60% Degree Centrality** (banyaknya koneksi langsung) + **40% Betweenness Centrality** (seberapa sering node menjadi jembatan di jalur terpendek Dijkstra antar pasangan sampel node).

### Q15: "Week 6 — Kenapa Expert System pakai *Forward Chaining*, bukan *Backward Chaining*? Bagaimana hitung `CF_combined`?"
**Jawaban Tepat:**
- **Forward Chaining (*data-driven*)** cocok karena input awal sudah tersedia (yaitu teks klaim pengguna di *Working Memory*), lalu mesin inferensi mencocokkannya ke kondisi `IF` pada `KNOWLEDGE_BASE` untuk menyimpulkan pola `HoaxDNA` mana saja yang terpicu (*conclusion*). *Backward Chaining* (*goal-driven*) lebih cocok jika kita punya satu hipotesis tunggal yang ingin dibuktikan dengan menanyakan pertanyaan balik ke user satu per satu.
- **Rumus Kombinasi CF (`src/lib/expertSystem.ts` line 19 & ~180):**
  Jika ada dua aturan mendukung pola yang sama (misal `R1_URGENCY_STRONG` dengan `CF1 = 0.90` dan `R2_URGENCY_MODERATE` dengan `CF2 = 0.75`):
  $$\text{CF}_{\text{combined}} = 0.90 + 0.75 \times (1 - 0.90) = 0.90 + 0.075 = 0.975 \text{ (97.5\%)}$$
  Sifatnya monoton: bukti tambahan selalu menaikkan keyakinan tanpa pernah melewati batas `1.0` (`100%`).

### Q16: "Week 9 & 10 — Apa perbedaan keempat model klasik (`Naïve Bayes`, `Logistic Regression`, `SVM`, `Random Forest`)?"
**Jawaban Tepat:**
1. **Multinomial Naïve Bayes (`alpha=1.0`)**: Model probabilistik berdasar Teorema Bayes dengan asumsi tiap kata saling independen (*conditional independence*). `alpha=1.0` adalah *Laplace Smoothing* agar kata yang belum muncul tidak membuat perkalian probabilitas menjadi `0`. Sangat cepat untuk baseline NLP.
2. **Logistic Regression (`C=1.0`)**: Model diskriminatif linear yang memetakan kombinasi bobot kata ke probabilitas `[0, 1]` lewat fungsi **Sigmoid**, dilatih meminimalkan *Log-Loss*. `C=1.0` mengontrol kekuatan regularisasi L2 agar tidak overfitting.
3. **SVM — Linear Kernel (`LinearSVC`)**: Mencari *hyperplane* pemisah terbaik dengan **margin terbesar** antara vektor TF-IDF HOAKS dan FAKTA. Di kode kita membungkusnya dengan **`CalibratedClassifierCV`** (*Platt Scaling*) karena `LinearSVC` hanya mengeluarkan skor jarak (`decision_function`), sedangkan kita butuh `predict_proba` untuk menghitung **ROC-AUC** dan **Precision-Recall Curve**!
4. **Random Forest (`n_estimators=100`)**: Metode *Ensemble Bagging* dari 100 *Decision Tree* yang masing-masing dilatih pada subset sampel & fitur acak, lalu memprediksi lewat voting mayoritas — kuat menangkap interaksi non-linear antar kata.

### Q17: "Week 10 DNN — Kenapa arsitektur `FakeNewsClassifierDNN` memakai `BatchNorm1d` dan `Dropout(0.3 / 0.2)`?"
**Jawaban Tepat:**
- Arsitektur MLP di kode: `Input(3000) → Linear(128) → BatchNorm1d → ReLU → Dropout(0.3) → Linear(64) → BatchNorm1d → ReLU → Dropout(0.2) → Linear(1) → Sigmoid`.
- **`BatchNorm1d`**: Menormalkan distribusi aktivasi tiap mini-batch (`mean≈0, std≈1`), membuat training lebih stabil dan konvergen lebih cepat.
- **`ReLU`**: Mencegah masalah *vanishing gradient* yang sering terjadi jika hidden layer memakai Sigmoid.
- **`Dropout(0.3)` dan `Dropout(0.2)`**: Secara acak mematikan 30% dan 20% neuron saat training (`model.train()`) agar model tidak bergantung berlebihan pada satu kombinasi fitur saja (mengurangi overfitting). Saat `model.eval()`, Dropout otomatis dimatikan.

### Q18: "Week 12 CNN — Bagaimana `Conv1D` bisa dipakai untuk data teks TF-IDF, dan jelaskan perhitungan dimensi tensornya!"
**Jawaban Tepat (Materi Andalan Dosen!):**
- Input matriks TF-IDF berdimensi `(Batch, 3000)` di-`unsqueeze(1)` menjadi tensor 3D sekuensial `(Batch, 1 channel, 3000 panjang)`.
- **Layer Conv1D 1 (`out_channels=32, kernel_size=5, stride=1, padding=2`)**:
  - Pakai rumus **Slide 40**: $O = \lfloor \frac{W - F + 2P}{S} \rfloor + 1 = \lfloor \frac{3000 - 5 + 2(2)}{1} \rfloor + 1 = 3000$.
  - Output setelah Conv1: `(Batch, 32, 3000)`.
- **MaxPool1D 1 (`kernel_size=2, stride=2`)**:
  - Mereduksi dimensi panjang sebesar **50%** tanpa menambah parameter terpelajari → `(Batch, 32, 1500)`. Memberikan *spatial/local invariance*.
- **Layer Conv1D 2 (`out_channels=64, kernel_size=3, stride=1, padding=1`)**:
  - $O = \lfloor \frac{1500 - 3 + 2(1)}{1} \rfloor + 1 = 1500$ → `(Batch, 64, 1500)`.
- **MaxPool1D 2 (`kernel_size=2, stride=2`)**:
  - Reduksi 50% kedua → `(Batch, 64, 750)`.
- **Flatten + Fully Connected (Slide 53–55)**:
  - Meratakan tensor 2D feature map per sampel menjadi vektor 1D: $64 \times 750 = \mathbf{48.000}$ fitur → masuk ke `Linear(48000, 64)` → `ReLU` → `Dropout(0.3)` → `Linear(64, 1)` → `Sigmoid`.
- **Catatan Kritis Jika Dosen Bertanya *'Bukankah urutan indeks di TF-IDF itu alfabetis fitur, bukan urutan kata dalam kalimat?'*:**
  - **BENAR!** Jawab dengan jujur dan cerdas: *"Betul Pak/Bu. Pada pipeline Colab `FakeNewsClassifierCNN`, `Conv1d` bekerja di atas vektor frekuensi TF-IDF berdimensi 3.000 sebagai adaptasi ringan untuk mendemonstrasikan mekanisme Conv1D, MaxPool, dan Feature Map di Google Colab tanpa men-download embedding besar. Sedangkan secara teori NLP murni (yang kami jabarkan di `src/lib/cnnAnalysis.ts` pada 1D Text-CNN), seharusnya setiap token kalimat di-embed ke matriks `SeqLen × EmbeddingDim` sehingga kernel konvolusi benar-benar meluncur di atas urutan kata (*sliding n-gram window*)."* Jawaban ini dijamin disukai dosen karena jujur tentang batasan TF-IDF vs *word embedding*!

---

## 5. Pertanyaan Evaluasi, Pembacaan 11 Grafik Output & "Pertanyaan Jebakan"

### Q19 (JEBAKAN #1): "Kenapa di `hasil_komparasi_model.csv` keenam model kalian nilainya `1.00` semua (Accuracy, Precision, Recall, F1, ROC-AUC = 1.000)? Apakah terjadi *data leakage* atau modelnya menghafal?"
**Jawaban Jujur & Ilmiah:**
- Tidak terjadi *data leakage* pada split/TF-IDF (`fit_transform` sudah terisolasi di `X_train` dan ada 5-Fold Cross-Validation), **melainkan karena sifat dataset-nya**.
- Meskipun `dataset_generator.py` sudah menyisipkan 15% *hard cases* dan *noise*, 1.400 sampel tetap dihasilkan dari kumpulan template dan daftar topik terbatas (`TOPIK_HOAKS_VARIATIF` vs `TOPIK_FAKTA_VARIATIF`), sehingga secara leksikal di ruang TF-IDF unigram+bigram kelas HOAKS dan FAKTA masih terpisah dengan tegas (*linearly separable*).
- Karena itulah di laporan & presentasi kami menegaskan bahwa skor `1.00` adalah **validasi kelayakan pipeline (*proof-of-concept*)**, sedangkan pada data nyata dari media sosial/TurnBackHoax yang penuh sarkasme dan topik sama antara hoaks vs fakta, ekspektasi realistisnya adalah **F1-score 85–94%** menggunakan model transformer seperti **IndoBERT**.

### Q20 (JEBAKAN #2 — Dari Pengujian Colab Langsung!): "Kalau semua model 100% di data test, kenapa pas kalian uji kalimat `'Gibran Mengundurkan diri dari wakil president'` di Colab, Naïve Bayes memprediksi FAKTA 50%, Logistic Regression HOAKS 51.96%, SVM HOAKS 53.44%, dan DNN FAKTA 11.83%?"
**Jawaban Brilian (Bukti Kamu Benar-Benar Menguji & Paham AI):**
- Setelah di-preprocessing, kalimat 6 kata itu hanya menyisakan 5 kata: `"gibran undur diri wakil president"`.
- Kata `"gibran"` dan `"president"` (ejaan Inggris) **tidak pernah muncul di 3.000 kosakata TF-IDF hasil training (`Out-Of-Vocabulary / OOV`)**, sehingga vektor TF-IDF-nya hampir nol semua!
- Ketika vektor input hampir seluruhnya `0`, model linear/probabilistik hanya menyisakan nilai **bias / prior kelas (`~0.50` / 50%)**, dan lapisan `BatchNorm` / bobot `DNN` bereaksi berdasarkan distribusi bias vektor kosong tersebut!
- Ini membuktikan secara langsung keterbatasan pendekatan berbasis kosakata statistik (*Bag-of-Words/TF-IDF*) terhadap kata baru/OOV — dan alasan kuat mengapa aplikasi produksi JagaFakta AI memadukannya dengan **LLM Gemini + pengetahuan semantik kontekstual**.

### Q21: "Dalam kasus deteksi hoaks, antara *Precision* dan *Recall* (atau *False Positive* vs *False Negative*), mana yang lebih berbahaya?"
**Jawaban Tepat:**
- Pada kelas positif `HOAKS (1)`:
  - **False Negative (FN)**: Berita yang sebenarnya **HOAKS** tetapi diprediksi **FAKTA**. Ini **paling berbahaya secara sosial**, karena masyarakat akan percaya dan ikut menyebarkan berita palsu (misal hoaks kesehatan/obat berbahaya atau kerusuhan). Untuk meminimalkannya, kita ingin **Recall tinggi**.
  - **False Positive (FP)**: Berita yang sebenarnya **FAKTA** tetapi dituduh **HOAKS**. Ini menurunkan kepercayaan publik (*false alarm* / sensor berlebih). Untuk meminimalkannya, kita ingin **Precision tinggi**.
- Karena itu keduanya dirangkum bersama dalam **F1-Score** (rata-rata harmonik Precision dan Recall) dan dievaluasi di berbagai ambang batas (*threshold*) via **ROC-AUC** & **Precision-Recall Curve** (`05_roc_curves.png` & `09_pr_curves.png`).

### Q22: "Jelaskan cara membaca grafik `10_cnn_training_curve.png` dan `11_cnn_filters_feature_maps.png`!"
**Jawaban Tepat:**
- **`10_cnn_training_curve.png`**: Menampilkan dua grafik: *Loss per Epoch* (kiri) dan *Accuracy per Epoch* (kanan) untuk garis *Train* vs *Validation* selama 20 epoch. Yang ideal: kedua kurva loss turun beriringan lalu melandai datar (*konvergen*), tanpa kurva validation tiba-tiba naik tajam sementara kurva train terus turun (ciri overfitting).
- **`11_cnn_filters_feature_maps.png`**: Menampilkan aktivasi nyata **4 filter Conv1D Layer 1** (baris atas, warna ungu) dan **4 filter Conv1D Layer 2** (baris bawah, warna biru) pada satu contoh sampel data validasi (fungsi `extract_feature_maps()`). Puncak (*spike*) menunjukkan posisi fitur tempat filter konvolusi aktif mendeteksi pola bobot TF-IDF tertentu.

### Q23: "Bagaimana strategi kalian mengembangkan project ini jika dilanjutkan ke skala produksi nasional atau TA/Skripsi?"
**Jawaban Tepat:**
1. Mengganti dataset sintetis dengan korpus asli **TurnBackHoax / Mafindo** ribuan artikel nyata.
2. Fine-tuning **IndoBERT** (*Transformer* Bahasa Indonesia) untuk menggantikan TF-IDF klasik agar kebal terhadap kata *Out-Of-Vocabulary* dan bahasa gaul/daerah.
3. Mengaktifkan **RAG + Search Grounding API** secara eksplisit sebelum prompt Gemini agar berita *real-time* (hari ini/kemarin) selalu terverifikasi sumber berita kredibel terbaru.
4. Menyajikan model PyTorch (`best_cnn_model.pt` / IndoBERT) lewat **ONNX Runtime** atau **FastAPI microservice** sehingga bobot neural network terlatih langsung memproses request web `/api/check`.

---

## 6. Pertanyaan Khusus untuk Setiap Fitur di Aplikasi (11 Fitur Lengkap)

Selain menanyakan cara training AI, dosen biasanya mengklik **setiap menu dan tombol di website** lalu bertanya bagaimana fitur tersebut bekerja di balik layar. Berikut daftar pertanyaan & jawaban untuk **seluruh 11 fitur** di JagaFakta AI:

### Fitur 1: Verifikasi Multi-Modal Utama (`/` & `POST /api/check`)
- **Apa yang terlihat dosen:** 3 tab input (**Teks** max `3.000` karakter, **Gambar** drag-and-drop `UploadZone`, **Video** URL atau file), pemilih bahasa (`LanguageSelector`), contoh kasus cepat (`ExampleCases`), `VerdictCard` (`HOAKS` / `FAKTA` / `KONTEKS_HILANG` / `TIDAK_DAPAT_DIVERIFIKASI`), daftar sumber berita (`SourceCard`), dan tombol bagikan gambar (`ShareButton` via `html2canvas`).
- **Pertanyaan Dosen:** *"Bagaimana alur backend saat saya klik 'Cek Fakta' dari awal sampai muncul `VerdictCard`, dan berapa batas waktunya?"*
  - **Jawaban:** Request masuk ke `POST /api/check` (`src/app/api/check/route.ts`) melalui 6 tahap:
    1. **Rate Limit Per-IP** via Upstash Redis (menghindari spam, HTTP `429` jika melebihi batas).
    2. **Sanitasi Input (`sanitizeInput`)** & validasi panjang/MIME (`≤ 3.000` karakter untuk teks).
    3. **Cek Cache Redis** memakai hash **SHA-256 (`hashContent`)** — jika sudah pernah dicek, hasil langsung dikembalikan (`is_cached: true`).
    4. **Timeout-Guarded Gemini Call**: `30 detik` untuk teks/gambar dan `60 detik` untuk video lewat `AbortController`, menggunakan fallback `gemini-3.5-flash-lite` → `gemini-3.8-flash`.
    5. **Hybrid AI Synthesis**: Menggabungkan **Expert System Week 6 (`runHoaxDNAExpertSystem`)** + **SAW DSS Week 7 (`calculateDSSConfidenceScore`)** + **CNN Week 12 (`runCNNAnalysis`)**.
    6. **Simpan ke Supabase** (`fact_checks` + update `app_stats`) dan simpan hasil ke Redis cache.

### Fitur 2: Transparansi Confidence Score — SAW DSS (`ConfidenceMeter.tsx` & `src/lib/dssConfidence.ts`)
- **Apa yang terlihat dosen:** Progress bar skor keyakinan (`0%–100%`), badge `DSS • SAW`, dan drawer `Lihat Pembobotan Kriteria (Metode SAW)`.
- **Pertanyaan Dosen:** *"Kenapa tidak langsung tampilkan angka keyakinan dari Gemini saja? Bagaimana jika sumber beritanya kosong?"*
  - **Jawaban:** Skor LLM tunggal sering *overconfident*. Metode **SAW (Week 7)** menyeimbangkan `C2` (keyakinan Gemini `35%`) dengan **kredibilitas sumber nyata `C1` (`30%`)**, **netralitas bahasa lokal `C3` (`15%`)**, **inversi Hoax DNA `C4` (`10%`)**, dan **suara komunitas `C5` (`10%`)**. Jika tidak ada sumber kredibel yang mendukung, skor `C1` turun drastis sehingga angka keyakinan akhir ikut terkoreksi secara objektif.

### Fitur 3: Deteksi Hoax DNA — Expert System (`HoaxDNA.tsx` & `src/lib/expertSystem.ts`)
- **Apa yang terlihat dosen:** Tag pola manipulasi berwarna (seperti `URGENCY`, `AUTHORITY_FAKE`, `CONSPIRACY`, `EMOTIONAL_MANIPULATION`) lengkap dengan persentase `CF` dan penjelasannya.
- **Pertanyaan Dosen:** *"Jika teks mengandung kalimat mendesak DAN dua tanda seru sekaligus mencantumkan 'forward ke semua', apakah CF-nya dijumlahkan melebihi 100%?"*
  - **Jawaban:** Tidak! Aturan di `KNOWLEDGE_BASE` memakai **Certainty Factor Combination Rule**: $\text{CF}_{\text{comb}} = \text{CF}_1 + \text{CF}_2 \times (1 - \text{CF}_1)$, sehingga dua bukti `0.90` dan `0.75` bergabung menjadi `0.975` (`97.5%`), mendekati `100%` secara asimtotik tanpa pernah lewat dari `1.0`.

### Fitur 4: Panel Deep Learning ConvNet (`CNNAnalyzer.tsx` & `src/lib/cnnAnalysis.ts`)
- **Apa yang terlihat dosen:** Card ungu `Week 12 — CNN`, metrik *Receptive Field*, *Spatial Invariance*, *Total Parameters*, serta tombol `Formula Konvolusi` dan daftar layer.
- **Pertanyaan Dosen:** *"Apa bedanya hasil panel CNN saat saya input TEKS dibanding saat saya upload GAMBAR meme?"*
  - **Jawaban:**
    - Jika input **Teks/Video**, panel memodelkan **Conv1D (Text-CNN n-gram)** (`Seq×64 → Conv1D(K=64, F=3, S=1, P=1) → Max-Over-Time Pooling → FC`, total `14.465` parameter, `RF = 5`) untuk memindai frasa provokatif berurutan (3-gram) terlepas dari posisinya di kalimat (*spatial invariance*).
    - Jika input **Gambar**, panel memodelkan **Conv2D Visual Forensics** (`128×128×3 RGB → Conv2D(32, 5×5) → MaxPool(2×2) → Conv2D(64, 3×3) → MaxPool(2×2) → Flatten(65.536) → FC`, `RF = 9`) untuk mendeteksi diskontinuitas tepi teks tempelan dan gradien kompresi JPEG.
    - *(Serta tetap jujur bahwa di Next.js runtime ini berupa pemodelan arsitektur & deteksi fitur deterministik, sementara training bobot `.pt` asli dijalankan di pipeline PyTorch/Colab).*

### Fitur 5: AI Chat Assistant Mode (`ChatMode.tsx` & `POST /api/chat`)
- **Apa yang terlihat dosen:** Kolom tanya jawab interaktif di bawah hasil verifikasi yang mengetik jawaban secara *streaming*.
- **Pertanyaan Dosen:** *"Bagaimana AI Chat tahu konteks berita yang baru saja kita cek? Kenapa responnya terasa lebih luwes daripada halaman cek utama?"*
  - **Jawaban:** Saat user mengirim pertanyaan di `ChatMode`, frontend mengirimkan riwayat chat **plus objek `context` (`FactCheckResult`)** yang baru saja dihasilkan ke `/api/chat`. Backend menyuntikkan `judul`, `verdict`, `confidence_score`, `penjelasan`, dan `keywords` ke `systemInstruction`. Di `/api/chat`, `temperature` diset `0.7` (lebih komunikatif & edukatif daripada `0.1` pada json parser `/api/check`) dan riwayat disanitasi agar selalu dimulai dari pesan `'user'` (`firstUserIdx`) sesuai syarat Gemini API.

### Fitur 6: Peta Persebaran Hoaks Indonesia (`/peta-hoaks` & `GET /api/heatmap`)
- **Apa yang terlihat dosen:** Peta interaktif Indonesia (`IndonesiaMap.tsx`) dengan titik/warna intensitas per provinsi.
- **Pertanyaan Dosen:** *"Data provinsi pada peta ini diambil dari mana? Apakah pengguna memasukkan alamat lokasi saat cek hoaks?"*
  - **Jawaban:** Pengguna tidak perlu memasukkan GPS/lokasi. Di `src/app/api/heatmap/route.ts`, backend mengambil hingga `500` riwayat `fact_checks` dari **30 hari terakhir** di Supabase, lalu memetakan kata kunci/judul/penjelasan ke masing-masing provinsi (atau kategori `nasional`) menggunakan `mapKeywordsToProvince()` di `src/lib/provinces.ts`. Hasil agregasinya disimpan ke cache **Upstash Redis (`heatmap:data`) selama 5 menit (TTL 300 detik)** agar halaman peta tetap cepat saat banyak pengunjung.

### Fitur 7: Tren Mingguan & Kalender Hoaks (`/tren` & `GET /api/trends`)
- **Apa yang terlihat dosen:** Grafik tren 12 minggu, daftar kata kunci viral + persentase kenaikan/penurunan (`delta %`), prediksi AI mingguan, dan kalender musiman hoaks (Januari–Desember).
- **Pertanyaan Dosen:** *"Bagaimana AI membuat prediksi tren di halaman ini, dan bagaimana jika database Supabase masih baru/kosong?"*
  - **Jawaban:** Endpoint `/api/trends` menggabungkan data `fact_checks` Supabase dengan data pola musiman (`SEED_WEEKLY`, `SEED_TRENDING`, `SEED_CALENDAR` — misal lonjakan hoaks saat Ramadhan, Lebaran, dan Pilkada). Daftar topik teratas kemudian dikirim ke `gemini-3.5-flash-lite` (`generateAIPrediction`) untuk merangkum narasi prediksi tren misinformasi minggu berjalan.

### Fitur 8: Jaringan Hoaks — Graph Search (`/jaringan-hoaks` & `GET /api/graph`)
- **Apa yang terlihat dosen:** Visualisasi graf 28 node topik hoaks lintas 7 kategori (`kesehatan, politik, ekonomi, teknologi, agama, bencana, sosial`), pemilih node awal–tujuan, hasil perbandingan `Dijkstra` vs `A*`, dan daftar Top *Super-Spreader*.
- **Pertanyaan Dosen:** *"Apa kegunaan nyata fitur ini bagi masyarakat atau peneliti? Dan bagaimana sistem menentukan node mana yang disebut Super-Spreader?"*
  - **Jawaban:** Untuk melacak bagaimana satu narasi hoaks (misalnya *vaksin*) menyebar atau beririsan ke kluster lain (misal *5G* atau *konspirasi*). `detectSuperSpreaders()` menghitung **Spread Score = 60% Degree Centrality + 40% Betweenness Centrality** (seberapa sering suatu topik menjadi jembatan pada jalur terpendek Dijkstra). Jika satu kluster super-spreader berhasil dibantah lebih awal, rantai penyebaran lintas kategori dapat diputus.

### Fitur 9: Komunitas & Voting Konsensus (`/komunitas`, `CommunityVoting.tsx` & `/api/community`)
- **Apa yang terlihat dosen:** Tombol Setuju/Tidak Setuju pada hasil verifikasi AI, daftar laporan hoaks dari warga, kontributor teraktif, serta meteran akurasi AI versi komunitas.
- **Pertanyaan Dosen:** *"Apakah vote dari warga di halaman ini berpengaruh ke sistem AI? Bagaimana jika database belum terisi vote?"*
  - **Jawaban:** Ya! Secara konsep DSS (Week 7), rasio persetujuan komunitas adalah kriteria **`C5` (Konsensus Komunitas, bobot `10%`)** di perhitungan SAW (`dssConfidence.ts`). Saat pengecekan baru (0 vote), `C5` diset default `50%`. Untuk tampilan halaman `/komunitas`, `/api/community` membaca tabel `community_votes` & `community_reports` di Supabase, dan menampilkan fallback demo (`92%` akurasi dari `12.450` vote) jika tabel masih kosong.

### Fitur 10: Leaderboard Gamifikasi, Riwayat & Audio (`/leaderboard`, `/history`, `SoundToggle`)
- **Apa yang terlihat dosen:** Peringkat pengguna berdasarkan jumlah pengecekan & *streak* harian, notifikasi *badge* (`BadgeNotification`), halaman `/history` dengan pencarian + filter verdict + `StatsBar`, serta tombol efek suara (`SoundToggle` / `audio.ts`).
- **Pertanyaan Dosen:** *"Struktur data Redis apa yang dipakai untuk Leaderboard agar perankingannya cepat?"*
  - **Jawaban:** Menggunakan **Upstash Redis Sorted Set (`lb:ranking`)** di `src/app/api/leaderboard/route.ts` dengan `score = totalChecks` untuk mengambil top 50 (`zrange ... rev: true`) dalam kompleksitas logaritmik $O(\log N + K)$, serta **Redis Hash (`lb:user:{anonymousId}`)** ber-TTL **7 hari** (`7 × 24 × 60 × 60` detik) sehingga leaderboard otomatis bergulir mingguan (*weekly rolling*). Sedangkan `/history` melakukan pagination (`20` item per halaman) dengan *debounced search* (`300ms`) ke Supabase.

### Fitur 11: WhatsApp Bot & Browser Extension (`/whatsapp`, `/api/whatsapp/webhook`, `/extension`)
- **Apa yang terlihat dosen:** Halaman integrasi WhatsApp Bot dan halaman promo Browser Extension.
- **Pertanyaan Dosen (SIAPKAN JAWABAN JUJUR!):** *"Apakah WhatsApp Bot dan Chrome Extension-nya sudah bisa langsung dipakai sekarang?"*
  - **Jawaban Jujur & Tepat:**
    - **WhatsApp Webhook (`/api/whatsapp/webhook/route.ts`)**: Backend endpoint-nya **sudah siap di kode** — mendukung verifikasi webhook `GET` Meta WABA (`hub.verify_token`) maupun payload `POST` Twilio WhatsApp, langsung memanggil `analyzeContent("text", ...)` dan memformat balasan ringkas Bahasa Indonesia. Fitur balas otomatis aktif seketika jika kredensial `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, dan `TWILIO_WHATSAPP_NUMBER` diisi di `.env`.
    - **Browser Extension (`/extension/page.tsx`)**: Saat ini halaman `/extension` adalah **prototype/showcase UI rancangan fitur** (menjelaskan konsep klik kanan *Cek dengan JagaFakta* dan badge kredibilitas URL), belum berupa paket `.zip` ekstensi Chrome yang siap di-*load unpacked* — ini menjadi bagian dari roadmap pengembangan tahap berikutnya bersama IndoBERT.

---

## 7. Checklist Siap Demo di Depan Dosen

1. **Buka 3 Tab Browser Sebelum Dosen Duduk:**
   - **Tab 1:** `http://localhost:3000` (Aplikasi Web JagaFakta AI — pastikan `npm run dev` aktif dan `.env` terisi API key yang valid).
   - **Tab 2:** [JAGAFAKTA_AI_Animated_Pitch.html](file:///c:/Users/Public/jagafakta-main/jagafakta-main/ml_experiment/JAGAFAKTA_AI_Animated_Pitch.html) (tekan `F` untuk *Fullscreen*, `←`/`→` untuk pindah slide, `N` untuk membuka contekan *Speaker Notes*).
   - **Tab 3:** Notebook Google Colab `JAGAFAKTA_AI_Eksperimen_ML.ipynb` atau folder `ml_experiment/output/` berisi 11 grafik PNG hasil training.
2. **Saat Demo Web App:**
   - Uji 1 teks **HOAKS** klasik (misalnya yang ada kata *"SEGERA SEBARKAN!!! menurut dokter..."*) agar **Hoax DNA (Week 6)** langsung terpicu!
   - Klik **`Lihat Pembobotan Kriteria (Metode SAW)`** untuk memperlihatkan rincian C1–C5 (Week 7).
   - Klik **`Formula Konvolusi`** & daftar layer pada card **ConvNet (Week 12)**.
   - Buka menu **`Jaringan Hoaks` (`/jaringan-hoaks`)** dan jalankan perbandingan pencarian jalur **Dijkstra vs A\***.
3. **Jika Ada Pertanyaan yang Tidak Terprediksi:**
   - Selalu hubungkan jawaban ke **transparansi kode** (`expertSystem.ts`, `dssConfidence.ts`, `cnnAnalysis.ts`, `graphSearch.ts`, `security.ts`, `jagafakta_ml_pipeline.py`) dan **jujur** membedakan bagian yang sudah *production* vs *proof-of-concept* akademis. Dosen jauh lebih menghargai kejujuran teknis daripada klaim berlebihan!
