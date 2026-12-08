import json
import os

ROOT_DIR = r"c:\Users\Public\jagafakta-main\jagafakta-main"
BASE_DIR = os.path.join(ROOT_DIR, "ml_experiment")

nb = {
    "nbformat": 4,
    "nbformat_minor": 0,
    "metadata": {
        "colab": {
            "name": "JAGAFAKTA_AI_Eksperimen_ML.ipynb",
            "provenance": [],
            "toc_visible": True
        },
        "kernelspec": {
            "name": "python3",
            "display_name": "Python 3"
        },
        "language_info": {
            "name": "python"
        }
    },
    "cells": []
}

def add_md(source):
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in source.strip().split("\n")]
    })

def add_code(source):
    nb["cells"].append({
        "cell_type": "code",
        "metadata": {},
        "execution_count": None,
        "outputs": [],
        "source": [line + "\n" for line in source.strip().split("\n")]
    })

# CELL 1: Header Markdown
add_md("""# 🛡️ JAGAFAKTA AI — Eksperimen Machine Learning & Deep Learning (6 Model)
## Sistem Deteksi Berita Hoaks Berbahasa Indonesia Berbasis Multi-Teknik AI
**Mata Kuliah:** Artificial Intelligence  
**Dosen Pengampu:** Dr. Deffa Rahadiyan, S.Si.  
**Institusi:** President University  

---
### 📌 Cakupan Materi Perkuliahan yang Diimplementasikan:
1. **Week 2:** Agen Cerdas (Model PEAS & Learning Agent Architecture)
2. **Week 9:** Klasifikasi Probabilistik (Teorema Bayes / Multinomial Naïve Bayes)
3. **Week 10:** Machine Learning Klasik & Deep Neural Network (MLP + Dropout + BatchNorm)
4. **Week 12:** Deep Learning $\\to$ **Convolutional Neural Networks (CNN)**
   - Formula Dimensi Output Spasial: $O = \\lfloor \\frac{W - F + 2P}{S} \\rfloor + 1$ (Slide 40)
   - Jumlah Parameter Filter: $\\text{Params} = (F \\times F \\times D_{in} + 1) \\times K$ (Slide 41)
   - Receptive Field Bertingkat: $RF = 1 + L \\times (K - 1)$ (Slide 44)
   - Max Pooling $2 \\times 2$ Stride 2 & Spatial Invariance (Slide 49–52)
   - Flattening & Fully-Connected Layer (Slide 53–55)
""")

# CELL 2: Install dependencies
add_md("### 📦 Langkah 1: Instalasi Pustaka (Google Cloud / Colab Environment)")
add_code("!pip install PySastrawi wordcloud scikit-learn seaborn matplotlib pandas numpy torch --quiet\nprint('✅ Semua dependensi berhasil diinstal!')")

# CELL 3: Import libraries
add_md("### 📚 Langkah 2: Import Library & Konfigurasi Seed")
add_code("""import os
import re
import random
import time
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score, roc_curve,
    ConfusionMatrixDisplay, precision_recall_curve, average_precision_score
)
from sklearn.calibration import CalibratedClassifierCV
from wordcloud import WordCloud

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset

warnings.filterwarnings("ignore")
np.random.seed(42)
torch.manual_seed(42)
random.seed(42)

print('✅ Lingkungan komputasi PyTorch & Scikit-Learn siap.')""")

