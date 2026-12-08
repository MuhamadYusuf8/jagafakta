# JAGAFAKTA AI — Eksperimen Machine Learning
## Mata Kuliah: Artificial Intelligence
**Dosen:** Dr. Deffa Rahadiyan, S.Si.  
**Topik:** Deteksi Berita Hoaks Berbahasa Indonesia menggunakan ML & Deep Learning

---

## Struktur Folder

```
ml_experiment/
├── dataset_generator.py          # Script pembuat dataset hoaks Indonesia
├── jagafakta_ml_pipeline.py      # Pipeline ML lengkap (6 model + CNN + DNN + Stemming + CV)
├── dataset_hoaks_indonesia.csv   # Dataset hasil generate (1.400 sampel)
└── output/
    ├── 01_eda_distribusi.png         # Plot distribusi kelas & panjang teks
    ├── 02_dnn_training_curve.png     # Kurva Loss & Accuracy DNN per epoch
    ├── 03_komparasi_metrik.png       # Bar chart komparasi 5 metrik × 6 model
    ├── 04_confusion_matrices.png     # Confusion Matrix semua 6 model
    ├── 05_roc_curves.png             # Kurva ROC semua 6 model
    ├── 06_f1_ranking.png             # Ranking model berdasarkan F1-Score
    ├── 07_wordcloud.png              # Word Cloud kata dominan HOAKS vs FAKTA
    ├── 08_top_features.png           # Top 20 Fitur TF-IDF per kelas
    ├── 09_pr_curves.png              # Precision-Recall Curves semua 6 model
    ├── 10_cnn_training_curve.png     # [NEW] Kurva Loss & Akurasi CNN (Week 12)
    ├── 11_cnn_filters_feature_maps.png # [NEW] Visualisasi Filter & Feature Maps CNN (Week 12)
    ├── hasil_komparasi_model.csv     # Tabel metrik 6 model dalam format CSV
    ├── best_dnn_model.pt             # Bobot model DNN terbaik (PyTorch)
    └── best_cnn_model.pt             # [NEW] Bobot model CNN terbaik (PyTorch)
```

---

## Cara Menjalankan

```bash
# Step 1: Generate dataset
python dataset_generator.py

# Step 2: Jalankan pipeline training lengkap
python jagafakta_ml_pipeline.py
```

---

## Arsitektur Pipeline (Sesuai Slide Week 10)

```
RAW TEXT INPUT
     │
     ▼
┌──────────────────────────────────────────────────┐
│ PREPROCESSING NLP (Slide Week 10)                 │
│  1. Case Folding (Lowercase)                      │
│  2. Cleansing (URL, mention, hashtag, non-alpha)  │
│  3. Tokenization (split ke token)                 │
│  4. Stopword Removal (91 stopwords ID)            │
│  5. Stemming — PySastrawi (kata → bentuk dasar)   │
│     e.g. "menyebarkan" → "sebar"                  │
└──────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────┐
│ TF-IDF FEATURE EXTRACTION                   │
│ Unigram + Bigram, max_features=3000         │
│ Dimensi: N × 3000                           │
└─────────────────────────────────────────────┘
     │
     ▼
┌──────────────────────┐  ┌───────────────────────────────────────────┐
│  TRAIN / VAL / TEST  │  │ 6 MODEL KLASIFIKASI                       │
│  70% / 15% / 15%     │  │ 1. Naïve Bayes   (Week 9 — Teorema Bayes) │
│  Stratified Split    │  │ 2. Logistic Reg. (Week 10 — Sigmoid+Loss) │
└──────────────────────┘  │ 3. SVM           (Week 10 — Hyperplane)   │
                          │ 4. Random Forest (Week 10 — Ensemble)     │
                          │ 5. DNN / MLP     (Week 10 DNN — PyTorch)  │
                          │ 6. CNN / ConvNet (Week 12 — Conv1D/2D)    │
                          └───────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────┐
│ EVALUASI (Data Test — Unseen Data)           │
│ Accuracy | Precision | Recall | F1 | ROC-AUC│
│ Confusion Matrix | ROC Curves                │
└─────────────────────────────────────────────┘
```

---

## Arsitektur DNN (Sesuai Slide Week 10 Comparison DNN)

```
Input Layer    : 3000 neuron (dimensi TF-IDF)
Hidden Layer 1 : 128 neuron → BatchNorm → ReLU → Dropout(0.3)
Hidden Layer 2 : 64 neuron  → BatchNorm → ReLU → Dropout(0.2)
Output Layer   : 1 neuron   → Sigmoid (probabilitas kelas Hoaks)

Loss Function  : Binary Cross-Entropy (BCELoss)
Optimizer      : Adam (lr=0.001)
Scheduler      : StepLR (decay tiap 5 epoch)
Epochs         : 20
Batch Size     : 32
```

**Justifikasi desain (berdasarkan materi kuliah):**
- Ukuran hidden layer **128 → 64** (kelipatan 2 sesuai Slide 65 Week 10)
- Aktivasi **ReLU non-linear** di hidden layer, bukan linear (Slide 62-64 Week 10)
- **Dropout** mencegah overfitting (Slide 34 Week 10 DNN)
- **Batch Normalization** menstabilkan distribusi antar lapisan (Slide 32-33 Week 10 DNN)
- **Sigmoid** di output layer untuk probabilitas biner (Slide 52 Week 10)

