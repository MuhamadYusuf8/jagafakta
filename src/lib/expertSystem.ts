/**
 * ============================================================
 * JAGAFAKTA AI — Expert System: Hoax DNA Rule Engine
 * Mata Kuliah: Artificial Intelligence | Week 6 — Expert System
 * Dosen: Dr. Deffa Rahadiyan, S.Si.
 *
 * ARSITEKTUR EXPERT SYSTEM (Slide Week 6):
 *   Knowledge Base  : Aturan IF-THEN deteksi pola manipulasi hoaks
 *   Working Memory  : Teks input yang sedang dianalisis
 *   Inference Engine: Forward Chaining — data-driven dari fakta ke kesimpulan
 *   Explanation     : Setiap pola yang terpicu disertai justifikasi (CF %)
 *
 * METODE INFERENSI: Forward Chaining (Slide Week 6, Slide 33-36)
 *   Dimulai dari FAKTA AWAL (teks input) → dicocokkan dengan kondisi aturan
 *   → menghasilkan KESIMPULAN (pola manipulasi yang terdeteksi)
 *
 * CERTAINTY FACTOR (CF): Slide Week 6
 *   Setiap aturan memiliki bobot keyakinan (0-100)
 *   Kombinasi CF: CF_combined = CF1 + CF2 × (1 - CF1)
 * ============================================================
 */

import type { HoaxDNAItem, HoaxDNAPattern } from "@/types";

// ─────────────────────────────────────────────────────────────
// KNOWLEDGE BASE — Basis Aturan IF-THEN (Week 6, Slide 7-10)
// Setiap aturan terdiri dari:
//   conditions: Daftar kondisi yang diperiksa pada teks (AND logic)
//   pattern   : Pola manipulasi yang disimpulkan jika kondisi terpenuhi
//   cf_base   : Certainty Factor dasar aturan ini (0-100)
//   explanation: Penjelasan mengapa pola ini terpicu
// ─────────────────────────────────────────────────────────────
interface Rule {
  id: string;
  conditions: Array<(text: string, tokens: string[]) => boolean>;
  pattern: HoaxDNAPattern;
  cf_base: number;
  explanation: string;
}

