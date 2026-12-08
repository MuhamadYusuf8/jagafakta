"use client";

import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Cpu, Layers, Maximize2, ShieldCheck, ChevronDown, ChevronUp, Sparkles, Binary } from "lucide-react";
import type { CNNAnalysisResult } from "@/types";

interface CNNAnalyzerProps {
  analysis?: CNNAnalysisResult;
}

export default function CNNAnalyzer({ analysis }: CNNAnalyzerProps) {
  const [showFormula, setShowFormula] = useState(false);
  const [showLayers, setShowLayers] = useState(false);

  if (!analysis || !analysis.applied) return null;

  return (
    <div className="glass rounded-xl p-4 sm:p-5 border border-purple-500/20 bg-gradient-to-br from-purple-950/20 via-surface-1 to-surface-2 space-y-4">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2 border-b border-purple-500/20 pb-3">
        <div className="flex items-center gap-2.5">
          <div className="p-2 rounded-lg bg-purple-500/10 border border-purple-500/20 text-purple-400">
            <Cpu className="w-5 h-5" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h3 className="font-jakarta font-bold text-sm sm:text-base text-text-primary">
                Analisis ConvNet Deep Learning
              </h3>
              <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-purple-500/20 text-purple-300 border border-purple-500/30">
                Week 12 — CNN
              </span>
            </div>
            <p className="text-xs text-text-muted">
              {analysis.modelType} • Receptive Field & Spatial Invariance
            </p>
          </div>
        </div>

        <div className="flex items-center gap-2">
          <button
            onClick={() => setShowFormula(!showFormula)}
            className="text-xs px-2.5 py-1 rounded-md bg-purple-500/10 hover:bg-purple-500/20 text-purple-300 border border-purple-500/30 transition-colors flex items-center gap-1.5 font-medium"
          >
            <Binary className="w-3.5 h-3.5" />
            Formula Konvolusi
          </button>
        </div>
      </div>

      {/* Metric Cards Grid */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
        <div className="p-3 rounded-lg bg-surface-1 border border-border-subtle">
          <div className="text-[11px] text-text-muted flex items-center gap-1">
            <Maximize2 className="w-3 h-3 text-purple-400" />
            Receptive Field
          </div>
          <div className="text-lg font-bold font-jakarta text-purple-300 mt-1">
            {analysis.receptiveField} px
          </div>
          <div className="text-[10px] text-text-muted">Hierarki L-layer</div>
        </div>

        <div className="p-3 rounded-lg bg-surface-1 border border-border-subtle">
          <div className="text-[11px] text-text-muted flex items-center gap-1">
            <ShieldCheck className="w-3 h-3 text-emerald-400" />
            Spatial Invariance
          </div>
          <div className="text-lg font-bold font-jakarta text-emerald-400 mt-1">
            {analysis.spatialInvarianceScore}%
          </div>
          <div className="text-[10px] text-text-muted">Max Pooling 2x2</div>
        </div>

        <div className="p-3 rounded-lg bg-surface-1 border border-border-subtle">
          <div className="text-[11px] text-text-muted flex items-center gap-1">
            <Sparkles className="w-3 h-3 text-accent" />
            Conv Confidence
          </div>
          <div className="text-lg font-bold font-jakarta text-accent mt-1">
            {analysis.convConfidenceScore}%
          </div>
          <div className="text-[10px] text-text-muted">Feature Head</div>
        </div>

        <div className="p-3 rounded-lg bg-surface-1 border border-border-subtle">
          <div className="text-[11px] text-text-muted flex items-center gap-1">
            <Layers className="w-3 h-3 text-amber-400" />
            Total Parameters
          </div>
          <div className="text-lg font-bold font-jakarta text-amber-300 mt-1">
            {analysis.totalParameters.toLocaleString()}
          </div>
          <div className="text-[10px] text-text-muted">Shared Weights</div>
        </div>
      </div>

      {/* Formula Explanation Card (Collapsible) */}
      <AnimatePresence>
        {showFormula && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: "auto" }}
            exit={{ opacity: 0, height: 0 }}
            className="p-3.5 rounded-lg bg-purple-950/40 border border-purple-500/30 text-xs space-y-2 overflow-hidden"
          >
            <div className="font-semibold text-purple-300 flex items-center gap-1.5">
              <span>📐</span> Rujukan Formula Perkuliahan (Slide Week 12 — Dr. Deffa Rahadiyan):
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-[11px] text-purple-200/90 font-mono">
              <div className="p-2 rounded bg-surface-1/80 border border-purple-500/20">
                <span className="text-purple-400 font-bold">1. Output Spatial (Slide 40):</span>
                <br />
                {analysis.formulaDetails.spatialDimensionFormula}
                <br />
                <span className="text-text-muted text-[10px]">
                  Hasil: {analysis.formulaDetails.calculatedOutputSize}
                </span>
              </div>
              <div className="p-2 rounded bg-surface-1/80 border border-purple-500/20">
                <span className="text-purple-400 font-bold">2. Receptive Field (Slide 44):</span>
                <br />
                {analysis.formulaDetails.receptiveFieldFormula}
                <br />
                <span className="text-text-muted text-[10px]">
                  Bertambah K-1 per konvolusi berurutan
                </span>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Feature Detections */}
      <div className="space-y-1.5">
        <div className="text-xs font-semibold text-text-secondary flex items-center gap-1.5">
          <Layers className="w-3.5 h-3.5 text-purple-400" />
          Aktivasi Feature Maps yang Terdeteksi:
        </div>
        <div className="space-y-1">
          {analysis.detectedFeatures.map((feat, idx) => (
            <div
              key={idx}
              className="text-xs p-2 rounded-md bg-surface-1 border border-border-subtle flex items-start gap-2 text-text-muted"
            >
              <span className="w-1.5 h-1.5 rounded-full bg-purple-400 mt-1.5 flex-shrink-0" />
              <span>{feat}</span>
            </div>
          ))}
        </div>
      </div>

      {/* Layer Hierarchy Toggle */}
      <div>
        <button
          onClick={() => setShowLayers(!showLayers)}
          className="w-full text-xs py-2 px-3 rounded-lg bg-surface-1 hover:bg-surface-2 border border-border-subtle text-text-muted flex items-center justify-between transition-colors font-medium"
        >
          <span className="flex items-center gap-1.5">
            <span>🔍</span> Lihat Detail Arsitektur {analysis.layers.length} Layer ConvNet
          </span>
          {showLayers ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
        </button>

        <AnimatePresence>
          {showLayers && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: "auto" }}
              exit={{ opacity: 0, height: 0 }}
              className="mt-2 space-y-1.5 overflow-hidden"
            >
              {analysis.layers.map((layer, idx) => (
                <div
                  key={idx}
                  className="p-2.5 rounded-md bg-surface-1/90 border border-border-subtle text-xs flex flex-col sm:flex-row sm:items-center sm:justify-between gap-1.5"
                >
                  <div className="space-y-0.5">
                    <div className="font-semibold text-text-primary flex items-center gap-1.5">
                      <span className="text-[10px] font-mono px-1.5 py-0.2 rounded bg-purple-500/20 text-purple-300">
                        L{idx + 1}
                      </span>
                      {layer.name}
                    </div>
                    <p className="text-[11px] text-text-muted">{layer.featureDescription}</p>
                  </div>
                  <div className="flex items-center gap-3 text-[11px] font-mono text-purple-300/80">
                    <div>
                      {layer.inputShape} → <strong className="text-purple-300">{layer.outputShape}</strong>
                    </div>
                    {layer.paramsCount > 0 && (
                      <div className="px-1.5 py-0.5 rounded bg-surface-2 text-text-muted text-[10px]">
                        {layer.paramsCount.toLocaleString()} params
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </div>
  );
}
