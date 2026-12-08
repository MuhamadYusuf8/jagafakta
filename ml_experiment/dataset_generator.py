"""
==============================================================
JAGAFAKTA AI - Dataset Generator v2 (Realistic + Noisy)
Mata Kuliah: Artificial Intelligence
Dataset: Berita Hoaks & Fakta Bahasa Indonesia

Perbaikan v2:
- Lebih banyak template dengan gaya bahasa bervariasi
- Hard-cases: hoaks dengan gaya formal & fakta dengan gaya informal
- Injeksi noise & ambiguitas linguistik
- Distribusi kosakata yang lebih alami
==============================================================
"""

import pandas as pd
import random
import os

random.seed(42)

# ===== KATA & FRASA HOAKS =====
KATA_URGENCY = [
    "SEGERA SEBARKAN!", "VIRAL SEKARANG!", "DARURAT!", "BAHAYA!!!",
    "JANGAN TERLEWAT!", "SEBARKAN SEBELUM DIHAPUS!",
    "BREAKING NEWS PENTING!", "HARUS TAHU!", "WAJIB BACA!",
    "PERINGATAN KERAS!", "RAHASIA TERBONGKAR!", "WASPADA!",
    "INFO BOCOR!", "BERITA MENCENGANGKAN!", "JANGAN SAMPAI TERLAMBAT!",
]

KATA_AUTHORITY_FAKE = [
    "menurut WHO", "kata dokter senior ternama", "pemerintah menyembunyikan",
    "ilmuwan NASA mengungkap", "informasi dari dalam istana",
    "Kemenkes mengakui diam-diam", "data rahasia Badan Intelijen",
    "peneliti Harvard membuktikan", "mantan pejabat tinggi membocorkan",
    "dokter spesialis terkemuka memperingatkan", "menurut sumber terpercaya",
    "katanya sudah dikonfirmasi oleh ahli", "beredar di kalangan dokter",
]

KATA_CONSPIRACY = [
    "agenda terselubung", "konspirasi global", "elit dunia mengendalikan",
    "ini semua sudah direncanakan", "chip vaksin untuk memantau kita",
    "Bill Gates dalang di balik ini", "penjajahan digital dimulai",
    "5G senjata biologis tersembunyi", "depopulasi manusia dimulai",
    "media mainstream berbohong tentang ini", "pemerintah tutup-tutupi fakta ini",
    "kebenaran yang sengaja disembunyikan",
]

# Hard-case hoaks: menggunakan gaya formal/netral untuk mengelabui
HOAKS_HARD_CASES = [
    "Berdasarkan hasil penelitian terbaru, kandungan dalam vaksin COVID terbukti mengandung partikel logam berat yang berbahaya bagi sistem saraf.",
    "Dokter spesialis neurologi menemukan bahwa penggunaan masker lebih dari 2 jam menyebabkan kerusakan otak akibat kekurangan oksigen.",
    "Data dari laboratorium independen menunjukkan bahwa air mineral dalam botol plastik mengandung bahan karsinogen yang diizinkan pemerintah.",
    "Penelitian peer-reviewed mengungkap bahwa radiasi WiFi dapat merusak DNA sel-sel tubuh manusia dalam jangka panjang.",
    "Menurut analisis ekonomi terbaru, pemerintah sedang mempersiapkan penghapusan uang tunai dan beralih ke mata uang digital paksa.",
    "Sumber dari dalam Kemenkes menyebut bahwa data kematian COVID yang sebenarnya 10 kali lebih tinggi dari angka resmi yang diumumkan.",
]

# Hard-case fakta: menggunakan gaya informal agar model tidak terlalu mudah mengklasifikasi
FAKTA_HARD_CASES = [
    "Kata BPOM sih, vaksin yang beredar udah aman dan udah lewat uji klinis yang ketat selama berbulan-bulan.",
    "Update dari Kemendikbud: tahun ajaran baru bakal ada kurikulum Merdeka Belajar yang lebih fleksibel buat siswa.",
    "Nah, menurut Bank Indonesia, inflasi bulan ini masih terkendali di angka yang wajar meskipun ada tekanan global.",
    "Pemerintah buka program KUR bunga rendah lagi nih buat para pelaku UMKM, bisa diakses lewat bank-bank BUMN.",
    "BNPB laporin kalau jumlah korban bencana alam tahun ini berhasil diturunkan berkat sistem peringatan dini yang baru.",
    "Mahkamah Konstitusi akhirnya putuskan kalau pengujian UU Pemilu boleh dilanjutkan setelah sidang panjang.",
]