const KNOWLEDGE_BASE: Rule[] = [
  // ── RULE 1: URGENCY ──────────────────────────────────────
  // IF teks mengandung kata urgensi ekstrem AND banyak tanda seru
  // THEN pola URGENCY terdeteksi (CF = 90)
  {
    id: "R1_URGENCY_STRONG",
    conditions: [
      (text) => /segera|darurat|sebarkan|viral(?:kan)?|breaking|jangan sampai|wajib baca|harus tahu/i.test(text),
      (text) => (text.match(/!/g) || []).length >= 2,
    ],
    pattern: "URGENCY",
    cf_base: 90,
    explanation: 'Teks menggunakan kata urgensi ("SEGERA!", "VIRAL!") dengan banyak tanda seru untuk memaksa pembaca menyebarkan tanpa verifikasi.',
  },
  {
    id: "R2_URGENCY_MODERATE",
    conditions: [
      (text) => /sebelum dihapus|akan diblokir|jangan sampai telat|bagikan ke semua|forward/i.test(text),
    ],
    pattern: "URGENCY",
    cf_base: 75,
    explanation: 'Frasa "sebelum dihapus" atau "forward ke semua" menciptakan urgensi buatan yang mendorong penyebaran masif tanpa cek fakta.',
  },

  // ── RULE 2: AUTHORITY_FAKE ───────────────────────────────
  // IF teks mengklaim otoritas tanpa bukti terverifikasi
  // THEN AUTHORITY_FAKE (CF = 85)
  {
    id: "R3_AUTHORITY_FAKE_OFFICIAL",
    conditions: [
      (text) => /(?:menurut|kata|diakui|dibocorkan|diungkap)\s+(?:dokter|professor|ilmuwan|peneliti|pejabat|jenderal|menteri)/i.test(text),
      (text) => !/resmi|konferensi pers|siaran pers|\.go\.id|kompas|tempo|detik/i.test(text),
    ],
    pattern: "AUTHORITY_FAKE",
    cf_base: 85,
    explanation: "Mengklaim pernyataan dari figur otoritas (dokter, pejabat) tanpa menyertakan sumber resmi yang dapat diverifikasi.",
  },
  {
    id: "R4_AUTHORITY_FAKE_INSTITUTION",
    conditions: [
      (text) => /(?:WHO|Kemenkes|BPOM|NASA|Harvard|CDC)\s+(?:mengakui|membuktikan|menyembunyikan|bocorkan)/i.test(text),
      (text) => !/resmi|press release|siaran pers|gov|\.int/i.test(text),
    ],
    pattern: "AUTHORITY_FAKE",
    cf_base: 88,
    explanation: "Mencatut nama institusi terpercaya (WHO, Kemenkes, BPOM) untuk memberikan kredibilitas palsu pada klaim yang tidak terverifikasi.",
  },

  // ── RULE 3: EMOTIONAL_MANIPULATION ──────────────────────
  // IF teks memainkan emosi negatif ekstrem (takut/marah/kasihan)
  // THEN EMOTIONAL_MANIPULATION (CF = 80)
  {
    id: "R5_EMOTIONAL_FEAR",
    conditions: [
      (text) => /(?:bahaya|mematikan|racun|meninggal|korban|waspada|hati-hati)\s+\w+/i.test(text),
      (text) => /keluarga|anak|bayi|ibu|bapak|orang tua/i.test(text),
    ],
    pattern: "EMOTIONAL_MANIPULATION",
    cf_base: 78,
    explanation: "Mengombinasikan kata ancaman dengan target emosional (keluarga, anak) untuk memicu rasa takut dan mendorong penyebaran impulsif.",
  },
  {
    id: "R6_EMOTIONAL_ANGER",
    conditions: [
      (text) => /(?:bangkitlah|lawan|tolak|hentikan|jangan mau dibodohi|jangan percaya)/i.test(text),
      (text) => /pemerintah|mereka|elit|penguasa|kapitalis/i.test(text),
    ],
    pattern: "EMOTIONAL_MANIPULATION",
    cf_base: 72,
    explanation: "Menggunakan retorika kebencian terhadap kelompok tertentu (pemerintah, elit) untuk memancing amarah dan keberpihakan emosional.",
  },

  // ── RULE 4: CONSPIRACY ───────────────────────────────────
  // IF teks mengandung narasi konspirasi tanpa bukti
  // THEN CONSPIRACY (CF = 82)
  {
    id: "R7_CONSPIRACY_GLOBAL",
    conditions: [
      (text) => /(?:konspirasi|agenda|new world order|illuminati|shadow government|depopulasi|chip vaksin)/i.test(text),
    ],
    pattern: "CONSPIRACY",
    cf_base: 88,
    explanation: "Mengandung narasi konspirasi global yang tidak memiliki bukti empiris dan bertujuan menanamkan ketidakpercayaan sistemik.",
  },
  {
    id: "R8_CONSPIRACY_HIDDEN",
    conditions: [
      (text) => /(?:disembunyikan|ditutup-tutupi|dirahasiakan|yang sebenarnya|fakta tersembunyi|kebenaran yang)/i.test(text),
      (text) => /(?:media|pemerintah|mereka|elit)/i.test(text),
    ],
    pattern: "CONSPIRACY",
    cf_base: 76,
    explanation: 'Narasi "kebenaran yang disembunyikan media/pemerintah" merupakan pola klasik disinformasi untuk mendiskreditkan sumber faktual.',
  },

  // ── RULE 5: FABRICATED_DATA ──────────────────────────────
  // IF teks menyebut angka/statistik spesifik tanpa sumber
  // THEN FABRICATED_DATA (CF = 70)
  {
    id: "R9_FABRICATED_DATA",
    conditions: [
      (text) => /\d+(?:[.,]\d+)?\s*(?:%|persen|ribu|juta|miliar|kasus|korban|meninggal)/i.test(text),
      (text) => !/(?:menurut|data|laporan|sumber|berdasarkan)\s+\w+/i.test(text),
    ],
    pattern: "FABRICATED_DATA",
    cf_base: 65,
    explanation: "Menyebut angka/statistik spesifik tanpa menyebutkan sumber atau metodologi pengumpulan data yang dapat diverifikasi.",
  },

  // ── RULE 6: CLICKBAIT ────────────────────────────────────
  // IF judul/kalimat pertama sangat sensasional tanpa substansi
  // THEN CLICKBAIT (CF = 72)
  {
    id: "R10_CLICKBAIT",
    conditions: [
      (text) => /(?:mengejutkan|mencengangkan|bikin geleng kepala|luar biasa|heboh|gempar|menggemparkan)/i.test(text),
      (text, tokens) => tokens.length < 60, // teks pendek tanpa penjelasan
    ],
    pattern: "CLICKBAIT",
    cf_base: 68,
    explanation: "Judul atau kalimat pembuka yang sangat sensasional namun tidak diikuti penjelasan substantif, dirancang untuk memancing klik tanpa isi.",
  },

  // ── RULE 7: OUTDATED_RECYCLED ────────────────────────────
  // IF teks tidak menyebut tanggal/tahun spesifik namun mengklaim terkini
  // THEN OUTDATED_RECYCLED (CF = 65)
  {
    id: "R11_RECYCLED",
    conditions: [
      (text) => /(?:baru saja|tadi malam|kemarin|hari ini|sekarang|terkini|terupdate)/i.test(text),
      (text) => !/20(?:2[0-9])|januari|februari|maret|april|mei|juni|juli|agustus|september|oktober|november|desember/i.test(text),
    ],
    pattern: "OUTDATED_RECYCLED",
    cf_base: 60,
    explanation: "Mengklaim informasi terkini namun tidak menyebut tanggal atau tahun spesifik, mengindikasikan kemungkinan berita lama yang didaur ulang.",
  },

  // ── RULE 8: OUT_OF_CONTEXT ───────────────────────────────
  // IF teks mengandung kutipan terpotong atau konteks yang hilang
  // THEN OUT_OF_CONTEXT (CF = 70)
  {
    id: "R12_OUT_OF_CONTEXT",
    conditions: [
      (text) => /(?:katanya|konon|kabarnya|beredar info|info yang beredar|tersebar)/i.test(text),
      (text) => !/(?:sumber|link|url|https?:\/\/|kompas|tempo|detik)/i.test(text),
    ],
    pattern: "OUT_OF_CONTEXT",
    cf_base: 65,
    explanation: 'Informasi yang disebutkan "beredar" atau "konon" tanpa disertai sumber asli, berpotensi merupakan fakta yang digunakan di luar konteks.',
  },

  // ── RULE 9: MISATTRIBUTION ───────────────────────────────
  {
    id: "R13_MISATTRIBUTION",
    conditions: [
      (text) => /(?:diakui|mengaku|pernyataan|kata)\s+\w+\s+(?:bahwa|kalau|soal|tentang)/i.test(text),
      (text) => /(?:padahal|sebenarnya|kenyataannya|faktanya)/i.test(text),
    ],
    pattern: "MISATTRIBUTION",
    cf_base: 72,
    explanation: "Kutipan atau pernyataan yang dikaitkan dengan tokoh/lembaga tertentu namun konteksnya berbeda dari yang sebenarnya diucapkan.",
  },
];

