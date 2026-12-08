/**
 * ============================================================
 * JAGAFAKTA AI — Decision Support System: Confidence Score
 * Mata Kuliah: Artificial Intelligence | Week 7 — DSS
 * Dosen: Dr. Deffa Rahadiyan, S.Si.
 *
 * METODE: Simple Additive Weighting (SAW) — Slide Week 7, Slide 23
 *
 * FORMULA SAW:
 *   V_i = Σ (w_j × r_ij)
 *   di mana:
 *     V_i  = nilai preferensi alternatif i (Confidence Score akhir)
 *     w_j  = bobot kriteria j (total = 1.00)
 *     r_ij = nilai ternormalisasi kriteria j untuk alternatif i
 *
 * KRITERIA EVALUASI (5 Dimensi):
 *   C1 — Kredibilitas Sumber & Domain (w = 0.30) ← bobot tertinggi
 *   C2 — Konsistensi Konten dengan Fakta AI     (w = 0.35) ← bobot tertinggi
 *   C3 — Analisis Linguistik & Sentimen         (w = 0.15)
 *   C4 — Pola Manipulasi Hoax DNA               (w = 0.10)
 *   C5 — Konsensus Suara Komunitas              (w = 0.10)
 *
 * Total bobot: 0.30 + 0.35 + 0.15 + 0.10 + 0.10 = 1.00 ✓
 *
 * NORMALISASI (matriks keputusan → skala 0-1):
 *   Untuk kriteria benefit (semakin tinggi semakin baik):
 *     r_ij = x_ij / max(x_j)
 * ============================================================
 */

import type { HoaxDNAItem, VerdictType } from "@/types";

// ─────────────────────────────────────────────────────────────
// BOBOT KRITERIA (Slide Week 7 — Pembobotan DSS)
// Ditetapkan berdasarkan domain knowledge jurnalisme dan fact-checking
// ─────────────────────────────────────────────────────────────
export const DSS_WEIGHTS = {
  C1_SOURCE_CREDIBILITY:  0.30, // Kredibilitas & reputasi sumber berita
  C2_AI_CONTENT_MATCH:    0.35, // Kesesuaian konten dengan hasil analisis AI
  C3_LINGUISTIC_ANALYSIS: 0.15, // Analisis gaya bahasa (provokatif vs netral)
  C4_HOAX_DNA_PATTERN:    0.10, // Pola manipulasi yang terdeteksi (Hoax DNA)
  C5_COMMUNITY_CONSENSUS: 0.10, // Suara/voting komunitas pengguna
} as const;

export interface DSSInputCriteria {
  /** C1: Skor kredibilitas sumber dari AI (0-100) */
  sourceCredibility: number;
  /** C2: Skor keyakinan AI dari Gemini (0-100) */
  aiConfidenceScore: number;
  /** C3: Skor netralitas bahasa — 100 jika netral, rendah jika provokatif (0-100) */
  linguisticNeutralityScore: number;
  /** C4: Skor DNA Hoaks — 0 jika tidak ada pola, 100 jika banyak pola (0-100) */
  hoaxDNAScore: number;
  /** C5: Persentase komunitas yang setuju dengan verdict (0-100) */
  communityAgreementScore: number;
}

export interface DSSResult {
  /** Confidence Score akhir (0-100%) dari metode SAW */
  finalScore: number;
  /** Rincian skor per kriteria (untuk transparansi DSS) */
  breakdown: Array<{
    criteriaId: string;
    criteriaName: string;
    rawScore: number;      // nilai asli (0-100)
    normalizedScore: number; // nilai ternormalisasi (0-1)
    weight: number;        // bobot kriteria
    weightedScore: number; // kontribusi = normalized × weight
  }>;
  /** Interpretasi verbal dari skor */
  interpretation: "sangat_tinggi" | "tinggi" | "sedang" | "rendah" | "sangat_rendah";
}

// ─────────────────────────────────────────────────────────────
// NORMALISASI KRITERIA (Benefit type: semakin tinggi semakin baik)
// r_ij = x_ij / max(x_j)
// Karena semua nilai sudah dalam skala 0-100, max = 100
// r_ij = x_ij / 100
// ─────────────────────────────────────────────────────────────
function normalize(rawScore: number): number {
  return Math.min(1, Math.max(0, rawScore / 100));
}

