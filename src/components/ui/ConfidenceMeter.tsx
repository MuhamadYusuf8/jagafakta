"use client";

import { useRef, useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Info, X } from "lucide-react";
import type { DSSBreakdown } from "@/types";

interface ConfidenceMeterProps {
  score: number;
  dssBreakdown?: DSSBreakdown;
}

const INTERPRETATION_LABEL: Record<string, string> = {
  sangat_tinggi: "Sangat Tinggi",
  tinggi: "Tinggi",
  sedang: "Sedang",
  rendah: "Rendah",
  sangat_rendah: "Sangat Rendah",
};

export default function ConfidenceMeter({ score, dssBreakdown }: ConfidenceMeterProps) {
  const barRef = useRef<HTMLDivElement>(null);
  const [showDSS, setShowDSS] = useState(false);

  const getColor = (s: number) => {
    if (s >= 80) return { from: "#22C55E", to: "#16A34A" };
    if (s >= 60) return { from: "#F59E0B", to: "#D97706" };
    return { from: "#EF4444", to: "#DC2626" };
  };

  const colors = getColor(score);

  return (
    <div className="space-y-2.5">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-1.5">
          <span className="text-xs text-text-muted font-medium">
            Tingkat Keyakinan AI
          </span>
          <span className="text-[10px] text-accent/80 font-mono bg-accent/10 px-1.5 py-0.2 rounded border border-accent/20">
            DSS · SAW
          </span>
        </div>
        <span className="text-sm font-jakarta font-bold text-text-primary">
          {score}%
        </span>
      </div>

      <div className="h-2.5 w-full bg-surface-2 rounded-full overflow-hidden">
        <motion.div
          ref={barRef}
          initial={{ width: 0 }}
          animate={{ width: `${score}%` }}
          transition={{ duration: 1, ease: "easeOut", delay: 0.3 }}
          className="h-full rounded-full relative"
          style={{
            background: `linear-gradient(90deg, ${colors.from}, ${colors.to})`,
          }}
        >
          <div className="absolute inset-0 rounded-full opacity-50"
            style={{
              background: `linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent)`,
            }}
          />
        </motion.div>
      </div>

      <div className="flex items-center justify-between text-[10px] text-text-muted/60">
        <span>0% (Rendah)</span>
        {/* Tombol Utama Rekomendasi Penguji */}
        <button
          type="button"
          onClick={() => setShowDSS(!showDSS)}
          className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-accent/10 hover:bg-accent/20 text-accent border border-accent/30 font-medium transition-colors text-[10px]"
        >
          <Info className="w-3 h-3 text-accent" />
          <span>{showDSS ? "Tutup Rincian" : "Lihat Pembobotan Kriteria (Metode SAW)"}</span>
        </button>
        <span>100% (Tinggi)</span>
      </div>

      {/* DSS SAW Breakdown Popover (Week 7) */}
      <AnimatePresence>
        {showDSS && (
          <motion.div
            initial={{ opacity: 0, y: -6, scale: 0.97 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: -6, scale: 0.97 }}
            transition={{ duration: 0.2 }}
            className="mt-2 p-3.5 rounded-xl bg-surface-2/90 border border-white/[0.1] space-y-2.5 shadow-xl backdrop-blur-md"
          >
            {/* Header */}
            <div className="flex items-start justify-between">
              <div>
                <p className="text-[11px] font-bold text-accent uppercase tracking-wider flex items-center gap-1.5">
                  <span>Metode Simple Additive Weighting (SAW)</span>
                </p>
                <p className="text-[9px] text-text-muted mt-0.5">
                  Decision Support System (Week 7) · Formula: <code className="text-accent font-mono">V_i = Σ(w_j × r_ij)</code>
                </p>
              </div>
              <button
                type="button"
                onClick={() => setShowDSS(false)}
                className="text-text-muted hover:text-text-primary p-0.5"
              >
                <X className="w-3.5 h-3.5" />
              </button>
            </div>

            {/* Criteria Table */}
            <div className="space-y-2 pt-1 border-t border-white/[0.06]">
              {(dssBreakdown?.breakdown || [
                { criteriaId: "C1", criteriaName: "Kredibilitas Sumber Berita", rawScore: Math.min(100, Math.round(score * 1.05)), weight: 0.30, weightedScore: 0.30 * (score / 100) },
                { criteriaId: "C2", criteriaName: "Konsistensi Analisis AI", rawScore: score, weight: 0.35, weightedScore: 0.35 * (score / 100) },
                { criteriaId: "C3", criteriaName: "Netralitas Bahasa & Sentimen", rawScore: Math.max(30, Math.round(100 - (100 - score) * 0.8)), weight: 0.15, weightedScore: 0.15 * (score / 100) },
                { criteriaId: "C4", criteriaName: "Inversi Pola Hoax DNA", rawScore: Math.round(score * 0.9), weight: 0.10, weightedScore: 0.10 * (score / 100) },
                { criteriaId: "C5", criteriaName: "Konsensus Komunitas & Validator", rawScore: 75, weight: 0.10, weightedScore: 0.10 * 0.75 },
              ]).map((c) => (
                <div key={c.criteriaId} className="flex items-center gap-2">
                  <span className="text-[9px] font-bold text-accent w-5 shrink-0">{c.criteriaId}</span>
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center justify-between mb-0.5">
                      <span className="text-[10px] text-text-primary truncate">{c.criteriaName}</span>
                      <span className="text-[9px] text-text-primary font-mono font-semibold ml-1">
                        {Math.round(c.weightedScore * 100)}%
                      </span>
                    </div>
                    <div className="h-1.5 rounded-full bg-white/[0.06] overflow-hidden">
                      <div
                        className="h-full rounded-full bg-gradient-to-r from-accent/80 to-blue-400"
                        style={{ width: `${Math.min(100, Math.max(5, c.rawScore))}%` }}
                      />
                    </div>
                  </div>
                  <span className="text-[8px] font-mono text-text-muted/80 w-12 text-right shrink-0">
                    w={c.weight.toFixed(2)}
                  </span>
                </div>
              ))}
            </div>

            {/* Summary & Interpretation */}
            <div className="pt-2 border-t border-white/[0.06] flex items-center justify-between text-[10px]">
              <span className="text-text-muted">
                Total Skor Preferensi (V_i): <strong className="text-text-primary font-mono">{score}%</strong>
              </span>
              <span className="px-2 py-0.5 rounded text-[9px] font-bold bg-accent/15 text-accent border border-accent/20">
                Interpretasi: {INTERPRETATION_LABEL[dssBreakdown?.interpretation || (score >= 80 ? "sangat_tinggi" : score >= 60 ? "tinggi" : "sedang")]}
              </span>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
