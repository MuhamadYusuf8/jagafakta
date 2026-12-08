"""
==============================================================
JAGAFAKTA AI — Pipeline Klasifikasi Fake News Bahasa Indonesia
Mata Kuliah: Artificial Intelligence
Dosen     : Dr. Deffa Rahadiyan, S.Si. (President University)

PIPELINE LENGKAP:
  Load Data → Preprocessing NLP (Cleansing → Tokenization →
  Stopword Removal → Stemming [PySastrawi]) →
  Feature Extraction (TF-IDF) → Split Data (70/15/15) →
  Training 6 Model → 5-Fold Cross-Validation → Evaluation & Visualizations

MODEL YANG DIBANDINGKAN (6 MODEL):
  1. Multinomial Naïve Bayes       (Week 9 — Teorema Bayes)
  2. Logistic Regression           (Week 10 — Sigmoid + Log-Loss)
  3. Support Vector Machine        (Week 10 — Hyperplane + Kernel)
  4. Random Forest                 (Week 10 — Ensemble Bagging)
  5. Deep Neural Network / MLP     (Week 10 DNN — PyTorch, Dropout, BatchNorm)
  6. Convolutional Neural Network  (Week 12 CNN — Conv1D, MaxPool, Shared Weights, Receptive Field)

VISUALISASI OUTPUT:
  01_eda_distribusi.png            — Distribusi kelas & panjang teks
  02_dnn_training_curve.png        — Kurva loss & akurasi DNN per epoch
  03_komparasi_metrik.png          — Bar chart 5 metrik × 6 model
  04_confusion_matrices.png        — Confusion matrix 6 model
  05_roc_curves.png                — Kurva ROC 6 model
  06_f1_ranking.png                — Ranking 6 model berdasarkan F1-Score
  07_wordcloud.png                 — Word Cloud HOAKS vs FAKTA (post-stemming)
  08_top_features.png              — Top 20 Fitur TF-IDF per kelas
  09_pr_curves.png                 — Precision-Recall Curves 6 model
  10_cnn_training_curve.png        — Kurva Loss & Akurasi CNN (Week 12)
  11_cnn_filters_feature_maps.png  — Visualisasi Filter & Feature Maps CNN (Week 12)
==============================================================
"""

import os
import re
import csv
import time
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # non-interactive backend untuk server
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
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

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset

warnings.filterwarnings("ignore")
np.random.seed(42)
torch.manual_seed(42)

# ─────────────────────────────────────────────
# KONFIGURASI PATH
# ─────────────────────────────────────────────
BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
DATASET_CSV = os.path.join(BASE_DIR, "dataset_hoaks_indonesia.csv")
OUTPUT_DIR  = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

STOPWORDS_ID = {
    "yang", "di", "dan", "ke", "dari", "ini", "itu", "dengan", "untuk",
    "pada", "adalah", "dalam", "tidak", "juga", "akan", "sudah", "oleh",
    "atau", "ada", "telah", "karena", "bisa", "lebih", "saya", "kami",
    "mereka", "kita", "anda", "dia", "ia", "nya", "pun", "pula", "lagi",
    "hanya", "saja", "seperti", "namun", "tetapi", "meski", "bahwa",
    "para", "sang", "si", "sebuah", "bagi", "maka", "agar", "jika",
    "ketika", "setelah", "sebelum", "sebagai", "semua", "setiap",
    "antara", "tanpa", "tentang", "terhadap", "selain", "seluruh",
    "berbagai", "beberapa", "tersebut", "maupun", "paling", "sangat",
    "cukup", "masih", "belum", "sedang", "pernah", "selalu",
}

print("Memuat Stemmer PySastrawi (kamus Bahasa Indonesia)...")
try:
    from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
    _stemmer = StemmerFactory().create_stemmer()
    STEMMER_AVAILABLE = True
    print("[OK] PySastrawi Stemmer berhasil dimuat.")
except ImportError:
    STEMMER_AVAILABLE = False
    print("[WARN] PySastrawi tidak tersedia — stemming dilewati.")