# CELL 4: Dataset Generator / Data Preparation
add_md("""### 📊 Langkah 3: Dataset Generation & Exploratory Data Analysis (EDA)
Membuat 1.400 sampel dataset hoaks & fakta berbahasa Indonesia (balanced 50:50).""")
add_code("""hoaks_templates = [
    "VIRAL BEREDAR! {subjek} dikabarkan {tindakan_hoaks} oleh {pelaku}. Jangan percaya media resmi yang menutupi fakta ini! Sebarkan sebelum video ini dihapus pemerintah!!",
    "PENTING!! Rahasia besar terungkap! {subjek} ternyata {tindakan_hoaks}. Banyak korban berjatuhan tapi dirahasiakan oleh {pelaku}. Bagikan ke semua grup keluarga sekarang juga!!!",
    "AWAS BAHAYA! Beredar kabar bahwa {subjek} telah {tindakan_hoaks}. Informasi A1 dari orang dalam {pelaku}, jangan mau dibodohi!",
    "Bongkar skandal!! {pelaku} sengaja membuat {subjek} agar {tindakan_hoaks}. Bagikan pesan ini agar rakyat sadar kebohongan elit global!",
    "Waspada! {subjek} mengandung racun dan mikrochip berbahaya menurut dokter independen luar negeri. Sebarkan ke grup WA segera!",
    "Kabar duka mendadak! {subjek} meninggal dunia akibat {tindakan_hoaks}. Media arus utama dilarang meliput oleh {pelaku}!",
    "Alhamdulillah akhirnya bocor! {pelaku} membagikan bantuan uang tunai 50 juta rupiah untuk pemilik rekening tertentu. Klik link berikut segera sebelum ditutup!",
]

fakta_templates = [
    "Kementerian Komunikasi dan Informatika (Kominfo) mengklarifikasi bahwa informasi mengenai {subjek} adalah tidak benar atau hoaks.",
    "Berdasarkan penelusuran fakta tim CekFakta Mafindo, klaim terkait {subjek} adalah keliru dan tidak berdasar bukti ilmiah.",
    "Badan Pengawas Obat dan Makanan (BPOM) menegaskan bahwa {subjek} telah melalui uji klinis ketat dan dinyatakan aman untuk masyarakat.",
    "Badan Meteorologi, Klimatologi, dan Geofisika (BMKG) mengimbau masyarakat untuk tidak mudah terprovokasi oleh isu gempa susulan terkait {subjek}.",
    "Pihak Kepolisian Daerah Republik Indonesia menangkap pelaku penyebar berita bohong terkait {subjek} yang meresahkan warga.",
    "Kementerian Keuangan RI memastikan bahwa program bantuan resmi hanya disalurkan melalui portal resmi pemerintah, bukan tautan tidak dikenal.",
    "Dinas Kesehatan setempat menyatakan kondisi pasien di rumah sakit dalam keadaan stabil dan membantah rumor liar mengenai {subjek}."
]

subjek_list = [
    "vaksin COVID-19 booster", "sistem pemilu KPU", "uang kertas pecahan baru", "pembagian bansos tunai",
    "radiasi menara 5G", "air rebusan daun herbal anti kanker", "kebijakan tarif listrik", "bantuan kuota internet gratis"
]
tindakan_list = [
    "ditanam chip pelacak rahasia", "dimanipulasi oleh pihak asing", "mengandung bahan kimia terlarang",
    "diblokir secara sepihak oleh bank", "menularkan virus baru", "disembunyikan dari publik"
]
pelaku_list = [
    "elit global", "oknum kementerian", "pihak asing", "korporasi farmasi multinasional", "sindikat gelap"
]

data = []
for i in range(700):
    s = random.choice(subjek_list)
    t = random.choice(tindakan_list)
    p = random.choice(pelaku_list)
    text = random.choice(hoaks_templates).format(subjek=s, tindakan_hoaks=t, pelaku=p)
    data.append({"teks": text, "label": 1, "label_teks": "HOAKS"})

for i in range(700):
    s = random.choice(subjek_list)
    text = random.choice(fakta_templates).format(subjek=s)
    data.append({"teks": text, "label": 0, "label_teks": "FAKTA"})

random.shuffle(data)
df = pd.DataFrame(data)
print(f"Total Dataset: {len(df)} sampel")
print(df['label_teks'].value_counts())

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
df['label_teks'].value_counts().plot(kind='bar', ax=axes[0], color=['#e74c3c', '#2ecc71'], edgecolor='black')
axes[0].set_title("Distribusi Kelas (Balanced)", fontweight="bold")
axes[0].set_ylabel("Jumlah Sampel")

df_hoaks = df[df['label'] == 1]['teks'].str.len()
df_fakta = df[df['label'] == 0]['teks'].str.len()
axes[1].hist(df_hoaks, bins=25, alpha=0.7, color='#e74c3c', label='HOAKS')
axes[1].hist(df_fakta, bins=25, alpha=0.7, color='#2ecc71', label='FAKTA')
axes[1].set_title("Distribusi Panjang Teks", fontweight="bold")
axes[1].set_xlabel("Karakter")
axes[1].legend()
plt.tight_layout()
plt.show()""")