// ─────────────────────────────────────────────────────────────
// KALKULASI SAW — V_i = Σ (w_j × r_ij)
// (Slide Week 7, Slide 23 — Simple Additive Weighting)
// ─────────────────────────────────────────────────────────────
export function calculateDSSConfidenceScore(input: DSSInputCriteria): DSSResult {
  const criteria = [
    {
      id: "C1",
      name: "Kredibilitas Sumber",
      rawScore: input.sourceCredibility,
      weight: DSS_WEIGHTS.C1_SOURCE_CREDIBILITY,
    },
    {
      id: "C2",
      name: "Konsistensi Konten AI",
      rawScore: input.aiConfidenceScore,
      weight: DSS_WEIGHTS.C2_AI_CONTENT_MATCH,
    },
    {
      id: "C3",
      name: "Netralitas Bahasa",
      rawScore: input.linguisticNeutralityScore,
      weight: DSS_WEIGHTS.C3_LINGUISTIC_ANALYSIS,
    },
    {
      id: "C4",
      name: "Pola Hoax DNA",
      // C4 adalah kriteria "cost" yang diinversi:
      // semakin banyak pola hoaks → skor kredibilitas semakin rendah
      rawScore: Math.max(0, 100 - input.hoaxDNAScore),
      weight: DSS_WEIGHTS.C4_HOAX_DNA_PATTERN,
    },
    {
      id: "C5",
      name: "Konsensus Komunitas",
      rawScore: input.communityAgreementScore,
      weight: DSS_WEIGHTS.C5_COMMUNITY_CONSENSUS,
    },
  ];

  // Hitung normalized score dan weighted score untuk tiap kriteria
  const breakdown = criteria.map((c) => {
    const normalizedScore = normalize(c.rawScore);
    return {
      criteriaId: c.id,
      criteriaName: c.name,
      rawScore: c.rawScore,
      normalizedScore,
      weight: c.weight,
      weightedScore: normalizedScore * c.weight, // kontribusi ke total
    };
  });

  // V_i = Σ (w_j × r_ij) — SAW final score
  const rawFinalScore = breakdown.reduce((sum, c) => sum + c.weightedScore, 0);
  const finalScore = Math.round(rawFinalScore * 100); // konversi ke 0-100

  // Verifikasi konsistensi bobot (harus = 1.00)
  const totalWeight = breakdown.reduce((s, c) => s + c.weight, 0);
  console.assert(Math.abs(totalWeight - 1.0) < 0.001, "DSS weights must sum to 1.0");

  // Interpretasi verbal
  let interpretation: DSSResult["interpretation"];
  if (finalScore >= 85) interpretation = "sangat_tinggi";
  else if (finalScore >= 70) interpretation = "tinggi";
  else if (finalScore >= 50) interpretation = "sedang";
  else if (finalScore >= 30) interpretation = "rendah";
  else interpretation = "sangat_rendah";

  return { finalScore, breakdown, interpretation };
}

// ─────────────────────────────────────────────────────────────
// HELPER: Derivasi input DSS dari data hasil analisis AI
// ─────────────────────────────────────────────────────────────

/** Hitung skor netralitas bahasa (C3) dari teks */
export function analyzeLinguisticNeutrality(text: string): number {
  const provocativePatterns = [
    /segera|darurat|viral|sebarkan|mengejutkan|mencengangkan/i,
    /jangan percaya|kebohongan|bohong|dusta|fitnah/i,
    /bangkitlah|lawan|tolak|hentikan/i,
    /konspirasi|agenda terselubung|disembunyikan/i,
    /(?:!!|!!!)|[A-Z]{5,}/, // capslock atau banyak tanda seru
  ];

  let provocativeCount = 0;
  for (const pattern of provocativePatterns) {
    if (pattern.test(text)) provocativeCount++;
  }

  // Semakin banyak pola provokatif → skor netralitas rendah
  return Math.max(10, 100 - provocativeCount * 18);
}

/** Hitung skor Hoax DNA (C4) dari array HoaxDNAItem */
export function deriveHoaxDNAScore(dnaItems: HoaxDNAItem[]): number {
  if (!dnaItems || dnaItems.length === 0) return 0;
  const avgCF = dnaItems.reduce((s, item) => s + item.confidence, 0) / dnaItems.length;
  // Kombinasi: rata-rata CF + penalti jumlah pola
  const countPenalty = Math.min(30, dnaItems.length * 8);
  return Math.min(100, Math.round(avgCF * 0.7 + countPenalty));
}

/** Hitung skor kredibilitas sumber (C1) dari array source */
export function deriveSourceCredibility(
  sources: Array<{ credibility: "tinggi" | "sedang" }>,
  verdict: VerdictType
): number {
  if (!sources || sources.length === 0) {
    // Jika tidak ada sumber terverifikasi → kredibilitas rendah
    return verdict === "TIDAK_DAPAT_DIVERIFIKASI" ? 40 : 30;
  }
  const tinggiCount = sources.filter((s) => s.credibility === "tinggi").length;
  const baseScore = (tinggiCount / sources.length) * 80 + 20;
  // Bonus jika banyak sumber tinggi
  const bonus = tinggiCount >= 2 ? 10 : 0;
  return Math.min(100, Math.round(baseScore + bonus));
}

/** Hitung community agreement score dari data voting */
export function deriveCommunityScore(
  agreeCount: number,
  disagreeCount: number
): number {
  const total = agreeCount + disagreeCount;
  if (total < 3) return 50; // Netral jika belum cukup vote
  return Math.round((agreeCount / total) * 100);
}