---

## Metrik Evaluasi

| Metrik    | Rumus | Makna untuk Fake News Detection |
|-----------|-------|----------------------------------|
| Accuracy  | `(TP+TN) / (TP+TN+FP+FN)` | Akurasi keseluruhan prediksi |
| Precision | `TP / (TP+FP)` | Dari semua yang diprediksi HOAKS, berapa yang benar? |
| Recall    | `TP / (TP+FN)` | Dari semua HOAKS di dunia nyata, berapa yang terdeteksi? |
| F1-Score  | `2 × P×R / (P+R)` | **Metrik utama**: keseimbangan Precision & Recall |
| ROC-AUC   | Area under ROC curve | Kemampuan diskriminasi model di semua threshold |

> **Catatan Penting:** Dalam deteksi hoaks, **Recall** pada kelas HOAKS adalah metrik paling kritis.  
> *False Negative* (hoaks tidak terdeteksi) jauh lebih berbahaya secara sosial  
> dibandingkan *False Positive* (fakta dituduh hoaks).

---

## Hubungan Teori ↔ Implementasi

| Materi Kuliah | Komponen dalam Proyek |
|---------------|----------------------|
| Week 2 — Intelligent Agents (PEAS) | Desain sistem JagaFakta sebagai Learning Agent |
| Week 4 — Informed Search (A*, Dijkstra) | Visualisasi Jaringan Hoaks & graph traversal |
| Week 6 — Expert System (Forward Chaining) | Hoax DNA Rule Engine (pola manipulasi) |
| Week 7 — DSS (SAW/TOPSIS) | Kalkulasi Confidence Score multi-kriteria |
| Week 9 — Probabilistik (Bayes' Rule) | Multinomial Naïve Bayes classifier |
| Week 10 — ML Pipeline | TF-IDF + 4 classical models + evaluation |
| Week 10 — Stemming NLP | PySastrawi Stemmer (kata berimbuhan → bentuk dasar) |
| Week 10 DNN — Deep Learning | MLP dengan Dropout + BatchNorm (PyTorch) |
| Week 12 — Convolutional Neural Network | ConvNet: Conv1D/2D, MaxPool, Receptive Field (PyTorch) |
| Modul 09 — Network Security | Arsitektur DMZ + Firewall deployment |
| Modul 11 — SQL Injection | Input sanitasi & parameterized query Supabase |

---

## Arsitektur CNN (Sesuai Slide Week 12 Dr. Deffa Rahadiyan)

```
Input Layer   : Tensor TF-IDF (Batch, 1, 3000)
Conv1D Layer 1: 32 filter (K=5, stride=1, padding=2) -> BatchNorm -> ReLU
MaxPool 1     : Kernel 2, stride 2 -> reduksi dimensi 50% (3000 -> 1500)
Conv1D Layer 2: 64 filter (K=3, stride=1, padding=1) -> BatchNorm -> ReLU
MaxPool 2     : Kernel 2, stride 2 -> reduksi dimensi 50% (1500 -> 750)
Flatten Layer : Flatten 64 x 750 = 48.000 fitur ke 1D vector (Slide 53)
Dense FC 1    : Linear(48.000 -> 64) -> ReLU -> Dropout(0.3) (Slide 54-55)
Output Layer  : Linear(64 -> 1) -> Sigmoid -> P(HOAKS) in [0, 1]
```

**Formula Kunci yang Diimplementasikan:**
- **Output Spatial:** $O = \lfloor \frac{W - F + 2P}{S} \rfloor + 1$ (Slide 40)
- **Parameter Konvolusi:** $\text{Params} = (F \times D_{in} + 1) \times K$ (Slide 41)
- **Receptive Field:** $RF = 1 + L \times (K - 1)$ (Slide 44)

---

## Fitur Pipeline yang Dilengkapi (v2.1)

| Fitur | Status | Detail |
|-------|--------|--------|
| **Stemming PySastrawi** | ✅ | `preprocess_text()` panggil `_stemmer.stem()` setelah stopword removal |
| **5-Fold Cross-Validation** | ✅ | `cross_val_score()` tiap model — tampil `mean ± std` F1 |
| **Word Cloud HOAKS vs FAKTA** | ✅ | `plot_wordcloud()` → `07_wordcloud.png` |
| **Top TF-IDF Features** | ✅ | `plot_top_features()` → `08_top_features.png` (mean TF-IDF per kelas) |
| **Precision-Recall Curves** | ✅ | `plot_pr_curves()` → `09_pr_curves.png` (AP score semua model) |
| **Tokenization Eksplisit** | ✅ | Cetak 15 token pertama setelah preprocessing ke stdout |
| **CNN Deep Learning (Week 12)** | ✅ | PyTorch ConvNet + Kurva Loss (`10_cnn_training_curve.png`) + Feature Maps (`11_cnn_filters_feature_maps.png`) |