# CELL 5: NLP Preprocessing with Sastrawi
add_md("""### ✂️ Langkah 4: Preprocessing NLP (Slide Week 10)
Pipeline 5 tahap: Case Folding $\\to$ Cleansing $\\to$ Tokenization $\\to$ Stopword Removal $\\to$ **Stemming (PySastrawi)**
""")
add_code("""from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
factory = StemmerFactory()
stemmer = factory.create_stemmer()

STOPWORDS_ID = {
    "yang", "di", "dan", "ke", "dari", "ini", "itu", "dengan", "untuk",
    "pada", "adalah", "dalam", "tidak", "juga", "akan", "sudah", "oleh",
    "atau", "ada", "telah", "karena", "bisa", "lebih", "saya", "kami",
    "mereka", "kita", "anda", "dia", "ia", "nya", "pun", "pula", "lagi",
    "hanya", "saja", "seperti", "namun", "tetapi", "meski", "bahwa",
    "para", "sang", "si", "sebuah", "bagi", "maka", "agar", "jika"
}

def preprocess_text(text: str) -> str:
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"[@#]\w+", " ", text)
    text = re.sub(r"[^a-zA-Z0-9\s!?]", " ", text)
    
    exclamation_count = text.count("!")
    if exclamation_count >= 3:
        text += " seru_berulang"
    if exclamation_count >= 5:
        text += " sangat_mendesak"
    text = re.sub(r"[!?\d]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    
    tokens = text.split()
    negasi = {"tidak", "bukan", "jangan", "tanpa", "belum"}
    tokens_filtered = [t for t in tokens if t not in STOPWORDS_ID or t in negasi]
    
    tokens_stemmed = [stemmer.stem(t) for t in tokens_filtered]
    return " ".join(tokens_stemmed)

print("Menjalankan Preprocessing NLP (PySastrawi)...")
t0 = time.time()
df['teks_bersih'] = df['teks'].apply(preprocess_text)
print(f"✅ Selesai dalam {time.time() - t0:.1f} detik.")
print("Contoh hasil:", df['teks_bersih'].iloc[0][:90], "...")""")

# CELL 6: WordCloud
add_md("### ☁️ Langkah 5: Word Cloud HOAKS vs FAKTA")
add_code("""text_hoaks = " ".join(df[df['label'] == 1]['teks_bersih'])
text_fakta = " ".join(df[df['label'] == 0]['teks_bersih'])

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
wc_hoaks = WordCloud(width=600, height=400, background_color="white", colormap="Reds", max_words=80).generate(text_hoaks)
wc_fakta = WordCloud(width=600, height=400, background_color="white", colormap="Greens", max_words=80).generate(text_fakta)

axes[0].imshow(wc_hoaks, interpolation="bilinear")
axes[0].axis("off")
axes[0].set_title("Kata Kunci Dominan — HOAKS", fontsize=13, fontweight="bold", color="#e74c3c")

axes[1].imshow(wc_fakta, interpolation="bilinear")
axes[1].axis("off")
axes[1].set_title("Kata Kunci Dominan — FAKTA", fontsize=13, fontweight="bold", color="#27ae60")
plt.tight_layout()
plt.show()""")

