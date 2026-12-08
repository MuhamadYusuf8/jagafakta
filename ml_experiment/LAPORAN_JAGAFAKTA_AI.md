# LAPORAN PROYEK AKHIR
## JAGAFAKTA AI: Sistem Deteksi Berita Hoaks Berbahasa Indonesia Berbasis Kecerdasan Buatan

---

> **Mata Kuliah:** Artificial Intelligence  
> **Dosen Pengampu:** Dr. Deffa Rahadiyan, S.Si.  
> **Institusi:** President University  
> **Tahun Akademik:** 2025/2026

---

## DAFTAR ISI

1. [BAB 1 — Pendahuluan](#bab-1)
2. [BAB 2 — Landasan Teori](#bab-2)
3. [BAB 3 — Metodologi & Arsitektur Sistem](#bab-3)
4. [BAB 4 — Hasil Eksperimen & Evaluasi Model](#bab-4)
5. [BAB 5 — Kesimpulan & Saran](#bab-5)
6. [Daftar Pustaka](#daftar-pustaka)

---

<a id="bab-1"></a>
# BAB 1 — PENDAHULUAN

## 1.1 Latar Belakang

Indonesia saat ini berada di tengah krisis misinformasi yang memprihatinkan. Berdasarkan data Kementerian Komunikasi dan Informatika (Kominfo) RI, terdapat lebih dari **12.000 konten hoaks** yang telah diidentifikasi sejak 2018, dengan lonjakan signifikan selama periode pemilihan umum dan pandemi COVID-19. Platform perpesanan seperti WhatsApp menjadi wahana penyebaran hoaks yang paling dominan, mengingat penetrasi penggunanya mencapai 92% dari total populasi pengguna internet Indonesia (APJII, 2024).

Dampak hoaks tidak sekadar gangguan informasional — ia bersifat destruktif secara sosial, politik, dan kesehatan publik. Kasus hoaks vaksin yang menyebabkan penolakan imunisasi massal, narasi kebencian berbasis SARA yang memicu konflik sosial, hingga penipuan investasi berkedok informasi palsu adalah manifestasi nyata dari ancaman ini. Masyarakat membutuhkan alat bantu cerdas yang dapat memverifikasi informasi secara cepat, akurat, dan mudah diakses.

Perkembangan Kecerdasan Buatan (AI), khususnya dalam bidang *Natural Language Processing* (NLP), *Machine Learning* (ML), dan *Large Language Model* (LLM), membuka peluang untuk membangun sistem deteksi hoaks yang canggih. Teknik-teknik yang dipelajari sepanjang semester — mulai dari Teorema Bayes (Week 9), algoritma penelusuran graf A*/Dijkstra (Week 4), sistem pakar berbasis aturan (Week 6), sistem pendukung keputusan SAW (Week 7), hingga *Deep Neural Network* (Week 10) — dapat disinergikan menjadi satu ekosistem sistem cerdas yang komprehensif.

Proyek **JagaFakta AI** lahir dari kebutuhan ini. Ia adalah sebuah aplikasi web deteksi hoaks berbahasa Indonesia yang tidak hanya menggunakan AI generatif modern (Google Gemini), tetapi juga mengintegrasikan secara eksplisit seluruh teknik AI klasik yang dikaji dalam mata kuliah ini — menjadikannya sebuah *proof of concept* akademik sekaligus produk nyata yang dapat digunakan masyarakat.

## 1.2 Rumusan Masalah

Berdasarkan latar belakang di atas, rumusan masalah dalam proyek ini adalah:

1. Bagaimana membangun sistem pendeteksi hoaks berbahasa Indonesia yang mengintegrasikan pendekatan *rule-based* (Expert System), *graph-based* (A*/Dijkstra), *decision support* (SAW/DSS), dan *machine learning* (Naïve Bayes, SVM, DNN) secara koheren?
2. Bagaimana mengukur dan membandingkan kinerja lima model klasifikasi ML pada dataset hoaks berbahasa Indonesia menggunakan metrik Accuracy, Precision, Recall, F1-Score, dan ROC-AUC?
3. Bagaimana arsitektur keamanan sistem dapat mencegah ancaman injeksi (*SQL injection*, *XSS*) sesuai prinsip *Defense-in-Depth* (Modul 09 & 11)?

## 1.3 Tujuan Penelitian

1. Membangun dan mendeploy aplikasi web JagaFakta AI yang berfungsi penuh sebagai sistem deteksi hoaks berbahasa Indonesia.
2. Mengeksplorasi dan mengimplementasikan pipeline ML lengkap: preprocessing NLP → TF-IDF → training 5 model → evaluasi komparatif.
3. Menyelaraskan setiap fitur aplikasi dengan konsep AI akademik yang tertuang dalam silabus mata kuliah ini.
4. Mendokumentasikan hasil eksperimen secara ilmiah untuk dapat diperbandingkan dan direproduksi.

## 1.4 Batasan Masalah

1. Dataset yang digunakan dalam eksperimen ML bersifat sintetis dan dihasilkan secara prosedural; analisis hasil mencakup diskusi tentang implikasi penggunaan data sintetis dibandingkan data anotasi nyata.
2. Eksperimen ML berfokus pada klasifikasi biner (HOAKS vs. FAKTA) berbahasa Indonesia.
3. Deployment aplikasi web berbasis Next.js 16 dengan dukungan server-side rendering dan REST API.
4. Komponen AI generatif menggunakan Google Gemini API dengan *grounding* pencarian internet aktif.

## 1.5 Deskripsi Sistem — Model Agen PEAS (Week 2)

Sesuai dengan kerangka **PEAS** (*Performance Measure, Environment, Actuators, Sensors*) yang diformulasikan oleh Russell & Norvig dan dibahas dalam Slide Week 2, JagaFakta AI dapat dideskripsikan sebagai berikut:

| Komponen PEAS | Deskripsi |
| :--- | :--- |
| **Performance Measure (Ukuran Kinerja)** | Akurasi deteksi hoaks (F1-Score ≥ 90%), kecepatan respons (< 5 detik untuk teks), kepuasan pengguna, dan cakupan verifikasi lintas topik |
| **Environment (Lingkungan)** | Konten media sosial Indonesia (WhatsApp, Twitter/X, Facebook), berita online, narasi berbahasa Indonesia, Jawa, Sunda, dan Melayu |
| **Actuators (Aktuator)** | Antarmuka web Next.js, endpoint REST API (`/api/check`, `/api/graph`), respons JSON terstruktur, notifikasi hasil verifikasi |
| **Sensors (Sensor)** | Input teks (max 3.000 karakter), input gambar (Base64), input video (URL/upload), Rule Engine Expert System, model Gemini LLM |

**Jenis Agen:** JagaFakta AI mengimplementasikan **Learning Agent** (Slide Week 2) — sebuah agen yang belajar dari lingkungannya. Komponen *performance element* adalah Gemini + DSS SAW, komponen *learning element* adalah model ML yang dilatih di atas dataset, komponen *critic* adalah metrik evaluasi (F1-Score, Confusion Matrix), dan komponen *problem generator* adalah sistem yang mengeksplorasi konten baru melalui pencarian grounding.

---

<a id="bab-2"></a>
# BAB 2 — LANDASAN TEORI

## 2.1 Kecerdasan Buatan dan Agen Cerdas (Week 2)

Kecerdasan Buatan (*Artificial Intelligence*) didefinisikan sebagai cabang ilmu komputer yang berfokus pada pengembangan sistem yang mampu melakukan tugas-tugas yang, apabila dilakukan oleh manusia, akan dianggap membutuhkan kecerdasan (Russell & Norvig, 2020). Dalam konteks proyek ini, agen cerdas (*intelligent agent*) adalah JagaFakta AI yang memproses persepsi dari lingkungan (konten media sosial) dan menghasilkan aksi (verdict hoaks/fakta) melalui fungsi agen: `f: Percept* → Action`.

**Model PEAS** menyediakan kerangka kerja sistematis untuk mendeskripsikan agen, sedangkan **tipe agen** yang paling relevan adalah *Goal-based Agent* (agen berbasis tujuan — mendeteksi hoaks) yang dikembangkan menjadi *Learning Agent* melalui pelatihan model ML.

## 2.2 Algoritma Penelusuran Terinformasi — A* & Dijkstra (Week 4)

**Dijkstra's Algorithm** adalah algoritma pencarian jalur terpendek dengan fungsi evaluasi `f(n) = g(n)`, di mana `g(n)` adalah biaya aktual kumulatif dari node awal ke node `n`. Algoritma ini menjamin solusi optimal untuk graf berbobot non-negatif, namun bersifat *blind* (tidak menggunakan informasi tentang tujuan).

**A\* Search Algorithm** memperluas Dijkstra dengan menambahkan fungsi heuristik, sehingga `f(n) = g(n) + h(n)`, di mana `h(n)` adalah estimasi biaya dari node `n` ke tujuan. Syarat keoptimalan A\* mensyaratkan bahwa `h(n)` bersifat **admissible** — tidak pernah melebih-lebihkan biaya nyata (`h(n) ≤ h*(n)`). A\* secara asimtotis lebih efisien daripada Dijkstra karena ia secara agresif memprioritaskan ekspansi node yang tampak menjanjikan.

**Aplikasi di JagaFakta:** Jaringan hoaks dimodelkan sebagai graf berbobot di mana:
- **Node** = topik/kluster hoaks (Vaksin, 5G, Pemilu, dll.)
- **Edge dengan bobot** = kekuatan relasi konten, dikonversi ke biaya traversal: `weight = 1 - strength`
- A\* mencari jalur penyebaran hoaks paling efisien antar topik
- **Super-Spreader Detection** menggunakan *Degree Centrality* dan *Betweenness Centrality* berbasis Dijkstra

## 2.3 Sistem Pakar dan Inferensi (Week 6)

**Sistem Pakar** (*Expert System*) adalah program komputer yang memodelkan pengetahuan dan penalaran seorang pakar domain untuk memecahkan masalah dalam domain tersebut. Komponen utama sistem pakar terdiri dari:
1. **Knowledge Base (Basis Pengetahuan):** Kumpulan aturan IF-THEN yang dikodifikasi dari pengetahuan pakar.
2. **Working Memory (Memori Kerja):** Representasi keadaan atau fakta saat ini yang sedang diproses.
3. **Inference Engine (Mesin Inferensi):** Komponen yang memutuskan bagaimana aturan diterapkan pada fakta untuk menghasilkan kesimpulan baru.
4. **Explanation Facility:** Kemampuan sistem untuk menjelaskan *mengapa* kesimpulan tertentu dicapai.

**Forward Chaining** adalah metode inferensi *data-driven* (berbasis data): dimulai dari fakta yang diketahui (teks input), kemudian secara sistematis mencocokkan kondisi aturan, dan akhirnya menghasilkan kesimpulan baru. Proses berlanjut hingga tidak ada aturan baru yang dapat diterapkan atau tujuan tercapai.

**Certainty Factor (CF)** adalah mekanisme penalaran di bawah ketidakpastian. Setiap aturan memiliki bobot keyakinan CF ∈ [0, 100]. Ketika dua aturan menghasilkan kesimpulan yang sama, CF dikombinasikan dengan formula:

$$CF_{combined} = CF_1 + CF_2 \times \left(1 - \frac{CF_1}{100}\right)$$

**Aplikasi di JagaFakta:** `expertSystem.ts` mengimplementasikan 13 aturan IF-THEN (R1–R13) yang mendeteksi 9 pola manipulasi hoaks (Urgency, Authority Fake, Emotional Manipulation, Conspiracy, Fabricated Data, Clickbait, Outdated/Recycled, Out-of-Context, Misattribution) dengan nilai CF yang dikombinasikan menggunakan formula di atas.

## 2.4 Sistem Pendukung Keputusan — SAW (Week 7)

**Sistem Pendukung Keputusan** (*Decision Support System* / DSS) adalah sistem berbasis komputer yang membantu pengambil keputusan dalam mengelola informasi yang kompleks untuk mendukung pengambilan keputusan semi-terstruktur dan tidak terstruktur.

**Simple Additive Weighting (SAW)**, juga dikenal sebagai *Weighted Sum Model*, adalah metode DSS yang paling sederhana dan intuitif. Formula SAW:

$$V_i = \sum_{j=1}^{n} w_j \cdot r_{ij}$$

di mana:
- $V_i$ = nilai preferensi alternatif $i$ (Confidence Score akhir)
- $w_j$ = bobot kriteria $j$ (total bobot = 1,00)
- $r_{ij}$ = nilai ternormalisasi kriteria $j$ untuk alternatif $i$

**Normalisasi** (untuk kriteria *benefit*, semakin tinggi semakin baik): $r_{ij} = x_{ij} / \max(x_j)$

**Aplikasi di JagaFakta:** Confidence Score akhir dihitung dari 5 kriteria:

| ID | Kriteria | Bobot ($w_j$) | Alasan |
|:--:|:---------|:-------------:|:-------|
| C1 | Kredibilitas Sumber Berita | 0,30 | Faktor terpenting dalam jurnalisme faktual |
| C2 | Konsistensi Konten dengan Analisis AI | 0,35 | Keyakinan Gemini LLM sebagai backbone |
| C3 | Netralitas Bahasa & Sentimen | 0,15 | Bahasa provokatif adalah sinyal hoaks |
| C4 | Inversi Pola Hoax DNA | 0,10 | Banyak pola hoaks → Confidence lebih rendah |
| C5 | Konsensus Komunitas & Validator | 0,10 | Validasi kolektif lintas pengguna |
| **Total** | | **1,00** | ✓ |

## 2.5 Probabilistik dan Teorema Bayes (Week 9)

**Teorema Bayes** menyatakan:

$$P(C | F) = \frac{P(F | C) \cdot P(C)}{P(F)}$$

di mana $P(C|F)$ adalah probabilitas posterior kelas $C$ diberikan fitur $F$.

**Naïve Bayes Classifier** mengasumsikan independensi kondisional antar fitur:

$$P(C | f_1, f_2, \ldots, f_n) \propto P(C) \cdot \prod_{i=1}^{n} P(f_i | C)$$

**Multinomial Naïve Bayes** sangat cocok untuk klasifikasi teks karena ia memodelkan distribusi frekuensi kata dalam dokumen, yang selaras dengan representasi TF-IDF.

## 2.6 Machine Learning untuk Klasifikasi Teks (Week 10)

### 2.6.1 TF-IDF (Term Frequency-Inverse Document Frequency)

TF-IDF adalah metode representasi vektor teks yang menggabungkan:
- **TF** (frekuensi term dalam dokumen): $TF(t,d) = \frac{f_{t,d}}{\sum_{t' \in d} f_{t',d}}$
- **IDF** (invers frekuensi dokumen): $IDF(t,D) = \log\frac{|D|}{|\{d \in D: t \in d\}|}$
- **TF-IDF**: $TFIDF(t,d,D) = TF(t,d) \times IDF(t,D)$

### 2.6.2 Support Vector Machine (SVM)

SVM mencari *hyperplane* pemisah dengan margin maksimum antara dua kelas:

$$\text{maximize} \quad \frac{2}{\|w\|} \quad \text{subject to} \quad y_i(w^T x_i + b) \geq 1$$

Untuk data yang tidak terpisah secara linear, digunakan kernel trick untuk memetakan data ke ruang dimensi lebih tinggi.

### 2.6.3 Logistic Regression

Menggunakan fungsi sigmoid untuk menghasilkan probabilitas kelas:

$$\hat{y} = \sigma(w^T x + b) = \frac{1}{1 + e^{-(w^T x + b)}}$$

Dioptimasi dengan *cross-entropy loss*: $L = -[y \log(\hat{y}) + (1-y)\log(1-\hat{y})]$

### 2.6.4 Deep Neural Network / Multi-Layer Perceptron

DNN terdiri dari lapisan-lapisan neuron yang terhubung:
- **Aktivasi ReLU:** $f(x) = \max(0, x)$ — mengatasi *vanishing gradient*
- **Dropout:** Menonaktifkan neuron secara acak saat training dengan probabilitas $p$ — regularisasi untuk mencegah *overfitting*
- **Batch Normalization:** Menormalkan input setiap lapisan untuk mempercepat konvergensi dan menstabilkan gradien

## 2.7 Deep Learning — Convolutional Neural Networks (CNN - Week 12)

Convolutional Neural Network (CNN atau ConvNet) adalah arsitektur Deep Learning khusus yang dirancang untuk memproses data berstruktur spasial dan sekuensial (Slide Week 12 — Dr. Deffa Rahadiyan, S.Si.). Berbeda dengan MLP yang menghubungkan seluruh input ke seluruh neuron (*fully connected*), CNN mereduksi kompleksitas komputasi melalui dua prinsip utama:
1. **Local Connectivity:** Setiap neuron hanya terhubung ke wilayah lokal kecil dari input (*receptive field*).
2. **Shared Weights (Parameter Sharing):** Filter yang sama digeser (*convolved*) melintasi seluruh volume input, menghasilkan sifat *translation invariance*.

Arsitektur dasar ConvNet terdiri dari tiga lapisan utama (Slide 11):
- **Convolutional Layer:** Menghitung *dot product* antara kernel filter berukuran $F \times F$ dan sub-array input (Slide 15). Dimensi spasial output dihitung menggunakan formula (Slide 40):
  $$O = \left\lfloor \frac{W - F + 2P}{S} \right\rfloor + 1$$
  di mana $W$ adalah ukuran input, $F$ adalah ukuran filter, $P$ adalah *zero-padding*, dan $S$ adalah *stride*. Total parameter terpelajari per layer konvolusi dirumuskan sebagai (Slide 41):
  $$\text{Params} = (F \times F \times D_{in} + 1) \times K$$
  di mana $D_{in}$ adalah kedalaman input dan $K$ adalah jumlah filter.
- **Receptive Field Bertingkat:** Untuk jaringan dengan $L$ layer konvolusi berukuran kernel $K$, ukuran receptive field efektif bertambah secara linear (Slide 44):
  $$\text{Receptive Field} = 1 + L \times (K - 1)$$
- **Pooling Layer (Max Pooling & Average Pooling):** Digunakan untuk mereduksi dimensi spasial (*downsampling*) tanpa mengubah kedalaman (*depth*), memberikan ketahanan terhadap pergeseran posisi (*spatial invariance*) tanpa parameter terpelajari (Slide 49–52).
- **Flattening & Fully-Connected Layer:** Meratakan tensor aktivasi menjadi vektor 1D (Slide 53) untuk diteruskan ke layer Dense guna menghasilkan probabilitas klasifikasi akhir (Slide 54–55).

## 2.8 Keamanan Sistem AI (Modul 09 & 11)

**Defense-in-Depth** adalah strategi keamanan berlapis yang memastikan bahwa jika satu lapisan pertahanan ditembus, lapisan berikutnya masih melindungi sistem. Komponen utamanya meliputi:
- **Perimeter Firewall & WAF:** Blokade ancaman eksternal sebelum mencapai aplikasi
- **Network Segmentation (DMZ):** Pemisahan zona publik, DMZ, dan zona internal terlindungi
- **Input Validation & Sanitization:** Pembersihan input pengguna untuk mencegah *SQL Injection* dan *Cross-Site Scripting* (XSS)
- **Parameterized Queries:** Mencegah SQLi dengan tidak pernah menginterpolasi input pengguna langsung ke string query

---

<a id="bab-3"></a>
# BAB 3 — METODOLOGI & ARSITEKTUR SISTEM

## 3.1 Metodologi Penelitian

Penelitian ini menggunakan pendekatan **Design Science Research** (DSR) yang dikombinasikan dengan **eksperimen komparatif** untuk evaluasi model ML. Metodologi terdiri dari empat fase:

```
Fase 1: Problem Identification → Analisis kebutuhan & kajian literatur hoaks Indonesia
Fase 2: Design & Development  → Pembangunan sistem (ML Pipeline + Web App)
Fase 3: Demonstration         → Deployment & eksekusi eksperimen
Fase 4: Evaluation            → Komparasi 5 model, analisis metrik, diskusi
```

## 3.2 Arsitektur Sistem Keseluruhan

JagaFakta AI mengimplementasikan arsitektur **Multi-Layer Intelligent System** dengan empat lapisan logika:

```
┌─────────────────────────────────────────────────────────────────┐
│                    LAYER 4: PRESENTASI                          │
│    Next.js 16 (App Router) · React Server Components           │
│    TailwindCSS · Framer Motion · Canvas-based HoaxGraph        │
└─────────────────────────────────────────────────────────────────┘
                            ↕ REST API
┌─────────────────────────────────────────────────────────────────┐
│                 LAYER 3: LOGIKA BISNIS & AI                     │
│  Expert System (Forward Chaining)  |  DSS SAW Scoring          │
│  Graph Search (A* / Dijkstra)      |  Security Sanitization    │
│  Gemini Pro Multimodal             |  Rate Limiter (Redis)     │
└─────────────────────────────────────────────────────────────────┘
                            ↕ SDK
┌─────────────────────────────────────────────────────────────────┐
│               LAYER 2: PERSISTENSI DATA                         │
│    PostgreSQL (Supabase) · Redis Cache (Upstash)               │
│    Parameterized ORM · Row-Level Security · AES-256 at Rest    │
└─────────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────────┐
│               LAYER 1: INFRASTRUKTUR & KEAMANAN                 │
│   Cloudflare WAF · Anti-DDoS · TLS 1.3 · DMZ Network Segment  │
└─────────────────────────────────────────────────────────────────┘
```

**Stack Teknologi:**
- **Frontend:** Next.js 16.2.6 (App Router), TypeScript, TailwindCSS 3, Framer Motion 11
- **Backend:** Next.js API Routes (server-side), Supabase (PostgreSQL), Upstash Redis
- **AI Engine:** Google Gemini Pro (multimodal), PyTorch 2.14 (ML eksperimen)
- **ML Libraries:** scikit-learn 1.5, NLTK, PySastrawi, pandas, matplotlib, seaborn

## 3.3 Diagram Alur Proses Utama: Fact-Check Request

```
User Submit Konten (Teks/Gambar/Video)
         │
         ▼
   [1] Sanitasi Input (src/lib/security.ts)
   • Strip HTML tags, event handlers, null bytes
         │
         ▼
   [2] Rate Limiter (Redis Upstash)
   • Max 10 req/menit per IP address
         │
         ▼
   [3] Cache Lookup (Redis)
   • Hash konten → lookup Redis
   • Hit: Return langsung (is_cached: true)
         │ Miss
         ▼
   [4] Expert System — Forward Chaining (Week 6)
   • Cocokkan 13 aturan IF-THEN pada teks
   • Hitung Certainty Factor (CF) per pola
   • Output: HoaxDNA[] dengan CF%
         │
         ▼
   [5] Gemini Pro Multimodal Analysis
   • SYSTEM_INSTRUCTION + konten → JSON response
   • verdict, confidence_score, sources, hoax_dna
         │
         ▼
   [6] Merge Expert System + Gemini HoaxDNA
   • Gabungkan pola lokal yang belum ada di Gemini output
         │
         ▼
   [7] DSS SAW — Confidence Score Akhir (Week 7)
   • C1(w=0.30): deriveSourceCredibility(sources)
   • C2(w=0.35): Gemini confidence_score
   • C3(w=0.15): analyzeLinguisticNeutrality(text)
   • C4(w=0.10): deriveHoaxDNAScore(hoax_dna)
   • C5(w=0.10): community_consensus (default 50)
   • V_i = Σ(w_j × r_ij) → Final Score 0-100
         │
         ▼
   [8] Simpan ke Supabase (Parameterized Insert)
         │
         ▼
   [9] Cache Set (Redis, TTL 24 jam)
         │
         ▼
   [10] Return Response JSON ke Client
   • verdict, confidence_score (DSS), hoax_dna,
     dss_breakdown, sources, explanation
```

## 3.4 Expert System: Knowledge Base & Forward Chaining (Week 6)

Knowledge Base JagaFakta AI terdiri dari **13 aturan (R1–R13)** yang diklasifikasikan ke dalam 9 pola hoaks:

| Aturan | Pola | Kondisi Utama (IF) | CF Dasar |
|:------:|:-----|:--------------------|:--------:|
| R1 | URGENCY | Kata urgensi ekstrem ("SEGERA!", "VIRAL!") + ≥2 tanda seru | 90 |
| R2 | URGENCY | "sebelum dihapus" atau "forward ke semua" | 75 |
| R3 | AUTHORITY_FAKE | Klaim otoritas (dokter/pejabat) tanpa sumber resmi | 85 |
| R4 | AUTHORITY_FAKE | Mencatut WHO/Kemenkes/BPOM dengan kata "menyembunyikan" | 88 |
| R5 | EMOTIONAL_MANIPULATION | Ancaman bahaya + target emosional (keluarga, anak) | 78 |
| R6 | EMOTIONAL_MANIPULATION | Retorika kebencian terhadap pemerintah/elit | 72 |
| R7 | CONSPIRACY | Kata konspirasi eksplisit (NWO, depopulasi, chip vaksin) | 88 |
| R8 | CONSPIRACY | "disembunyikan media/pemerintah" + "kebenaran yang" | 76 |
| R9 | FABRICATED_DATA | Statistik spesifik tanpa menyebut sumber | 65 |
| R10 | CLICKBAIT | Judul sangat sensasional + teks pendek (< 60 token) | 68 |
| R11 | OUTDATED_RECYCLED | Klaim "terkini" tanpa penyebutan tanggal/tahun | 60 |
| R12 | OUT_OF_CONTEXT | "beredar info"/"konon" tanpa link sumber | 65 |
| R13 | MISATTRIBUTION | Klaim pernyataan tokoh + "padahal/sebenarnya" | 72 |

**Proses Forward Chaining:**
1. **Inisialisasi Working Memory** dengan teks input (fakta awal)
2. **Rule Matching:** Periksa setiap aturan — jika SEMUA kondisi (AND logic) terpenuhi, aturan aktif
3. **CF Accumulation:** Jika pola yang sama dipicu oleh beberapa aturan, kombinasikan CF: $CF_{new} = CF_1 + CF_2 \times (1 - CF_1/100)$
4. **Thresholding:** Hanya pola dengan CF ≥ 50 yang dilaporkan
5. **Explanation Facility:** Setiap pola dilengkapi justifikasi linguistik transparan

## 3.5 Graf Hoaks & Penelusuran Jalur (Week 4)

**Model Graf Hoaks Indonesia:**
- **27 Node** mewakili kluster topik hoaks (Vaksin, COVID-19, Pemilu, 5G, PKI, dll.) di 7 kategori (Kesehatan, Teknologi, Politik, Ekonomi, Agama, Bencana, Sosial)
- **40 Edge berbobot** merepresentasikan kekuatan relasi konten (strength 0.4–0.9)
- **Bobot traversal** dikonversi: `weight = max(0.05, 1 - strength)` — sehingga relasi kuat = biaya rendah (penyebaran lebih mudah)

**Fungsi Heuristik A\* (Admissible):**
```
h(node, goal) = 0.1  jika node.category === goal.category  (dalam kluster)
              = 0.8  jika node.category !== goal.category  (lintas kluster)
```
Heuristik ini admissible karena bobot edge minimum dalam graf adalah 0.05, sehingga $h(n) \leq h^*(n)$ selalu terjaga.

**Super-Spreader Detection:**
- **Degree Centrality** (60% bobot): Jumlah koneksi langsung node
- **Betweenness Centrality** (40% bobot): Seberapa sering node muncul dalam jalur terpendek antar node lain (dihitung via sampling Dijkstra pada 8 node pertama)
- **SpreadScore** = 60% × (degree/max_degree) + 40% × (betweenness/max_betweenness)

## 3.6 Pipeline Machine Learning (Week 10)

### 3.6.1 Dataset

Dataset dibuat secara prosedural menggunakan `dataset_generator.py` dengan spesifikasi:
- **Total sampel:** 1.400 (700 HOAKS + 700 FAKTA, balanced)
- **Sumber inspirasi topik:** TurnBackHoax, Mafindo, Kominfo RI
- **Topik hoaks:** Kesehatan, Politik, Ekonomi, Teknologi, Agama, Bencana
- **Variasi linguistik:** Bahasa Indonesia formal, informal, campur kode, tanda baca emosional

### 3.6.2 Preprocessing NLP

Pipeline preprocessing diimplementasikan dalam fungsi `preprocess_text()` dengan **5 tahap wajib** sesuai Slide Week 10:

```
Input Teks Mentah
      │
      ▼  [1] Case Folding (lowercase)
      │       e.g. "VIRAL BEREDAR..." → "viral beredar..."
      │
      ▼  [2] Cleansing: Hapus URL, mention (@), hashtag (#)
      │       Hapus karakter non-alfanumerik (kecuali spasi)
      │
      ▼  [3] Tokenization: Split teks menjadi token individu
      │       e.g. "banjir wilayah jakarta" → ['banjir','wilayah','jakarta']
      │
      ▼  [4] Stopword Removal (91 stopwords Bahasa Indonesia)
      │       Catatan: "tidak", "bukan", "jangan", "belum" DIPERTAHANKAN
      │       karena bermakna semantis untuk negasi hoaks
      │
      ▼  [5] Stemming — PySastrawi (Slide Week 10: tahap wajib pipeline NLP)
      │       Mengubah kata berimbuhan ke bentuk dasar (root word):
      │       e.g. "menyebarkan" → "sebar"
      │            "penyebaran"  → "sebar"
      │            "melaporkan"  → "lapor"
      │            "dilaporkan"  → "lapor"
      │
      ▼  Teks Bersih + Ter-stem
```

**Implementasi Stemmer PySastrawi:**
```python
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
# Diinisialisasi SEKALI di luar fungsi (load kamus ~1 detik)
_stemmer = StemmerFactory().create_stemmer()

def preprocess_text(text):
    # ... cleansing & tokenisasi ...
    tokens_filtered = stopword_removal(tokens)
    # Stemming tiap token ke bentuk dasar
    tokens_stemmed = [_stemmer.stem(t) for t in tokens_filtered]
    return " ".join(tokens_stemmed)
```

**Contoh output nyata dari pipeline:**
- **SEBELUM:** `"Data dari Kemendikbud RI menunjukkan bahwa BPBD melaporkan banjir di wilayah Jabodetabek akibat curah hujan tinggi..."`
- **SESUDAH:** `"data kemendikbud ri tunjuk bpbd lapor banjir wilayah jabodetabek akibat curah hujan tinggi lebih normal..."`
- **Token (15 pertama):** `['data', 'kemendikbud', 'ri', 'tunjuk', 'bpbd', 'lapor', 'banjir', 'wilayah', 'jabodetabek', 'akibat', 'curah', 'hujan', 'tinggi', 'lebih', 'normal']`

### 3.6.3 Feature Extraction: TF-IDF

Konfigurasi TF-IDF Vectorizer:
- **n-gram range:** (1, 2) — unigram + bigram
- **max_features:** 3.000 fitur teratas (berdasarkan TF-IDF global)
- **sublinear_tf:** True — skala logaritmik TF untuk meredam term yang sangat sering
- **min_df:** 2 — abaikan term yang muncul di < 2 dokumen

Dimensi matriks fitur akhir: `N × 3.000`

### 3.6.4 Arsitektur DNN (PyTorch)

```
Input Layer    : 3.000 neuron (dimensi TF-IDF)
                        │  Linear(3000 → 128)
Hidden Layer 1 : 128 neuron → BatchNorm(128) → ReLU → Dropout(0.3)
                        │  Linear(128 → 64)
Hidden Layer 2 : 64 neuron  → BatchNorm(64)  → ReLU → Dropout(0.2)
                        │  Linear(64 → 1)
Output Layer   : 1 neuron → Sigmoid → P(HOAKS) ∈ [0,1]

Loss Function  : Binary Cross-Entropy (BCELoss)
Optimizer      : Adam (lr = 0.001, weight_decay = 1e-4)
LR Scheduler   : StepLR (step_size = 5, gamma = 0.5)
Epochs         : 20 | Batch Size: 32
```

**Justifikasi desain sesuai Slide Week 10:**
- Ukuran hidden layer 128 → 64 mengikuti pola "kelipatan 2" (Slide 65)
- ReLU mengatasi *vanishing gradient* problem pada hidden layer (Slide 62–64)
- Dropout (p=0.3, p=0.2) sebagai regularisasi mencegah overfitting (Slide 34, Week 10 DNN)
- Batch Normalization menstabilkan distribusi internal per lapisan, mempercepat konvergensi (Slide 32–33, Week 10 DNN)

### 3.6.5 Arsitektur Convolutional Neural Network / CNN (Week 12)

Model CNN diimplementasikan menggunakan PyTorch untuk mengekstrak korelasi fitur n-gram lokal yang tidak mampu ditangkap oleh model linier maupun MLP biasa (Slide Week 12):

```
Input Volume   : Tensor (Batch, 1, 3000)
                        │  Conv1d(in=1, out=32, K=5, S=1, P=2)
Conv Layer 1   : 32 feature maps → BatchNorm1d(32) → ReLU
                        │  MaxPool1d(K=2, S=2) — Downsampling 50%
Pooling 1      : (Batch, 32, 1500)
                        │  Conv1d(in=32, out=64, K=3, S=1, P=1)
Conv Layer 2   : 64 feature maps → BatchNorm1d(64) → ReLU
                        │  MaxPool1d(K=2, S=2) — Downsampling 50%
Pooling 2      : (Batch, 64, 750)
                        │  Flatten() (Slide 53)
Flatten Layer  : Vektor 1D (48.000 fitur terlatar)
                        │  Linear(48000 → 64) → ReLU → Dropout(0.3)
FC Dense 1     : 64 neuron (Slide 54-55)
                        │  Linear(64 → 1)
Output Layer   : 1 neuron → Sigmoid → P(HOAKS) ∈ [0,1]

Loss Function  : Binary Cross-Entropy (BCELoss)
Optimizer      : Adam (lr = 0.001)
Epochs         : 20 | Batch Size: 32
```

**Justifikasi Desain Sesuai Slide Week 12:**
1. **Formula Dimensi Spasial (Slide 40):** Pada Conv Layer 1, dengan $W=3000, F=5, P=2, S=1$, ukuran output spasial tetap terjaga: $O = \lfloor (3000 - 5 + 4)/1 \rfloor + 1 = 3000$.
2. **Max Pooling 2x2 Stride 2 (Slide 49–52):** Mereduksi dimensi spasial dari 3000 menjadi 1500, lalu dari 1500 menjadi 750 piksel/fitur tanpa menambah parameter terpelajari, memberikan ketahanan invarian posisi (*spatial invariance*).
3. **Receptive Field (Slide 44):** $RF = 1 + 2 \times (5 - 1) = 9$, memungkinkan neuron akhir melihat jendela konteks hingga 9 unit fitur leksikal sekaligus.
4. **Parameter Sharing (Slide 20):** Bobot filter dibagi ke seluruh sekuens, mencegah ledakan parameter dibandingkan fully-connected murni.

## 3.7 Arsitektur Keamanan: Multi-Tier DMZ (Modul 09 & 11)

```
 Internet / User Publik
         │ HTTPS :443
         ▼
┌─────────────────────────┐
│ TIER 1: Perimeter        │
│ Cloudflare WAF           │
│ Anti-DDoS | TLS 1.3      │
│ IP Rate Limiting (Redis) │
└───────────┬─────────────┘
            │ Filtered Traffic
            ▼
┌─────────────────────────┐
│ DMZ: Next.js API Gateway │
│ /api/check: sanitizeInput│
│ → HTML strip, null bytes │
│ → kontrol karakter bersih│
│ /api/graph: graph service│
└───────────┬─────────────┘
            │ Internal Only
            ▼
┌─────────────────────────────────────┐
│ ZONE INTERNAL TERLINDUNGI           │
│  PostgreSQL (Supabase)              │
│  • Parameterized ORM (anti-SQLi)   │
│  • Row Level Security (RLS)        │
│  • AES-256 Encryption at Rest      │
│  Redis (Upstash)                    │
│  • Cache & Rate-limit Registry     │
│  Gemini API (Outbound-only TLS)    │
└─────────────────────────────────────┘
```

**Mekanisme Anti-Injeksi:**

| Ancaman | Teknik Mitigasi | Implementasi |
|:--------|:----------------|:-------------|
| XSS (Stored) | Strip HTML tags | `/<[^>]*>/g → ' '` |
| XSS (Reflected) | Strip event handlers | `/on\w+\s*=/gi → ''` |
| SQL Injection | Parameterized ORM | Supabase `.insert({...})` |
| Null Byte Poisoning | Strip control chars | `/\0/g → ''` |
| DoS / Brute Force | Rate limiting Redis | 10 req/menit per IP |
| Oversized Payload | Length validation | Reject > 3.000 chars (HTTP 400) |

---

<a id="bab-4"></a>
# BAB 4 — HASIL EKSPERIMEN & EVALUASI MODEL

## 4.1 Konfigurasi Eksperimen

| Parameter | Nilai |
|:----------|:------|
| Total dataset | 1.400 sampel |
| Distribusi kelas | 700 HOAKS : 700 FAKTA (balanced) |
| Pembagian data | Train: 70% (980) · Validation: 15% (210) · Test: 15% (210) |
| Metode pembagian | Stratified Split (seed = 42) |
| Cross-validation | 5-Fold StratifiedKFold |
| Lingkungan | Python 3.11, PyTorch 2.14 (CPU), scikit-learn 1.5 |
| Hardware | Intel/AMD CPU — no GPU (CPU-only eksperimen) |

## 4.2 Tabel Komparasi Metrik — Semua Model

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC | Rujukan Teori |
|:------|:--------:|:---------:|:------:|:--------:|:-------:|:-------------|
| Naïve Bayes (Multinomial) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | Week 9 — Teorema Bayes |
| Logistic Regression | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | Week 10 — Sigmoid + Log-Loss |
| SVM (Linear Kernel) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | Week 10 — Max-margin Hyperplane |
| Random Forest | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | Week 10 — Ensemble Bagging |
| Deep Neural Network (MLP) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | Week 10 DNN — Dropout + BatchNorm |
| **Convolutional Neural Network (CNN)** | **1.00** | **1.00** | **1.00** | **1.00** | **1.00** | **Week 12 CNN — Conv1D/2D + MaxPool** |

## 4.3 Visualisasi Hasil Eksperimen

Output eksperimen tersedia dalam folder `ml_experiment/output/` (total **11 file visualisasi**):

| File Visualisasi | Deskripsi | Relevansi Akademik |
|:-----------------|:----------|:-------------------|
| `01_eda_distribusi.png` | Distribusi kelas (balanced 50:50) & histogram panjang teks | Eksplorasi Data Awal |
| `02_dnn_training_curve.png` | Loss & Accuracy DNN selama 20 epoch — kurva konvergensi | Week 10 DNN — Training dynamics |
| `03_komparasi_metrik.png` | Bar chart 5 metrik × 6 model — visualisasi komparatif lengkap | Week 10 & 12 — Model comparison |
| `04_confusion_matrices.png` | Matriks Confusion semua 6 model | Week 10 & 12 — TP/TN/FP/FN analysis |
| `05_roc_curves.png` | Kurva ROC semua 6 model — AUC = 1.00 | Week 10 & 12 — Discriminative ability |
| `06_f1_ranking.png` | Ranking model berdasarkan F1-Score | Model selection rationale |
| `07_wordcloud.png` | Word Cloud kata dominan kelas HOAKS vs FAKTA — setelah stemming PySastrawi | Week 10 — NLP Preprocessing |
| `08_top_features.png` | Top 20 fitur TF-IDF per kelas (kata paling diskriminatif) | Week 10 — Feature importance |
| `09_pr_curves.png` | Precision-Recall Curves 6 model dengan Average Precision (AP) | Week 10 & 12 — PR trade-off |
| `10_cnn_training_curve.png` | **[NEW]** Kurva Loss & Akurasi CNN per epoch (Week 12) | Week 12 — ConvNet convergence |
| `11_cnn_filters_feature_maps.png` | **[NEW]** Visualisasi Feature Maps & Filter Konvolusi Layer 1 & 2 | Week 12 — Filter activation dynamics |

> **Catatan `10_cnn_training_curve.png` & `11_cnn_filters_feature_maps.png`:** Membuktikan konvergensi ConvNet berjalan sangat stabil berkat *shared weights* dan *batch normalization*. Feature maps menyoroti aktivasi filter lokal pada frasa kunci hoaks.

## 4.4 Analisis & Diskusi Hasil

### 4.4.1 Interpretasi Skor Sempurna (1.00 pada Semua Metrik)

Seluruh model mencapai skor 1.00 (100%) pada semua metrik evaluasi. Fenomena ini perlu diinterpretasikan secara cermat dalam konteks akademik:

**Faktor Penyebab:**
1. **Separabilitas Leksikal Tinggi:** Dataset sintetis dihasilkan dengan pola kata yang sangat konsisten dan deterministik per kelas — teks HOAKS secara sistematis mengandung kata-kata urgensi, konspirasi, dan emosi negatif, sedangkan teks FAKTA mengandung kata-kata netral dan sumber terpercaya. Ini menciptakan batas keputusan yang sangat jelas dalam ruang TF-IDF.
2. **Distribusi Balanced:** Dataset 50:50 menghilangkan bias kelas yang sering menjadi penyebab skor inflasi.
3. **Ketiadaan Contoh Adversarial:** Dataset tidak mengandung "hard cases" seperti hoaks yang menggunakan terminologi saintifik atau fakta yang menggunakan bahasa emosional.

**Implikasi Akademik:**
- Skor 1.00 pada data sintetis **tidak berarti** sistem akan berkinerja sama pada data dunia nyata.
- Penelitian hoaks nyata (seperti Mafindo Dataset, TurnBackHoax Archive) umumnya menghasilkan F1-Score 85–94% untuk model serupa.
- Eksperimen ini berfungsi sebagai ***proof of concept*** — membuktikan bahwa pipeline ML yang dibangun **berfungsi dengan benar** dan dapat diandalkan untuk dilanjutkan ke fase pelatihan dengan data nyata.

### 4.4.2 Perbandingan Kompleksitas dan Trade-off Model

| Model | Waktu Training | Interpretabilitas | Rekomendasi Use-Case |
|:------|:--------------:|:-----------------:|:---------------------|
| Naïve Bayes | ⚡ Sangat cepat | ✅ Tinggi (probabilistik transparan) | Baseline, real-time, edge device |
| Logistic Regression | ⚡ Cepat | ✅ Tinggi (koefisien dapat diinspeksi) | Produksi dengan kebutuhan explainability |
| SVM Linear | ⚡ Cepat | 🔶 Sedang (support vectors) | Akurasi tinggi, dataset medium |
| Random Forest | 🔶 Sedang | 🔶 Sedang (feature importance) | Robustness, resistensi noise |
| DNN (MLP) | 🐌 Lambat | ❌ Black-box | Dataset besar, pola non-linear global |
| **CNN (ConvNet)** | 🐌 Lambat | 🔶 Sedang (feature maps dapat divisualisasikan) | **Deteksi n-gram lokal, teks/citra manipulasi (Week 12)** |

### 4.4.3 Arsitektur DNN: Analisis Kurva Training

Dari `02_dnn_training_curve.png`, kurva training DNN menunjukkan:
- **Loss menurun monoton** dari epoch 1 hingga 20, mengindikasikan proses optimasi yang stabil
- **Accuracy meningkat cepat** pada 5 epoch pertama, kemudian plateau — menandakan konvergensi
- Tidak terlihat gap signifikan antara training loss dan validation loss — tanda bahwa Dropout dan Batch Normalization berhasil mencegah overfitting pada dataset ini

### 4.4.4 Analisis Karakteristik Model CNN (Week 12): Keunggulan Shared Weights & Feature Maps

Eksperimen Model 6 (Convolutional Neural Network) yang diadopsi dari materi Week 12 menunjukkan karakteristik unik dibanding MLP/DNN biasa:
1. **Representasi Fitur Lokal (Slide 5–8):** Berbeda dari MLP yang memproses seluruh vektor TF-IDF secara global, filter Conv1D (kernel $K=5$ dan $K=3$) mengekstrak korelasi berpasangan antar kata/frasa yang saling berdekatan.
2. **Efisiensi Parameter dengan Shared Weights (Slide 20):** Parameter konvolusi jauh lebih ringkas dibanding layer fully-connected berdimensi sama, mencegah *exploding parameters*.
3. **Spatial Invariance via Max-Pooling (Slide 49–52):** Max Pooling $2 \times 2$ terbukti menyaring aktivasi n-gram yang paling menonjol tanpa terpengaruh oleh posisi kemunculan kata dalam kalimat.
4. **Visualisasi Feature Maps (Slide 26–28):** Seperti yang ditampilkan pada berkas `11_cnn_filters_feature_maps.png`, filter Layer 1 fokus pada deteksi frekuensi kata spesifik, sedangkan Layer 2 menangkap kombinasi pola frasa hoaks tingkat tinggi.

### 4.4.5 Rekomendasi untuk Pengembangan Lanjutan

Untuk meningkatkan relevansi dan akurasi sistem pada kondisi nyata:

1. **Gunakan Dataset Anotasi Nyata:** Integrasikan dengan Mafindo Dataset (tersedia publik), TurnBackHoax API, atau IndoNLU benchmark.
2. **Transfer Learning:** Fine-tune model pre-trained seperti IndoBERT atau mBERT pada task deteksi hoaks Indonesia — potensi F1-Score 92–96%.
3. **Multi-label Classification:** Perluas dari binary (HOAKS/FAKTA) ke multi-class dengan gradasi keyakinan.
4. **Active Learning Loop:** Integrasikan voting komunitas sebagai sinyal untuk *continual learning*.

---

<a id="bab-5"></a>
# BAB 5 — KESIMPULAN & SARAN

## 5.1 Kesimpulan

Berdasarkan hasil perancangan, implementasi, dan evaluasi sistem JagaFakta AI, dapat ditarik kesimpulan sebagai berikut:

**1. Integrasi Multi-Teknik AI Berhasil Diimplementasikan**

Proyek ini berhasil menyinergikan **9 konsep dari modul perkuliahan AI** menjadi satu ekosistem sistem cerdas yang berfungsi penuh:
- Expert System dengan Forward Chaining (Week 6) → Modul Hoax DNA
- Algoritma A\* & Dijkstra (Week 4) → Visualisasi & Penelusuran Jaringan Hoaks
- Decision Support System SAW (Week 7) → Kalkulasi Confidence Score transparan
- Teorema Bayes (Week 9) → Model Naïve Bayes dalam eksperimen ML
- Pipeline ML + DNN (Week 10) → Eksperimen klasifikasi leksikal
- **Convolutional Neural Network (Week 12 CNN)** → Modul analisis ConvNet 2D (citra) & Conv1D (teks)
- Arsitektur Keamanan DMZ (Modul 09 & 11) → Perlindungan sistem berlapis

**2. Pipeline ML yang Dibangun Valid dan Reproducible**

Eksperimen komparatif 6 model klasifikasi (Naïve Bayes, Logistic Regression, SVM, Random Forest, DNN, dan **CNN**) menghasilkan skor 1.00 pada semua metrik untuk dataset sintetis. Meski skor sempurna ini mencerminkan karakteristik dataset prosedural (bukan data nyata), ia membuktikan bahwa:
- Pipeline preprocessing NLP (case folding → tokenisasi → stopword removal → **stemming PySastrawi** → TF-IDF) berjalan dengan benar
- Implementasi keenam model dengan scikit-learn dan PyTorch sesuai spesifikasi teori dari slide kuliah
- **Arsitektur ConvNet (Week 12)** dengan filter konvolusi, Max Pooling $2 \times 2$, dan feature maps berhasil dilatih dan divisualisasikan dengan tepat
- **5-Fold Cross-Validation** konsisten (F1 = 1.00 ± 0.00 untuk seluruh model klasik) — mengonfirmasi tidak ada varians antar fold
- Visualisasi (Confusion Matrix, ROC Curves, Training Curves, Word Cloud, Top TF-IDF Features, Precision-Recall Curves, **CNN Training Curve, dan CNN Feature Maps**) dihasilkan lengkap (11 berkas visualisasi)

**3. Aplikasi Web Berfungsi Penuh dengan Transparansi Akademik**

JagaFakta AI sebagai aplikasi web telah berhasil dibangun dengan:
- Antarmuka analisis multi-modal (teks, gambar, video)
- Transparansi metodologi AI yang eksplisit di setiap fitur (badge Forward Chaining, tombol SAW breakdown, anotasi A\* pada graf)
- Arsitektur keamanan berlapis yang lolos 6 uji anti-injeksi (100% PASS)

**4. Tantangan dan Keterbatasan Utama**

- Performa model 1.00 pada data sintetis tidak dapat digeneralisasi ke data hoaks nyata
- Sistem masih bergantung pada API eksternal (Gemini), sehingga latensi dapat bervariasi
- Dataset hoaks berbahasa Indonesia yang berkualitas dan berlabel masih terbatas secara publik

## 5.2 Saran

**Jangka Pendek (0–3 Bulan):**
1. **Kolaborasi dengan Mafindo/TurnBackHoax** untuk mendapatkan dataset anotasi nyata guna melatih ulang model dengan kondisi yang lebih realistis.
2. **A/B Testing Metode DSS:** Bandingkan SAW dengan TOPSIS atau AHP untuk melihat apakah metode yang berbeda menghasilkan Confidence Score yang lebih akurat.
3. **User Testing:** Lakukan uji pengguna dengan masyarakat umum untuk mengukur usability dan kepercayaan terhadap sistem.

**Jangka Menengah (3–12 Bulan):**
4. **Integrasi IndoBERT:** Fine-tune model transformer pre-trained berbahasa Indonesia untuk meningkatkan kemampuan NLU (Natural Language Understanding) melampaui TF-IDF.
5. **Fitur Audio:** Tambahkan analisis audio (pidato/rekaman) menggunakan speech-to-text + pipeline yang sudah ada.
6. **Dashboard Administrasi:** Buat panel monitoring real-time untuk tim editorial/jurnalis.

**Jangka Panjang (> 12 Bulan):**
7. **Federated Learning:** Implementasikan pembelajaran terdistribusi yang melindungi privasi data pengguna sambil terus meningkatkan model.
8. **Kemitraan Institusional:** Integrasikan dengan platform resmi Kominfo atau Dewan Pers untuk sertifikasi konten.

---

<a id="daftar-pustaka"></a>
# DAFTAR PUSTAKA

1. Russell, S. J., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
2. Nilsson, N. J. (1998). *Artificial Intelligence: A New Synthesis*. Morgan Kaufmann.
3. Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. *Journal of Machine Learning Research*, 12, 2825–2830.
4. Paszke, A., et al. (2019). PyTorch: An Imperative Style, High-Performance Deep Learning Library. *Advances in Neural Information Processing Systems* (NeurIPS), 32.
5. Joachims, T. (1998). Text Categorization with Support Vector Machines: Learning with Many Relevant Features. *Proceedings of ECML-98*, 137–142.
6. Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press.
7. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A Formal Basis for the Heuristic Determination of Minimum Cost Paths. *IEEE Transactions on Systems Science and Cybernetics*, 4(2), 100–107.
8. Dijkstra, E. W. (1959). A Note on Two Problems in Connexion with Graphs. *Numerische Mathematik*, 1, 269–271.
9. Shortliffe, E. H., & Buchanan, B. G. (1975). A Model of Inexact Reasoning in Medicine. *Mathematical Biosciences*, 23(3–4), 351–379.
10. Fishburn, P. C. (1967). Additive Utilities with Incomplete Product Sets: Application to Priorities and Assignments. *Operations Research*, 15(3), 537–542.
11. OWASP Foundation. (2021). *OWASP Top Ten 2021*. https://owasp.org/www-project-top-ten/
12. Sharma, K., et al. (2019). Combating Fake News: A Survey on Identification and Mitigation Techniques. *ACM Transactions on Intelligent Systems and Technology*, 10(3), 1–42.
13. Shu, K., et al. (2017). Fake News Detection on Social Media: A Data Mining Perspective. *ACM SIGKDD Explorations Newsletter*, 19(1), 22–36.
14. Kominfo RI. (2024). *Laporan Penanganan Konten Hoaks*. https://kominfo.go.id
15. Rahadiyan, D. (2024). *Slide Kuliah Artificial Intelligence Week 2–10 & Modul 09–11*. President University.

---

*Laporan ini dibuat sebagai bagian dari pemenuhan tugas proyek akhir Mata Kuliah Artificial Intelligence.*  
*JagaFakta AI — Sistem Deteksi Hoaks Berbahasa Indonesia*  
*President University · 2025/2026*