TOPIK_HOAKS_VARIATIF = [
    ("vaksin", "vaksin COVID mengandung chip pelacak yang disuntikkan ke tubuh manusia untuk dipantau pemerintah global"),
    ("kesehatan", "minum air hangat dengan lemon dapat membunuh virus corona secara total tanpa butuh vaksin"),
    ("politik", "presiden mundur diam-diam dari jabatannya dan ini sengaja disembunyikan dari masyarakat"),
    ("ekonomi", "pemerintah akan blokir rekening bank nasabah yang menyimpan uang lebih dari 50 juta rupiah"),
    ("bencana", "gunung Merapi diprediksi akan meletus dahsyat minggu depan oleh lembaga vulkanologi internasional"),
    ("teknologi", "sinyal 5G sengaja dirancang untuk melemahkan sistem imun manusia secara perlahan"),
    ("agama", "masjid-masjid di Indonesia akan dihancurkan paksa oleh kebijakan pemerintah baru"),
    ("pendidikan", "ijazah dari universitas swasta tidak akan diakui mulai tahun depan karena peraturan baru"),
    ("kesehatan", "bawang putih mentah yang dimakan setiap hari bisa menyembuhkan diabetes dan kanker selamanya"),
    ("keuangan", "BRI memberikan bantuan dana tunai 25 juta rupiah untuk semua nasabah aktif cukup daftar online"),
    ("militer", "pasukan asing China diam-diam sudah mendarat di pulau-pulau terluar Natuna"),
    ("agama", "pemerintah resmi melarang azan dikumandangkan di seluruh wilayah Indonesia"),
    ("teknologi", "WhatsApp akan mulai mengenakan biaya berlangganan sebesar 50 ribu rupiah per bulan"),
    ("kesehatan", "mie instan menyebabkan usus plastik jika dimakan tiga hari berturut-turut tanpa jeda"),
    ("politik", "pemilu akan dibatalkan dan pemerintahan akan diperpanjang tanpa pemungutan suara"),
    ("kesehatan", "obat generik di apotek sengaja diformulasi untuk membuat ketergantungan jangka panjang"),
    ("bencana", "tsunami setinggi 50 meter diprediksi akan menghantam Jakarta dalam waktu 24 jam ke depan"),
    ("kesehatan", "vaksin flu musiman menyebabkan autism pada anak di bawah 5 tahun menurut penelitian tersembunyi"),
    ("keuangan", "bitcoin akan menggantikan rupiah sebagai mata uang resmi Indonesia dalam waktu dekat"),
    ("kesehatan", "ponsel smartphone menyebabkan tumor otak karena paparan radiasi elektromagnetik yang berbahaya"),
]

TOPIK_FAKTA_VARIATIF = [
    ("vaksin", "BPOM telah memberikan izin penggunaan darurat vaksin COVID setelah melalui uji klinis tiga fase yang ketat"),
    ("kesehatan", "Kementerian Kesehatan mengumumkan program imunisasi nasional untuk anak usia sekolah dasar"),
    ("politik", "DPR RI mengesahkan undang-undang baru tentang perlindungan data pribadi untuk warga negara"),
    ("ekonomi", "Bank Indonesia mempertahankan suku bunga acuan di level 5,75 persen untuk menjaga stabilitas"),
    ("bencana", "BPBD melaporkan banjir di wilayah Jabodetabek akibat curah hujan tinggi yang melebihi normal"),
    ("teknologi", "Pemerintah meluncurkan program digitalisasi UMKM untuk mendukung 10 juta pelaku usaha kecil"),
    ("agama", "Kementerian Agama membuka pendaftaran haji reguler untuk musim haji tahun berikutnya"),
    ("pendidikan", "Kemendikbud meluncurkan program beasiswa LPDP untuk mahasiswa berprestasi dari keluarga kurang mampu"),
    ("kesehatan", "Penelitian medis menunjukkan olahraga 30 menit per hari menurunkan risiko penyakit jantung secara signifikan"),
    ("politik", "Mahkamah Konstitusi menerima gugatan uji materi undang-undang pemilu untuk diperiksa lebih lanjut"),
    ("keuangan", "OJK mengeluarkan peraturan baru tentang perlindungan konsumen layanan keuangan digital fintech"),
    ("kesehatan", "WHO merekomendasikan pola makan sehat dengan konsumsi sayur dan buah minimal 400 gram setiap hari"),
    ("militer", "TNI AU menerima hibah pesawat tempur F-16 tambahan dari Amerika Serikat melalui program FMS"),
    ("agama", "Forum Kerukunan Umat Beragama mengadakan dialog antaragama tahunan untuk memperkuat toleransi"),
    ("teknologi", "Starlink mendapat izin beroperasi di Indonesia setelah memenuhi persyaratan teknis dari KOMINFO"),
    ("kesehatan", "Studi ilmiah menunjukkan konsumsi serat tinggi dari buah dan sayuran menjaga kesehatan usus"),
    ("keuangan", "Pemerintah membuka program KUR dengan bunga 6 persen per tahun khusus untuk pelaku UMKM"),
    ("politik", "Sidang kabinet terbaru membahas rencana percepatan pemindahan ibu kota ke Nusantara Kalimantan"),
    ("bencana", "Palang Merah Indonesia mendistribusikan bantuan logistik ke korban gempa bumi di Sulawesi Tengah"),
    ("kesehatan", "Peneliti lokal berhasil mengembangkan metode deteksi dini kanker serviks berbasis kecerdasan buatan"),
]