# CELL 7: TF-IDF & Split
add_md("### 🔢 Langkah 6: Ekstraksi Fitur TF-IDF & Data Split (70/15/15)")
add_code("""X = df['teks_bersih'].values
y = df['label'].values

X_tr_val, X_test, y_tr_val, y_test = train_test_split(X, y, test_size=0.15, random_state=42, stratify=y)
X_train, X_val, y_train, y_val = train_test_split(X_tr_val, y_tr_val, test_size=0.176, random_state=42, stratify=y_tr_val)

vectorizer = TfidfVectorizer(ngram_range=(1, 2), max_features=3000, sublinear_tf=True)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_val_tfidf   = vectorizer.transform(X_val)
X_test_tfidf  = vectorizer.transform(X_test)

print(f"Shape Matriks Train: {X_train_tfidf.shape}")
print(f"Shape Matriks Test : {X_test_tfidf.shape}")

feature_names = np.array(vectorizer.get_feature_names_out())
X_dense = X_train_tfidf.toarray()
hoaks_mean = X_dense[y_train == 1].mean(axis=0)
fakta_mean = X_dense[y_train == 0].mean(axis=0)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
h_top = hoaks_mean.argsort()[-15:][::-1]
f_top = fakta_mean.argsort()[-15:][::-1]

axes[0].barh(feature_names[h_top][::-1], hoaks_mean[h_top][::-1], color="#e74c3c")
axes[0].set_title("Top Fitur TF-IDF — HOAKS", fontweight="bold")
axes[1].barh(feature_names[f_top][::-1], fakta_mean[f_top][::-1], color="#2ecc71")
axes[1].set_title("Top Fitur TF-IDF — FAKTA", fontweight="bold")
plt.tight_layout()
plt.show()""")

# CELL 8: Classical ML Models + 5-Fold CV
add_md("""### 🧠 Langkah 7: Pelatihan 4 Model Klasik & 5-Fold Cross-Validation
- **Multinomial Naïve Bayes** (Week 9 — Teorema Bayes)
- **Logistic Regression** (Week 10 — Sigmoid + Log-Loss)
- **SVM Linear Kernel** (Week 10 — Max-Margin Hyperplane)
- **Random Forest** (Week 10 — Ensemble Bagging)
""")
add_code("""models = {
    "Naïve Bayes (Week 9)": MultinomialNB(alpha=1.0),
    "Logistic Regression (Week 10)": LogisticRegression(max_iter=1000, random_state=42),
    "SVM Linear (Week 10)": CalibratedClassifierCV(LinearSVC(C=1.0, max_iter=2000, random_state=42)),
    "Random Forest (Week 10)": RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
}

classical_results = {}
for name, clf in models.items():
    clf.fit(X_train_tfidf, y_train)
    cv_scores = cross_val_score(clf, X_train_tfidf, y_train, cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42), scoring='f1')
    classical_results[name] = {"clf": clf, "cv_mean": cv_scores.mean(), "cv_std": cv_scores.std()}
    print(f"{name:<30} -> 5-Fold CV F1: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")""")

# CELL 9: PyTorch Deep Neural Network
add_md("""### ⚡ Langkah 8: Pelatihan Deep Neural Network (PyTorch MLP)
Arsitektur sesuai slide Week 10 DNN:
- `Input(3000) -> Dense(128) -> BatchNorm -> ReLU -> Dropout(0.3) -> Dense(64) -> BatchNorm -> ReLU -> Dropout(0.2) -> Dense(1) -> Sigmoid`
""")
add_code("""class FakeNewsDNN(nn.Module):
    def __init__(self, input_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_dim, 128),
            nn.BatchNorm1d(128),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(128, 64),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(64, 1),
            nn.Sigmoid()
        )
    def forward(self, x):
        return self.net(x).squeeze(1)

X_tr_t = torch.FloatTensor(X_train_tfidf.toarray())
y_tr_t = torch.FloatTensor(y_train)
X_val_t = torch.FloatTensor(X_val_tfidf.toarray())
y_val_t = torch.FloatTensor(y_val)

train_dl = DataLoader(TensorDataset(X_tr_t, y_tr_t), batch_size=32, shuffle=True)
dnn_model = FakeNewsDNN(X_train_tfidf.shape[1])
criterion = nn.BCELoss()
optimizer = optim.Adam(dnn_model.parameters(), lr=0.001)

EPOCHS = 20
history = {"loss": [], "acc": []}
print("Melatih Deep Neural Network...")
for ep in range(EPOCHS):
    dnn_model.train()
    ep_loss, correct = 0.0, 0
    for xb, yb in train_dl:
        optimizer.zero_grad()
        preds = dnn_model(xb)
        loss = criterion(preds, yb)
        loss.backward()
        optimizer.step()
        ep_loss += loss.item() * len(xb)
        correct += ((preds >= 0.5).float() == yb).sum().item()
    
    loss_avg = ep_loss / len(y_tr_t)
    acc_avg  = correct / len(y_tr_t)
    history["loss"].append(loss_avg)
    history["acc"].append(acc_avg)
    if (ep + 1) % 5 == 0:
        print(f"Epoch [{ep+1:2d}/{EPOCHS}] Loss: {loss_avg:.4f} | Acc: {acc_avg*100:.2f}%")

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
axes[0].plot(range(1, EPOCHS+1), history['loss'], 'b-o', markersize=4)
axes[0].set_title("DNN — Loss Curve", fontweight="bold")
axes[0].set_xlabel("Epoch"); axes[0].set_ylabel("Binary Cross-Entropy Loss")

axes[1].plot(range(1, EPOCHS+1), [a*100 for a in history['acc']], 'g-o', markersize=4)
axes[1].set_title("DNN — Accuracy Curve (%)", fontweight="bold")
axes[1].set_xlabel("Epoch"); axes[1].set_ylabel("Accuracy (%)")
plt.tight_layout()
plt.show()""")