# ─────────────────────────────────────────────
# STEP 1: PREPROCESSING NLP (Slide Week 10)
# ─────────────────────────────────────────────
def preprocess_text(text: str) -> str:
    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"[@#]\w+", " ", text)
    text = re.sub(r"[^a-zA-Z0-9\s!?]", " ", text)

    exclamation_count = text.count("!")
    question_count    = text.count("?")
    if exclamation_count >= 3:
        text += " seru_berulang"
    if exclamation_count >= 5:
        text += " sangat_mendesak"

    text = re.sub(r"[!?]", " ", text)
    text = re.sub(r"\b\d+\b", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    tokens = text.split()
    negasi = {"tidak", "bukan", "jangan", "tanpa", "belum"}
    tokens_filtered = [t for t in tokens if t not in STOPWORDS_ID or t in negasi]

    if STEMMER_AVAILABLE:
        tokens_filtered = [_stemmer.stem(token) for token in tokens_filtered]

    return " ".join(tokens_filtered)


# ─────────────────────────────────────────────
# STEP 2: LOAD DATASET & EDA
# ─────────────────────────────────────────────
def load_dataset():
    print("=" * 60)
    print("STEP 1: LOAD & EXPLORATORY DATA ANALYSIS")
    print("=" * 60)
    
    df = pd.read_csv(DATASET_CSV, encoding="utf-8-sig")
    print(f"Total sampel      : {len(df)}")
    print(f"Distribusi kelas  :\n{df['label_teks'].value_counts()}")
    print(f"Panjang teks rata-rata : {df['teks'].str.len().mean():.0f} karakter")

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    color_map = {"HOAKS": "#e74c3c", "FAKTA": "#2ecc71"}
    counts = df["label_teks"].value_counts()
    bars = axes[0].bar(counts.index, counts.values,
                       color=[color_map[k] for k in counts.index],
                       edgecolor="black", linewidth=0.8)
    axes[0].set_title("Distribusi Kelas Dataset", fontsize=13, fontweight="bold")
    axes[0].set_xlabel("Kategori Berita")
    axes[0].set_ylabel("Jumlah Sampel")
    for bar, val in zip(bars, counts.values):
        axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5,
                     str(val), ha="center", va="bottom", fontweight="bold")

    df_hoaks = df[df["label"] == 1]["teks"].str.len()
    df_fakta = df[df["label"] == 0]["teks"].str.len()
    axes[1].hist(df_hoaks, bins=30, alpha=0.7, color="#e74c3c", label="HOAKS")
    axes[1].hist(df_fakta, bins=30, alpha=0.7, color="#2ecc71", label="FAKTA")
    axes[1].set_title("Distribusi Panjang Teks", fontsize=13, fontweight="bold")
    axes[1].set_xlabel("Jumlah Karakter")
    axes[1].set_ylabel("Frekuensi")
    axes[1].legend()

    plt.suptitle("JAGAFAKTA AI — Exploratory Data Analysis", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "01_eda_distribusi.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("[OK] Plot EDA disimpan: output/01_eda_distribusi.png")

    return df


def plot_wordcloud(df):
    print("\n--- Membuat Word Cloud HOAKS vs FAKTA ---")
    try:
        from wordcloud import WordCloud
    except ImportError:
        print("[WARN] wordcloud tidak terinstall — dilewati.")
        return

    text_hoaks = " ".join(df[df["label"] == 1]["teks_bersih"].fillna(""))
    text_fakta = " ".join(df[df["label"] == 0]["teks_bersih"].fillna(""))

    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    wc_hoaks = WordCloud(width=800, height=500, background_color="white", colormap="Reds", max_words=100, collocations=False).generate(text_hoaks if text_hoaks.strip() else "hoaks palsu")
    wc_fakta = WordCloud(width=800, height=500, background_color="white", colormap="Greens", max_words=100, collocations=False).generate(text_fakta if text_fakta.strip() else "fakta benar")

    axes[0].imshow(wc_hoaks, interpolation="bilinear")
    axes[0].axis("off")
    axes[0].set_title("KATA DOMINAN — HOAKS", fontsize=14, fontweight="bold", color="#e74c3c", pad=12)

    axes[1].imshow(wc_fakta, interpolation="bilinear")
    axes[1].axis("off")
    axes[1].set_title("KATA DOMINAN — FAKTA", fontsize=14, fontweight="bold", color="#27ae60", pad=12)

    plt.suptitle("JAGAFAKTA AI — Word Cloud Setelah Preprocessing NLP + Stemming PySastrawi", fontsize=12, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "07_wordcloud.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("[OK] Word Cloud disimpan: output/07_wordcloud.png")


# ─────────────────────────────────────────────
# STEP 3: FEATURE EXTRACTION (TF-IDF)
# ─────────────────────────────────────────────
def extract_features(df):
    print("\n" + "=" * 60)
    print("STEP 2: PREPROCESSING & FEATURE EXTRACTION (TF-IDF)")
    print("=" * 60)

    t0 = time.time()
    df["teks_bersih"] = df["teks"].apply(preprocess_text)
    print(f"Preprocessing selesai dalam {time.time() - t0:.1f} detik untuk {len(df)} sampel.")

    X = df["teks_bersih"].values
    y = df["label"].values

    X_train_val, X_test, y_train_val, y_test = train_test_split(X, y, test_size=0.15, random_state=42, stratify=y)
    X_train, X_val, y_train, y_val = train_test_split(X_train_val, y_train_val, test_size=0.176, random_state=42, stratify=y_train_val)

    print(f"Split Data: Train={len(X_train)}, Val={len(X_val)}, Test={len(X_test)}")

    vectorizer = TfidfVectorizer(ngram_range=(1, 2), max_features=3000, min_df=2, sublinear_tf=True)
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_val_tfidf   = vectorizer.transform(X_val)
    X_test_tfidf  = vectorizer.transform(X_test)

    print(f"Dimensi matriks TF-IDF training: {X_train_tfidf.shape}")
    return (X_train_tfidf, X_val_tfidf, X_test_tfidf, y_train, y_val, y_test, vectorizer)


def plot_top_features(vectorizer, X_train_tfidf, y_train):
    feature_names = np.array(vectorizer.get_feature_names_out())
    X_dense = X_train_tfidf.toarray()
    hoaks_mean = X_dense[y_train == 1].mean(axis=0)
    fakta_mean = X_dense[y_train == 0].mean(axis=0)

    top_n = 20
    hoaks_top_idx = hoaks_mean.argsort()[-top_n:][::-1]
    fakta_top_idx = fakta_mean.argsort()[-top_n:][::-1]

    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    axes[0].barh(feature_names[hoaks_top_idx][::-1], hoaks_mean[hoaks_top_idx][::-1], color="#e74c3c", edgecolor="black", linewidth=0.5, alpha=0.85)
    axes[0].set_title("Top 20 Fitur TF-IDF — Kelas HOAKS", fontsize=12, fontweight="bold", color="#c0392b")
    axes[0].set_xlabel("Rata-rata Bobot TF-IDF")
    axes[0].grid(axis="x", alpha=0.3)

    axes[1].barh(feature_names[fakta_top_idx][::-1], fakta_mean[fakta_top_idx][::-1], color="#2ecc71", edgecolor="black", linewidth=0.5, alpha=0.85)
    axes[1].set_title("Top 20 Fitur TF-IDF — Kelas FAKTA", fontsize=12, fontweight="bold", color="#27ae60")
    axes[1].set_xlabel("Rata-rata Bobot TF-IDF")
    axes[1].grid(axis="x", alpha=0.3)

    plt.suptitle("JAGAFAKTA AI — Feature Importance: Top 20 Kata per Kelas (TF-IDF)", fontsize=11, fontweight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "08_top_features.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("[OK] Top TF-IDF Features disimpan: output/08_top_features.png")


# ─────────────────────────────────────────────
# STEP 4: MODEL 5 — DEEP NEURAL NETWORK (MLP) (Week 10 DNN)
# ─────────────────────────────────────────────
class FakeNewsClassifierDNN(nn.Module):
    def __init__(self, input_dim: int):
        super().__init__()
        self.network = nn.Sequential(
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
        return self.network(x).squeeze(1)


def train_dnn(X_train_tfidf, y_train, X_val_tfidf, y_val):
    print("\n--- Melatih Model 5: Deep Neural Network / MLP (Week 10 DNN) ---")
    input_dim = X_train_tfidf.shape[1]
    X_tr = torch.FloatTensor(X_train_tfidf.toarray())
    y_tr = torch.FloatTensor(y_train.astype(float))
    X_vl = torch.FloatTensor(X_val_tfidf.toarray())
    y_vl = torch.FloatTensor(y_val.astype(float))

    train_dl = DataLoader(TensorDataset(X_tr, y_tr), batch_size=32, shuffle=True)
    model = FakeNewsClassifierDNN(input_dim)
    criterion = nn.BCELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)

    EPOCHS = 20
    history = {"train_loss": [], "val_loss": [], "train_acc": [], "val_acc": []}
    best_val_loss = float("inf")
    best_state = None

    for epoch in range(EPOCHS):
        model.train()
        ep_loss, ep_correct = 0.0, 0
        for xb, yb in train_dl:
            optimizer.zero_grad()
            pred = model(xb)
            loss = criterion(pred, yb)
            loss.backward()
            optimizer.step()
            ep_loss += loss.item() * len(xb)
            ep_correct += ((pred >= 0.5).float() == yb).sum().item()

        model.eval()
        with torch.no_grad():
            val_pred = model(X_vl)
            val_loss = criterion(val_pred, y_vl).item()
            val_acc  = ((val_pred >= 0.5).float() == y_vl).float().mean().item()

        train_loss = ep_loss / len(y_tr)
        train_acc  = ep_correct / len(y_tr)
        history["train_loss"].append(train_loss)
        history["val_loss"].append(val_loss)
        history["train_acc"].append(train_acc)
        history["val_acc"].append(val_acc)

        if val_loss < best_val_loss:
            best_val_loss = val_loss
            best_state = {k: v.clone() for k, v in model.state_dict().items()}

    model.load_state_dict(best_state)
    torch.save(model.state_dict(), os.path.join(OUTPUT_DIR, "best_dnn_model.pt"))

    # Plot DNN curves
    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    r = range(1, EPOCHS + 1)
    axes[0].plot(r, history["train_loss"], "b-o", markersize=3, label="Train Loss")
    axes[0].plot(r, history["val_loss"], "r-o", markersize=3, label="Val Loss")
    axes[0].set_title("DNN (MLP) — Loss per Epoch", fontweight="bold")
    axes[0].set_xlabel("Epoch"); axes[0].set_ylabel("BCE Loss")
    axes[0].legend(); axes[0].grid(alpha=0.3)

    axes[1].plot(r, [a*100 for a in history["train_acc"]], "b-o", markersize=3, label="Train Acc")
    axes[1].plot(r, [a*100 for a in history["val_acc"]], "r-o", markersize=3, label="Val Acc")
    axes[1].set_title("DNN (MLP) — Accuracy per Epoch", fontweight="bold")
    axes[1].set_xlabel("Epoch"); axes[1].set_ylabel("Accuracy (%)")
    axes[1].legend(); axes[1].grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "02_dnn_training_curve.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("[OK] Kurva training DNN disimpan: output/02_dnn_training_curve.png")
    return model


# ─────────────────────────────────────────────
# STEP 5: MODEL 6 — CONVOLUTIONAL NEURAL NETWORK (CNN) (Week 12)
# Arsitektur Sesuai Slide Week 12 (Dr. Deffa Rahadiyan):
# - Conv Layer (Filter K, kernel F, stride S, pad P) (Slide 15, 40, 45)
# - Max Pooling Layer (Slide 49-52)
# - Flatten Layer (Slide 53)
# - Fully Connected Layer (Slide 54-55) + Dropout
# ─────────────────────────────────────────────
class FakeNewsClassifierCNN(nn.Module):
    def __init__(self, input_dim: int):
        super().__init__()
        # Input: (Batch, 1, input_dim) -> TF-IDF feature sequence
        # Layer 1: Conv1D (filter=32, kernel=5, stride=1, padding=2) -> O = (W - 5 + 4)/1 + 1 = W
        self.conv1 = nn.Conv1d(in_channels=1, out_channels=32, kernel_size=5, stride=1, padding=2)
        self.bn1   = nn.BatchNorm1d(32)
        self.relu1 = nn.ReLU()
        # Max Pooling (kernel=2, stride=2) -> mereduksi dimensi spasial 50%
        self.pool1 = nn.MaxPool1d(kernel_size=2, stride=2)

        # Layer 2: Conv1D (filter=64, kernel=3, stride=1, padding=1)
        self.conv2 = nn.Conv1d(in_channels=32, out_channels=64, kernel_size=3, stride=1, padding=1)
        self.bn2   = nn.BatchNorm1d(64)
        self.relu2 = nn.ReLU()
        self.pool2 = nn.MaxPool1d(kernel_size=2, stride=2)

        # Hitung ukuran flatten setelah 2x MaxPool (reduksi 4x)
        self.flatten_dim = 64 * (input_dim // 4)

        # Layer 3: Flattening + Fully Connected Layers (Slide 53-55)
        self.flatten = nn.Flatten()
        self.fc1     = nn.Linear(self.flatten_dim, 64)
        self.relu3   = nn.ReLU()
        self.dropout = nn.Dropout(0.3)
        self.fc_out  = nn.Linear(64, 1)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        # x shape: (Batch, input_dim) -> reshape ke (Batch, 1, input_dim)
        x = x.unsqueeze(1)
        x = self.pool1(self.relu1(self.bn1(self.conv1(x))))
        x = self.pool2(self.relu2(self.bn2(self.conv2(x))))
        x = self.flatten(x)
        x = self.dropout(self.relu3(self.fc1(x)))
        out = self.sigmoid(self.fc_out(x))
        return out.squeeze(1)

    def extract_feature_maps(self, x):
        """Mengekstrak aktivasi filter konvolusi untuk visualisasi (Slide 26-28)"""
        x = x.unsqueeze(1)
        c1 = self.relu1(self.bn1(self.conv1(x)))
        p1 = self.pool1(c1)
        c2 = self.relu2(self.bn2(self.conv2(p1)))
        return c1.detach().cpu().numpy(), c2.detach().cpu().numpy()


def train_cnn(X_train_tfidf, y_train, X_val_tfidf, y_val):
    print("\n" + "=" * 60)
    print("STEP 4b: TRAINING CONVOLUTIONAL NEURAL NETWORK (CNN — Week 12)")
    print("Arsitektur: Conv1D(32, K=5) → MaxPool(2) → Conv1D(64, K=3) → MaxPool(2)")
    print("            → Flatten → FC(64) → Dropout(0.3) → FC(1, Sigmoid)")
    print("=" * 60)

    input_dim = X_train_tfidf.shape[1]
    X_tr = torch.FloatTensor(X_train_tfidf.toarray())
    y_tr = torch.FloatTensor(y_train.astype(float))
    X_vl = torch.FloatTensor(X_val_tfidf.toarray())
    y_vl = torch.FloatTensor(y_val.astype(float))

    train_dl = DataLoader(TensorDataset(X_tr, y_tr), batch_size=32, shuffle=True)
    model = FakeNewsClassifierCNN(input_dim)
    criterion = nn.BCELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)

    EPOCHS = 20
    history = {"train_loss": [], "val_loss": [], "train_acc": [], "val_acc": []}
    best_val_loss = float("inf")
    best_state = None

    t0 = time.time()
    for epoch in range(EPOCHS):
        model.train()
        ep_loss, ep_correct = 0.0, 0
        for xb, yb in train_dl:
            optimizer.zero_grad()
            pred = model(xb)
            loss = criterion(pred, yb)
            loss.backward()
            optimizer.step()
            ep_loss += loss.item() * len(xb)
            ep_correct += ((pred >= 0.5).float() == yb).sum().item()

        model.eval()
        with torch.no_grad():
            val_pred = model(X_vl)
            val_loss = criterion(val_pred, y_vl).item()
            val_acc  = ((val_pred >= 0.5).float() == y_vl).float().mean().item()

        train_loss = ep_loss / len(y_tr)
        train_acc  = ep_correct / len(y_tr)
        history["train_loss"].append(train_loss)
        history["val_loss"].append(val_loss)
        history["train_acc"].append(train_acc)
        history["val_acc"].append(val_acc)

        if val_loss < best_val_loss:
            best_val_loss = val_loss
            best_state = {k: v.clone() for k, v in model.state_dict().items()}

        if (epoch + 1) % 5 == 0:
            print(f"  [CNN Epoch {epoch+1:2d}/{EPOCHS}] Train Loss: {train_loss:.4f} | Train Acc: {train_acc:.4f} | Val Loss: {val_loss:.4f} | Val Acc: {val_acc:.4f}")

    print(f"Training CNN selesai dalam {time.time() - t0:.2f} detik.")
    model.load_state_dict(best_state)
    torch.save(model.state_dict(), os.path.join(OUTPUT_DIR, "best_cnn_model.pt"))
    print("[OK] Model CNN terbaik disimpan: output/best_cnn_model.pt")

    # Plot CNN Training Curves
    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    r = range(1, EPOCHS + 1)
    axes[0].plot(r, history["train_loss"], "m-o", markersize=3, label="CNN Train Loss")
    axes[0].plot(r, history["val_loss"], "c-o", markersize=3, label="CNN Val Loss")
    axes[0].set_title("CNN (Week 12) — Loss per Epoch", fontweight="bold")
    axes[0].set_xlabel("Epoch"); axes[0].set_ylabel("Binary Cross-Entropy Loss")
    axes[0].legend(); axes[0].grid(alpha=0.3)

    axes[1].plot(r, [a*100 for a in history["train_acc"]], "m-o", markersize=3, label="CNN Train Acc")
    axes[1].plot(r, [a*100 for a in history["val_acc"]], "c-o", markersize=3, label="CNN Val Acc")
    axes[1].set_title("CNN (Week 12) — Accuracy per Epoch", fontweight="bold")
    axes[1].set_xlabel("Epoch"); axes[1].set_ylabel("Accuracy (%)")
    axes[1].legend(); axes[1].grid(alpha=0.3)
    plt.suptitle("JAGAFAKTA AI — Convolutional Neural Network Training Dynamics (Week 12)", fontsize=13, fontweight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "10_cnn_training_curve.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("[OK] Kurva training CNN disimpan: output/10_cnn_training_curve.png")

    # Visualisasi Feature Maps (Slide 26-28)
    sample_tensor = X_vl[:1]
    c1_maps, c2_maps = model.extract_feature_maps(sample_tensor)
    fig, axes = plt.subplots(2, 4, figsize=(14, 6))
    for i in range(4):
        axes[0, i].plot(c1_maps[0, i, :100], color="#8e44ad")
        axes[0, i].set_title(f"Conv1D Filter #{i+1} (Layer 1)", fontsize=9, fontweight="bold")
        axes[0, i].grid(alpha=0.2)

        axes[1, i].plot(c2_maps[0, i, :50], color="#2980b9")
        axes[1, i].set_title(f"Conv1D Filter #{i+1} (Layer 2)", fontsize=9, fontweight="bold")
        axes[1, i].grid(alpha=0.2)

    plt.suptitle("JAGAFAKTA AI — Visualisasi Feature Maps Konvolusi (Week 12 CNN)", fontsize=12, fontweight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "11_cnn_filters_feature_maps.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("[OK] Visualisasi Feature Maps CNN disimpan: output/11_cnn_filters_feature_maps.png")

    return model


def predict_pytorch(model, X_tfidf):
    model.eval()
    with torch.no_grad():
        X_tensor = torch.FloatTensor(X_tfidf.toarray())
        probs = model(X_tensor).numpy()
        preds = (probs >= 0.5).astype(int)
    return preds, probs


# ─────────────────────────────────────────────
# STEP 6: TRAINING MODEL KLASIK (Week 9 & 10)
# ─────────────────────────────────────────────
def train_classical_models(X_train, X_val, y_train, y_val):
    print("\n" + "=" * 60)
    print("STEP 3: TRAINING MODEL KLASIK (Week 9 & Week 10)")
    print("        + 5-Fold Cross-Validation per Model")
    print("=" * 60)

    models_config = {
        "Naïve Bayes\n(Week 9)": MultinomialNB(alpha=1.0),
        "Logistic\nRegression\n(Week 10)": LogisticRegression(max_iter=1000, C=1.0, random_state=42),
        "SVM - Linear\nKernel (Week 10)": CalibratedClassifierCV(LinearSVC(C=1.0, max_iter=2000, random_state=42)),
        "Random Forest\n(Week 10)": RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1),
    }

    results = {}
    for name, clf in models_config.items():
        clean_name = name.replace("\n", " ").strip()
        print(f"\n--- Melatih Model: {clean_name} ---")
        t0 = time.time()
        clf.fit(X_train, y_train)
        train_time = time.time() - t0

        val_pred = clf.predict(X_val)
        val_proba = clf.predict_proba(X_val)[:, 1] if hasattr(clf, "predict_proba") else val_pred

        acc  = accuracy_score(y_val, val_pred)
        prec = precision_score(y_val, val_pred, zero_division=0)
        rec  = recall_score(y_val, val_pred, zero_division=0)
        f1   = f1_score(y_val, val_pred, zero_division=0)
        auc  = roc_auc_score(y_val, val_proba)

        cv_scores = cross_val_score(clf, X_train, y_train, cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42), scoring="f1")
        print(f"  5-Fold CV F1 : {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

        results[name] = {
            "clf": clf, "train_time": train_time,
            "val_acc": acc, "val_prec": prec, "val_rec": rec,
            "val_f1": f1, "val_auc": auc,
            "cv_mean": cv_scores.mean(), "cv_std": cv_scores.std(),
        }

    return results


# ─────────────────────────────────────────────
# STEP 7: EVALUASI LENGKAP 6 MODEL (Week 9, 10, 12)
# ─────────────────────────────────────────────
def evaluate_all_models(classical_results, dnn_model, cnn_model, X_test, y_test, vectorizer):
    print("\n" + "=" * 60)
    print("STEP 5: EVALUASI FINAL PADA DATA TEST — 6 MODEL TERLENGKAP")
    print("=" * 60)

    all_names   = []
    all_metrics = []
    all_preds   = {}
    all_probas  = {}

    # 1-4. Classical models
    for name, res in classical_results.items():
        clf   = res["clf"]
        pred  = clf.predict(X_test)
        proba = clf.predict_proba(X_test)[:, 1] if hasattr(clf, "predict_proba") else pred.astype(float)
        all_names.append(name)
        all_metrics.append({
            "Accuracy": accuracy_score(y_test, pred),
            "Precision": precision_score(y_test, pred, zero_division=0),
            "Recall": recall_score(y_test, pred, zero_division=0),
            "F1-Score": f1_score(y_test, pred, zero_division=0),
            "ROC-AUC": roc_auc_score(y_test, proba)
        })
        all_preds[name]  = pred
        all_probas[name] = proba

    # 5. DNN model (Week 10)
    dnn_pred, dnn_proba = predict_pytorch(dnn_model, X_test)
    dnn_name = "Deep Neural\nNetwork / MLP\n(Week 10 DNN)"
    all_names.append(dnn_name)
    all_metrics.append({
        "Accuracy": accuracy_score(y_test, dnn_pred),
        "Precision": precision_score(y_test, dnn_pred, zero_division=0),
        "Recall": recall_score(y_test, dnn_pred, zero_division=0),
        "F1-Score": f1_score(y_test, dnn_pred, zero_division=0),
        "ROC-AUC": roc_auc_score(y_test, dnn_proba)
    })
    all_preds[dnn_name]  = dnn_pred
    all_probas[dnn_name] = dnn_proba

    # 6. CNN model (Week 12)
    cnn_pred, cnn_proba = predict_pytorch(cnn_model, X_test)
    cnn_name = "Convolutional\nNeural Network\n(Week 12 CNN)"
    all_names.append(cnn_name)
    all_metrics.append({
        "Accuracy": accuracy_score(y_test, cnn_pred),
        "Precision": precision_score(y_test, cnn_pred, zero_division=0),
        "Recall": recall_score(y_test, cnn_pred, zero_division=0),
        "F1-Score": f1_score(y_test, cnn_pred, zero_division=0),
        "ROC-AUC": roc_auc_score(y_test, cnn_proba)
    })
    all_preds[cnn_name]  = cnn_pred
    all_probas[cnn_name] = cnn_proba

    # Cetak Tabel Komparasi 6 Model
    print("\n╔════════════════════════════════════════════════════════════════════════════════╗")
    print("║            TABEL KOMPARASI PERFORMA 6 MODEL — JAGAFAKTA AI                     ║")
    print("╠═════════════════════════════╦══════════╦═══════════╦════════╦══════════╦═══════════╣")
    print("║ Model                       ║ Accuracy ║ Precision ║ Recall ║ F1-Score ║  ROC-AUC  ║")
    print("╠═════════════════════════════╬══════════╬═══════════╬════════╬══════════╬═══════════╣")
    rows_for_csv = []
    for name, m in zip(all_names, all_metrics):
        clean = name.replace("\n", " ").strip()
        print(f"║ {clean:<27} ║   {m['Accuracy']:.4f} ║    {m['Precision']:.4f} ║ {m['Recall']:.4f} ║   {m['F1-Score']:.4f} ║    {m['ROC-AUC']:.4f} ║")
        rows_for_csv.append({
            "Model": clean, "Accuracy": round(m["Accuracy"], 4),
            "Precision": round(m["Precision"], 4), "Recall": round(m["Recall"], 4),
            "F1-Score": round(m["F1-Score"], 4), "ROC-AUC": round(m["ROC-AUC"], 4),
        })
    print("╚═════════════════════════════╩══════════╩═══════════╩════════╩══════════╩═══════════╝")

    pd.DataFrame(rows_for_csv).to_csv(os.path.join(OUTPUT_DIR, "hasil_komparasi_model.csv"), index=False)
    print("\n[OK] Tabel CSV 6 model disimpan: output/hasil_komparasi_model.csv")

    # Plot 1: Bar Chart Komparasi 6 Model
    fig, ax = plt.subplots(figsize=(15, 6))
    metrics_to_plot = ["Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC"]
    x = np.arange(len(all_names))
    width = 0.14
    colors = ["#3498db", "#2ecc71", "#e74c3c", "#f39c12", "#9b59b6"]

    for i, (metric, color) in enumerate(zip(metrics_to_plot, colors)):
        vals = [m[metric] for m in all_metrics]
        bars = ax.bar(x + i * width, vals, width, label=metric, color=color, alpha=0.85, edgecolor="black", linewidth=0.5)
        for bar, v in zip(bars, vals):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.005, f"{v:.3f}", ha="center", va="bottom", fontsize=6.5, rotation=90)

    ax.set_xticks(x + width * 2)
    ax.set_xticklabels([n.replace("\n", "\n") for n in all_names], fontsize=8)
    ax.set_ylim(0, 1.15)
    ax.set_ylabel("Skor Metrik")
    ax.set_title("JAGAFAKTA AI — Komparasi 6 Model Klasifikasi Fake News (Termasuk Week 12 CNN)", fontsize=11, fontweight="bold")
    ax.legend(loc="upper right")
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "03_komparasi_metrik.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("[OK] Grafik komparasi 6 model disimpan: output/03_komparasi_metrik.png")

    # Plot 2: Confusion Matrices (6 subplots)
    fig, axes = plt.subplots(1, 6, figsize=(24, 4))
    for ax, (name, pred) in zip(axes, all_preds.items()):
        cm = confusion_matrix(y_test, pred)
        disp = ConfusionMatrixDisplay(cm, display_labels=["FAKTA", "HOAKS"])
        disp.plot(ax=ax, colorbar=False, cmap="Blues")
        ax.set_title(name.replace("\n", " "), fontsize=7.5, fontweight="bold")
        ax.set_xlabel("Prediksi", fontsize=7); ax.set_ylabel("Aktual", fontsize=7)

    plt.suptitle("JAGAFAKTA AI — Confusion Matrix Semua 6 Model (Week 9, 10 & 12)", fontsize=12, fontweight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "04_confusion_matrices.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("[OK] Confusion Matrices disimpan: output/04_confusion_matrices.png")

    # Plot 3: ROC Curves (6 model)
    fig, ax = plt.subplots(figsize=(9, 6))
    colors_roc = ["#3498db", "#2ecc71", "#e74c3c", "#f39c12", "#9b59b6", "#1abc9c"]
    for (name, proba), color in zip(all_probas.items(), colors_roc):
        fpr, tpr, _ = roc_curve(y_test, proba)
        auc = roc_auc_score(y_test, proba)
        ax.plot(fpr, tpr, color=color, linewidth=2, label=f"{name.replace(chr(10), ' ')} (AUC={auc:.3f})")

    ax.plot([0, 1], [0, 1], "k--", linewidth=1, label="Random")
    ax.set_xlabel("False Positive Rate"); ax.set_ylabel("True Positive Rate")
    ax.set_title("JAGAFAKTA AI — Kurva ROC 6 Model", fontsize=12, fontweight="bold")
    ax.legend(fontsize=7.5); ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "05_roc_curves.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("[OK] Kurva ROC disimpan: output/05_roc_curves.png")

    # Plot 4: F1 Ranking
    names_clean = [n.replace("\n", " ").strip() for n in all_names]
    f1_scores = [m["F1-Score"] for m in all_metrics]
    sorted_data = sorted(zip(f1_scores, names_clean), reverse=True)
    f1_sorted, names_sorted = zip(*sorted_data)

    fig, ax = plt.subplots(figsize=(10, 5))
    bar_colors = ["#e74c3c" if i == 0 else "#3498db" for i in range(len(f1_sorted))]
    bars = ax.barh(names_sorted, f1_sorted, color=bar_colors, edgecolor="black", linewidth=0.6)
    for bar, val in zip(bars, f1_sorted):
        ax.text(bar.get_width() + 0.005, bar.get_y() + bar.get_height()/2, f"{val:.4f}", va="center", fontweight="bold")
    ax.set_xlim(0, 1.1)
    ax.set_xlabel("F1-Score")
    ax.set_title("JAGAFAKTA AI — Ranking 6 Model Berdasarkan F1-Score", fontsize=11, fontweight="bold")
    ax.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "06_f1_ranking.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("[OK] Ranking F1-Score disimpan: output/06_f1_ranking.png")

    # Plot 5: Precision-Recall Curves
    fig, ax = plt.subplots(figsize=(9, 7))
    for (name, proba), color in zip(all_probas.items(), colors_roc):
        precision, recall, _ = precision_recall_curve(y_test, proba)
        ap = average_precision_score(y_test, proba)
        ax.plot(recall, precision, color=color, linewidth=2, label=f"{name.replace(chr(10), ' ')} (AP={ap:.3f})")

    ax.axhline(y=y_test.mean(), color="gray", linestyle="--", linewidth=1, label=f"Baseline ({y_test.mean():.2f})")
    ax.set_xlabel("Recall", fontsize=12); ax.set_ylabel("Precision", fontsize=12)
    ax.set_title("JAGAFAKTA AI — Kurva Precision-Recall 6 Model", fontsize=11, fontweight="bold")
    ax.legend(fontsize=7.5, loc="lower left"); ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "09_pr_curves.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("[OK] Precision-Recall Curves disimpan: output/09_pr_curves.png")

    return all_metrics, all_names


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────
def main():
    print("\n" + "🔍 " * 20)
    print("JAGAFAKTA AI — Pipeline 6 Model Klasifikasi Hoaks Indonesia")
    print("Mata Kuliah: Artificial Intelligence | Dosen: Dr. Deffa Rahadiyan, S.Si.")
    print("Materi: Week 9 (Bayes), Week 10 (ML & DNN), Week 12 (CNN)")
    print("🔍 " * 20 + "\n")

    df = load_dataset()
    (X_train_tfidf, X_val_tfidf, X_test_tfidf, y_train, y_val, y_test, vectorizer) = extract_features(df)

    plot_wordcloud(df)
    plot_top_features(vectorizer, X_train_tfidf, y_train)

    classical_results = train_classical_models(X_train_tfidf, X_val_tfidf, y_train, y_val)
    dnn_model = train_dnn(X_train_tfidf, y_train, X_val_tfidf, y_val)
    cnn_model = train_cnn(X_train_tfidf, y_train, X_val_tfidf, y_val)

    evaluate_all_models(classical_results, dnn_model, cnn_model, X_test_tfidf, y_test, vectorizer)

    print("\n" + "🎯 " * 20)
    print("PIPELINE SELESAI LENGKAP! Seluruh 11 file output tersimpan di: ml_experiment/output/")
    for f in sorted(os.listdir(OUTPUT_DIR)):
        size = os.path.getsize(os.path.join(OUTPUT_DIR, f))
        print(f"  📄 {f:<35} ({size/1024:.1f} KB)")
    print("🎯 " * 20)


if __name__ == "__main__":
    main()