TEMPLATE_HOAKS = [
    # Urgency + klaim eksplisit
    "{urgency} {klaim}!!! Sudah terbukti!!! {authority} bahwa ini benar. {conspiracy}. Sebarkan kepada keluarga dan teman-temanmu sebelum informasi ini dihapus!!!",
    # Breaking format
    "BREAKING!!! {urgency} {klaim}. {authority}. Jangan percaya media mainstream yang menyembunyikan ini! {conspiracy}. SHARE SEKARANG!!!",
    # Tersembunyi oleh pemerintah
    "INFO PENTING yang disembunyikan pemerintah: {klaim}. {authority} sudah membuktikan ini tapi diblokir media! {urgency}",
    # Teman/perhatian
    "Teman-teman mohon perhatian!!! {klaim}. {authority}. {urgency} Tolong sebarkan agar semua orang tahu!!!",
    # Singkat padat
    "{klaim}. {conspiracy}. {authority}. JANGAN DIAM SAJA! {urgency}",
    # Viral
    "VIRAL!!! {klaim}. Sudah dikonfirmasi {authority}. {urgency} Ini fakta yang disembunyikan oleh mereka!",
    # Waspada
    "WASPADA!!! {klaim}. {authority} sudah membuktikan ini secara ilmiah. {conspiracy}. {urgency}",
    # Narasi konspirasi kuat
    "Jangan mau dibodohi! {klaim}. {conspiracy}. {authority} diam-diam membenarkan ini. SEBARKAN SEBELUM DIHAPUS!",
]

TEMPLATE_FAKTA = [
    # Formal resmi
    "{sumber} melaporkan bahwa {klaim}. Hal ini disampaikan dalam konferensi pers resmi yang dihadiri wartawan dari berbagai media nasional.",
    # Berdasarkan data
    "Berdasarkan data resmi {sumber}, {klaim}. Kebijakan ini mulai berlaku setelah melalui proses legislasi yang panjang dan demokratis.",
    # Pengumuman resmi
    "{sumber} mengumumkan bahwa {klaim}. Informasi ini dapat diverifikasi melalui situs web resmi instansi terkait.",
    # Rilis pers
    "Dalam rilis pers terbaru, {sumber} menyatakan bahwa {klaim}. Para ahli di bidang ini menyambut positif langkah tersebut.",
    # Data survei
    "Data dari {sumber} menunjukkan bahwa {klaim}. Angka ini diperoleh dari survei nasional yang melibatkan ribuan responden.",
    # Konfirmasi pejabat
    "Pejabat {sumber} mengonfirmasi bahwa {klaim}. Pernyataan resmi ini disampaikan melalui kanal komunikasi resmi pemerintah.",
    # Laporan tahunan
    "{sumber} dalam laporan tahunannya mencatat bahwa {klaim}. Temuan ini relevan dengan upaya pembangunan nasional berkelanjutan.",
    # Penelitian ilmiah
    "Penelitian yang dipublikasikan oleh {sumber} membuktikan bahwa {klaim}. Metode penelitian telah melewati proses review ilmiah ketat.",
]