# CELL 10: Week 12 CNN Implementation
add_md("""### 🌊 Langkah 8b: Deep Learning — Convolutional Neural Network (CNN) (Week 12)
**Rujukan Materi Kuliah Dr. Deffa Rahadiyan (Slide Week 12):**
1. **Konvolusi 1D/2D:** Filter kernel $K$ meluncur (*slide over*) mengekstrak fitur lokal dengan bobot terbagi (*shared weights*).
2. **Formula Dimensi Spasial (Slide 40):**
   $$O = \\left\\lfloor \\frac{W - F + 2P}{S} \\right\\rfloor + 1$$
3. **Max Pooling (Slide 49–52):** Mereduksi dimensi spasial tanpa parameter tambahan $\\to$ memberikan *spatial invariance*.
4. **Flattening & Fully-Connected Layer (Slide 53–55):** Mengubah representasi hierarkis feature maps menjadi output keputusan klasifikasi.
""")
add_code("""class FakeNewsCNN(nn.Module):
    def __init__(self, input_dim):
        super().__init__()
        # Conv Layer 1: Filter 32, kernel=5, stride=1, padding=2
        self.conv1 = nn.Conv1d(in_channels=1, out_channels=32, kernel_size=5, stride=1, padding=2)
        self.bn1   = nn.BatchNorm1d(32)
        self.relu1 = nn.ReLU()
        # Max Pooling (kernel=2, stride=2) -> reduksi dimensi 50%
        self.pool1 = nn.MaxPool1d(kernel_size=2, stride=2)

        # Conv Layer 2: Filter 64, kernel=3, stride=1, padding=1
        self.conv2 = nn.Conv1d(in_channels=32, out_channels=64, kernel_size=3, stride=1, padding=1)
        self.bn2   = nn.BatchNorm1d(64)
        self.relu2 = nn.ReLU()
        self.pool2 = nn.MaxPool1d(kernel_size=2, stride=2)

        flatten_dim = 64 * (input_dim // 4)
        self.flatten = nn.Flatten()
        self.fc1     = nn.Linear(flatten_dim, 64)
        self.relu3   = nn.ReLU()
        self.dropout = nn.Dropout(0.3)
        self.fc_out  = nn.Linear(64, 1)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        x = x.unsqueeze(1) # shape: (Batch, 1, 3000)
        x = self.pool1(self.relu1(self.bn1(self.conv1(x))))
        x = self.pool2(self.relu2(self.bn2(self.conv2(x))))
        x = self.flatten(x)
        x = self.dropout(self.relu3(self.fc1(x)))
        out = self.sigmoid(self.fc_out(x))
        return out.squeeze(1)

print("Melatih Convolutional Neural Network (CNN — Week 12)...")
cnn_model = FakeNewsCNN(X_train_tfidf.shape[1])
criterion_cnn = nn.BCELoss()
optimizer_cnn = optim.Adam(cnn_model.parameters(), lr=0.001)

history_cnn = {"loss": [], "acc": []}
for ep in range(EPOCHS):
    cnn_model.train()
    ep_loss, correct = 0.0, 0
    for xb, yb in train_dl:
        optimizer_cnn.zero_grad()
        preds = cnn_model(xb)
        loss = criterion_cnn(preds, yb)
        loss.backward()
        optimizer_cnn.step()
        ep_loss += loss.item() * len(xb)
        correct += ((preds >= 0.5).float() == yb).sum().item()
    
    loss_avg = ep_loss / len(y_tr_t)
    acc_avg  = correct / len(y_tr_t)
    history_cnn["loss"].append(loss_avg)
    history_cnn["acc"].append(acc_avg)
    if (ep + 1) % 5 == 0:
        print(f"[CNN Epoch {ep+1:2d}/{EPOCHS}] Loss: {loss_avg:.4f} | Acc: {acc_avg*100:.2f}%")

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
axes[0].plot(range(1, EPOCHS+1), history_cnn['loss'], 'm-o', markersize=4)
axes[0].set_title("CNN (Week 12) — Loss Curve", fontweight="bold")
axes[0].set_xlabel("Epoch"); axes[0].set_ylabel("BCE Loss")

axes[1].plot(range(1, EPOCHS+1), [a*100 for a in history_cnn['acc']], 'm-o', markersize=4)
axes[1].set_title("CNN (Week 12) — Accuracy Curve (%)", fontweight="bold")
axes[1].set_xlabel("Epoch"); axes[1].set_ylabel("Accuracy (%)")
plt.tight_layout()
plt.show()""")