// ─────────────────────────────────────────────────────────────
// FORWARD CHAINING INFERENCE ENGINE (Week 6, Slide 33)
//
// Proses:
//   1. Working Memory diisi dengan teks input (fakta awal)
//   2. Rule Selector memilih semua aturan yang kondisinya terpenuhi
//   3. Conflict Resolution: semua aturan yang match dieksekusi
//   4. CF Combination: jika pola yang sama muncul dari beberapa aturan,
//      CF dikombinasikan: CF_new = CF1 + CF2 × (1 - CF1)
//   5. Explanation Facility: setiap pola disertai justifikasi
// ─────────────────────────────────────────────────────────────
export function runHoaxDNAExpertSystem(text: string): HoaxDNAItem[] {
  if (!text || text.trim().length < 10) return [];

  // === WORKING MEMORY: Fakta awal dari input ===
  const workingMemory = text.toLowerCase();
  const tokens = workingMemory.split(/\s+/);

  // === PATTERN ACCUMULATOR: CF per pola ===
  const patternCF: Map<HoaxDNAPattern, { cf: number; descriptions: string[] }> = new Map();

  // === FORWARD CHAINING: Eksekusi setiap aturan ===
  for (const rule of KNOWLEDGE_BASE) {
    // Periksa semua kondisi (AND logic — semua harus true)
    const allConditionsMet = rule.conditions.every((cond) => cond(workingMemory, tokens));

    if (allConditionsMet) {
      // Aturan terpicu → update Working Memory dengan kesimpulan baru
      const existing = patternCF.get(rule.pattern);

      if (existing) {
        // CF Combination Formula (Slide Week 6 — Certainty Factor):
        // CF_combined = CF1 + CF2 × (1 - CF1 / 100)
        const cf1 = existing.cf;
        const cf2 = rule.cf_base;
        const cfCombined = Math.min(99, Math.round(cf1 + cf2 * (1 - cf1 / 100)));
        patternCF.set(rule.pattern, {
          cf: cfCombined,
          descriptions: [...existing.descriptions, rule.explanation],
        });
      } else {
        patternCF.set(rule.pattern, {
          cf: rule.cf_base,
          descriptions: [rule.explanation],
        });
      }
    }
  }

  // === EXPLANATION FACILITY: Format output ===
  const results: HoaxDNAItem[] = [];
  for (const [pattern, { cf, descriptions }] of patternCF.entries()) {
    if (cf >= 50) { // Threshold: hanya tampilkan jika CF ≥ 50
      results.push({
        pattern,
        confidence: cf,
        // Gunakan deskripsi dari aturan dengan CF tertinggi
        description: descriptions[descriptions.length - 1],
      });
    }
  }

  // Sort by confidence descending (Conflict Resolution: highest CF first)
  return results.sort((a, b) => b.confidence - a.confidence);
}

/**
 * Hitung total "Hoax Index" dari semua pola yang terdeteksi
 * Digunakan sebagai sinyal tambahan untuk Confidence Score DSS
 */
export function calculateHoaxIndex(dnaItems: HoaxDNAItem[]): number {
  if (dnaItems.length === 0) return 0;
  const avg = dnaItems.reduce((s, item) => s + item.confidence, 0) / dnaItems.length;
  // Bobot: semakin banyak pola + semakin tinggi CF rata-rata = Hoax Index lebih tinggi
  const countFactor = Math.min(1, dnaItems.length / 5); // max boost at 5 patterns
  return Math.round(avg * (0.7 + 0.3 * countFactor));
}