SUMBER_KREDIBEL = [
    "Kementerian Kesehatan RI", "BPOM RI", "Bank Indonesia", "Kominfo RI",
    "BNPB", "BPS RI", "BPBD Nasional", "Kemendikbud RI", "Polri", "TNI",
    "WHO Indonesia", "UNICEF Indonesia", "KPU RI", "Mahkamah Konstitusi RI",
    "Kementerian Keuangan RI", "OJK", "Kemenag RI", "BMKG",
]

def add_noise_to_text(text: str, noise_level: float = 0.15) -> str:
    """Tambahkan noise linguistik untuk membuat dataset lebih realistis."""
    if random.random() > noise_level:
        return text
    
    noises = [
        lambda t: t.replace(".", ". Mohon diperhatikan."),
        lambda t: "FYI: " + t,
        lambda t: t + " (sumber terpercaya)",
        lambda t: t.replace(",", " -"),
        lambda t: "INFO: " + t,
        lambda t: t + " Semoga bermanfaat.",
        lambda t: t.lower(),  # kadang semua lowercase
    ]
    return random.choice(noises)(text)


def generate_hoaks_text() -> str:
    # 15% chance gunakan hard case hoaks (formal style)
    if random.random() < 0.15:
        text = random.choice(HOAKS_HARD_CASES)
        return add_noise_to_text(text, noise_level=0.3)
    
    topik, klaim = random.choice(TOPIK_HOAKS_VARIATIF)
    template = random.choice(TEMPLATE_HOAKS)
    text = template.format(
        urgency=random.choice(KATA_URGENCY),
        klaim=klaim,
        authority=random.choice(KATA_AUTHORITY_FAKE),
        conspiracy=random.choice(KATA_CONSPIRACY),
    )
    return add_noise_to_text(text, noise_level=0.1)


def generate_fakta_text() -> str:
    # 15% chance gunakan hard case fakta (informal style)
    if random.random() < 0.15:
        text = random.choice(FAKTA_HARD_CASES)
        return add_noise_to_text(text, noise_level=0.2)
    
    topik, klaim = random.choice(TOPIK_FAKTA_VARIATIF)
    template = random.choice(TEMPLATE_FAKTA)
    text = template.format(
        sumber=random.choice(SUMBER_KREDIBEL),
        klaim=klaim,
    )
    return add_noise_to_text(text, noise_level=0.1)


def generate_dataset(n_hoaks: int = 700, n_fakta: int = 700):
    data = []
    
    hoaks_topics = [t for t, _ in TOPIK_HOAKS_VARIATIF]
    fakta_topics = [t for t, _ in TOPIK_FAKTA_VARIATIF]
    
    for i in range(n_hoaks):
        teks = generate_hoaks_text()
        topik = random.choice(hoaks_topics)
        data.append({"id": f"H{i+1:04d}", "teks": teks, "topik": topik, "label": 1, "label_teks": "HOAKS"})
    
    for i in range(n_fakta):
        teks = generate_fakta_text()
        topik = random.choice(fakta_topics)
        data.append({"id": f"F{i+1:04d}", "teks": teks, "topik": topik, "label": 0, "label_teks": "FAKTA"})
    
    random.shuffle(data)
    return pd.DataFrame(data)


if __name__ == "__main__":
    OUT_DIR = os.path.dirname(os.path.abspath(__file__))
    
    print("=" * 60)
    print("JAGAFAKTA AI - Dataset Generator v2 (Realistic + Noisy)")
    print("Generating dataset hoaks & fakta Indonesia...")
    print("=" * 60)
    
    df = generate_dataset(n_hoaks=700, n_fakta=700)
    
    output_path = os.path.join(OUT_DIR, "dataset_hoaks_indonesia.csv")
    df.to_csv(output_path, index=False, encoding="utf-8-sig")
    
    print(f"\nDataset berhasil dibuat!")
    print(f"Total sampel      : {len(df)}")
    print(f"Jumlah HOAKS      : {len(df[df['label'] == 1])}")
    print(f"Jumlah FAKTA      : {len(df[df['label'] == 0])}")
    print(f"Panjang rata-rata : {df['teks'].str.len().mean():.0f} karakter")
    print(f"\nContoh teks HOAKS:")
    print(df[df['label'] == 1]['teks'].iloc[0][:220])
    print(f"\nContoh HARD CASE (formal style hoaks):")
    for t in df[df['label'] == 1]['teks']:
        if 'penelitian' in t.lower() and 'sebarkan' not in t.lower():
            print(t[:200]); break
    print(f"\nFile disimpan di: {output_path}")