# CELL 11: Final Evaluation & Visualizations
add_md("### 📈 Langkah 9: Evaluasi Final Semua 6 Model pada Data Test (Unseen Data)")
add_code("""all_probas = {}
all_preds = {}
results_table = []

for name, res in classical_results.items():
    clf = res["clf"]
    pred = clf.predict(X_test_tfidf)
    proba = clf.predict_proba(X_test_tfidf)[:, 1] if hasattr(clf, "predict_proba") else pred
    all_preds[name] = pred
    all_probas[name] = proba
    results_table.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, pred),
        "Precision": precision_score(y_test, pred),
        "Recall": recall_score(y_test, pred),
        "F1-Score": f1_score(y_test, pred),
        "ROC-AUC": roc_auc_score(y_test, proba)
    })

# DNN Eval
dnn_model.eval()
with torch.no_grad():
    dnn_proba = dnn_model(torch.FloatTensor(X_test_tfidf.toarray())).numpy()
    dnn_pred = (dnn_proba >= 0.5).astype(int)

dnn_name = "Deep Neural Network (Week 10 DNN)"
all_preds[dnn_name] = dnn_pred
all_probas[dnn_name] = dnn_proba
results_table.append({
    "Model": dnn_name,
    "Accuracy": accuracy_score(y_test, dnn_pred),
    "Precision": precision_score(y_test, dnn_pred),
    "Recall": recall_score(y_test, dnn_pred),
    "F1-Score": f1_score(y_test, dnn_pred),
    "ROC-AUC": roc_auc_score(y_test, dnn_proba)
})

# CNN Eval (Week 12)
cnn_model.eval()
with torch.no_grad():
    cnn_proba = cnn_model(torch.FloatTensor(X_test_tfidf.toarray())).numpy()
    cnn_pred = (cnn_proba >= 0.5).astype(int)

cnn_name = "Convolutional Neural Network (Week 12 CNN)"
all_preds[cnn_name] = cnn_pred
all_probas[cnn_name] = cnn_proba
results_table.append({
    "Model": cnn_name,
    "Accuracy": accuracy_score(y_test, cnn_pred),
    "Precision": precision_score(y_test, cnn_pred),
    "Recall": recall_score(y_test, cnn_pred),
    "F1-Score": f1_score(y_test, cnn_pred),
    "ROC-AUC": roc_auc_score(y_test, cnn_proba)
})

res_df = pd.DataFrame(results_table)
display(res_df)

fig, axes = plt.subplots(1, 2, figsize=(15, 6))
colors = ["#3498db", "#2ecc71", "#e74c3c", "#f39c12", "#9b59b6", "#1abc9c"]

for (mname, prob), col in zip(all_probas.items(), colors):
    fpr, tpr, _ = roc_curve(y_test, prob)
    auc = roc_auc_score(y_test, prob)
    axes[0].plot(fpr, tpr, color=col, lw=2, label=f"{mname} (AUC={auc:.2f})")
    
    prec, rec, _ = precision_recall_curve(y_test, prob)
    ap = average_precision_score(y_test, prob)
    axes[1].plot(rec, prec, color=col, lw=2, label=f"{mname} (AP={ap:.2f})")

axes[0].plot([0, 1], [0, 1], 'k--')
axes[0].set_title("Kurva ROC 6 Model", fontweight="bold")
axes[0].set_xlabel("False Positive Rate"); axes[0].set_ylabel("True Positive Rate")
axes[0].legend(loc="lower right", fontsize=8)

axes[1].set_title("Kurva Precision-Recall 6 Model", fontweight="bold")
axes[1].set_xlabel("Recall"); axes[1].set_ylabel("Precision")
axes[1].legend(loc="lower left", fontsize=8)
plt.tight_layout()
plt.show()""")

# CELL 12: Interactive Live Inference Tester (6 Models)
add_md("""### 🧪 Langkah 10: Pengujian Interaktif Langsung (Demo untuk Dosen)
Dosen dapat mengetikkan teks berita apa saja di kotak input di bawah ini, dan sistem akan langsung memprediksi probabilitas hoaks menggunakan ke-6 model (termasuk CNN Week 12) secara *real-time*!
""")
add_code("""def uji_berita_interaktif(teks_input):
    teks_clean = preprocess_text(teks_input)
    tfidf_vec = vectorizer.transform([teks_clean])
    
    print("=" * 70)
    print(f"INPUT TEKS  : {teks_input}")
    print(f"TEKS BERSIH : {teks_clean}")
    print("=" * 70)
    print(f"{'MODEL':<40} | {'PREDIKSI':<8} | {'PROBABILITAS HOAKS'}")
    print("-" * 70)
    
    for mname, res in classical_results.items():
        clf = res["clf"]
        pred = clf.predict(tfidf_vec)[0]
        prob = clf.predict_proba(tfidf_vec)[0, 1] if hasattr(clf, "predict_proba") else float(pred)
        label_str = "HOAKS ☠️" if pred == 1 else "FAKTA ✅"
        print(f"{mname:<40} | {label_str:<8} | {prob*100:>6.2f}%")
        
    # DNN (Week 10)
    dnn_model.eval()
    with torch.no_grad():
        d_prob = dnn_model(torch.FloatTensor(tfidf_vec.toarray())).item()
        d_pred = 1 if d_prob >= 0.5 else 0
        d_label = "HOAKS ☠️" if d_pred == 1 else "FAKTA ✅"
        print(f"{'Deep Neural Network (Week 10 DNN)':<40} | {d_label:<8} | {d_prob*100:>6.2f}%")

    # CNN (Week 12)
    cnn_model.eval()
    with torch.no_grad():
        c_prob = cnn_model(torch.FloatTensor(tfidf_vec.toarray())).item()
        c_pred = 1 if c_prob >= 0.5 else 0
        c_label = "HOAKS ☠️" if c_pred == 1 else "FAKTA ✅"
        print(f"{'Convolutional Neural Network (Week 12 CNN)':<40} | {c_label:<8} | {c_prob*100:>6.2f}%")
    print("=" * 70)

# Contoh Uji Coba:
uji_berita_interaktif("VIRAL!! Vaksin COVID mengandung mikrochip rahasia elit global untuk memata-matai rakyat, bagikan segera!")
print()
uji_berita_interaktif("Kementerian Kesehatan RI merilis jadwal vaksinasi influenza gratis bagi warga lansia di puskesmas setempat.")""")

output_path = os.path.join(ROOT_DIR, "JAGAFAKTA_AI_Eksperimen_ML.ipynb")
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=2)

print(f"✅ Notebook Jupyter 6-Model Berhasil Dibuat: {output_path}")
