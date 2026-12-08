"use client";

import { useEffect, useState } from "react";
import { motion } from "framer-motion";
import {
  Network, Share2, Info, TrendingUp, Loader2, RefreshCw,
  Zap, GitBranch, Search
} from "lucide-react";
import Header from "@/components/layout/Header";
import Footer from "@/components/layout/Footer";
import dynamic from "next/dynamic";
import type { GraphData } from "@/app/api/graph/route";
import type { SuperSpreader, PathResult } from "@/lib/graphSearch";

// Dynamic import to avoid SSR issues with canvas
const HoaxGraph = dynamic(() => import("@/components/ui/HoaxGraph"), {
  ssr: false,
  loading: () => (
    <div className="flex-1 flex items-center justify-center">
      <div className="flex flex-col items-center gap-4">
        <div className="relative w-16 h-16 rounded-2xl bg-gradient-to-br from-accent to-purple-600 flex items-center justify-center">
          <Network className="w-8 h-8 text-white animate-pulse" />
          <div className="absolute -inset-2 rounded-2xl border border-accent/20 animate-ping opacity-30" />
        </div>
        <p className="text-sm text-text-muted">Memuat graf hoaks...</p>
      </div>
    </div>
  ),
});

export default function JaringanHoaksPage() {
  const [graphData, setGraphData] = useState<GraphData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  // Path finder state
  const [fromId, setFromId] = useState("");
  const [toId, setToId] = useState("");
  const [algoChoice, setAlgoChoice] = useState<"dijkstra" | "astar">("astar");
  const [pathResult, setPathResult] = useState<PathResult | null>(null);
  const [pathLoading, setPathLoading] = useState(false);

  const fetchGraph = async () => {
    setLoading(true); setError(null);
    try {
      const res = await fetch("/api/graph");
      if (!res.ok) throw new Error("Gagal mengambil data");
      const data: GraphData = await res.json();
      setGraphData(data);
    } catch {
      setError("Gagal memuat jaringan hoaks. Coba lagi.");
    } finally { setLoading(false); }
  };

  const findPath = async () => {
    if (!fromId || !toId || fromId === toId) return;
    setPathLoading(true);
    setPathResult(null);
    try {
      const res = await fetch(`/api/graph?from=${fromId}&to=${toId}&algo=${algoChoice}`);
      if (!res.ok) throw new Error("Gagal");
      const data: GraphData = await res.json();
      setPathResult(data.pathResult || null);
    } catch {
      /* ignore */
    } finally {
      setPathLoading(false);
    }
  };

  useEffect(() => { fetchGraph(); }, []);

  const spreaders: SuperSpreader[] = graphData?.superSpreaders || [];

  return (
    <>
      <Header />
      <main className="flex-1 flex flex-col min-h-0">
        {/* Hero header */}
        <section className="relative overflow-hidden border-b border-white/[0.06]">
          <div className="absolute inset-0 noise-bg" />
          <div className="absolute top-0 left-1/2 -translate-x-1/2 w-[500px] h-[200px] rounded-full bg-purple-600/[0.06] blur-[80px] pointer-events-none" />

          <div className="relative max-w-5xl mx-auto px-4 py-8 sm:py-10">
            <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="flex items-start justify-between gap-4 flex-wrap">
              <div className="space-y-2">
                <div className="flex items-center gap-2">
                  <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-purple-600 to-blue-600 flex items-center justify-center shadow-lg">
                    <Network className="w-5 h-5 text-white" />
                  </div>
                  <div>
                    <span className="text-[10px] font-bold uppercase tracking-widest text-purple-400 block">
                      Graph Model · Dijkstra / A* Search — Week 4
                    </span>
                    <h1 className="font-jakarta font-extrabold text-2xl sm:text-3xl text-text-primary">
                      Jaringan Hoaks Indonesia
                    </h1>
                  </div>
                </div>
                <p className="text-sm text-text-muted max-w-xl leading-relaxed">
                  Visualisasi <strong className="text-text-primary">web of lies</strong> — bagaimana satu hoaks terhubung dengan yang lain membentuk ekosistem misinformasi.
                  Hover node untuk detail, drag untuk mengatur, scroll untuk zoom.
                </p>

                {graphData && (
                  <div className="flex flex-wrap items-center gap-3 pt-1">
                    <div className="flex items-center gap-1.5 text-xs text-text-muted">
                      <TrendingUp className="w-3.5 h-3.5 text-purple-400" />
                      <span><strong className="text-text-primary">{graphData.nodes.length}</strong> topik hoaks</span>
                    </div>
                    <div className="flex items-center gap-1.5 text-xs text-text-muted">
                      <Share2 className="w-3.5 h-3.5 text-blue-400" />
                      <span><strong className="text-text-primary">{graphData.edges.length}</strong> koneksi terdeteksi</span>
                    </div>
                    <div className="flex items-center gap-1.5 text-xs text-text-muted">
                      <Info className="w-3.5 h-3.5 text-accent" />
                      <span>Data dari <strong className="text-text-primary">{graphData.totalChecks.toLocaleString("id")}</strong> verifikasi</span>
                    </div>
                  </div>
                )}
              </div>

              <button
                onClick={fetchGraph}
                disabled={loading}
                className="flex items-center gap-1.5 px-4 py-2 rounded-xl glass text-text-muted
                           hover:text-text-primary hover:border-white/20 transition-all text-sm disabled:opacity-50"
              >
                <RefreshCw className={`w-4 h-4 ${loading ? "animate-spin" : ""}`} />
                Refresh
              </button>
            </motion.div>
          </div>
        </section>

        {/* ── Intel Panels (Super-Spreader + Path Finder) ── */}
        {graphData && !loading && (
          <div className="border-b border-white/[0.06] bg-surface-1/50">
            <div className="max-w-5xl mx-auto px-4 py-4 grid grid-cols-1 md:grid-cols-2 gap-4">

              {/* Super-Spreader Panel (Dijkstra + Betweenness Centrality — Week 4) */}
              <motion.div
                initial={{ opacity: 0, y: 8 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.1 }}
                className="p-4 rounded-xl glass border border-white/[0.06] space-y-3"
              >
                <div className="flex items-center gap-2">
                  <div className="w-7 h-7 rounded-lg bg-orange-500/10 flex items-center justify-center">
                    <Zap className="w-4 h-4 text-orange-400" />
                  </div>
                  <div>
                    <h3 className="text-xs font-bold text-text-primary uppercase tracking-wider">Super-Spreader</h3>
                    <p className="text-[9px] text-text-muted">Dijkstra + Betweenness Centrality — Week 4</p>
                  </div>
                </div>
                {spreaders.length > 0 ? (
                  <div className="space-y-2">
                    {spreaders.map((s, i) => (
                      <div key={s.nodeId} className="flex items-center gap-2">
                        <span className="text-[9px] font-bold text-orange-400 w-4 shrink-0">#{i + 1}</span>
                        <div className="flex-1 min-w-0">
                          <div className="flex items-center justify-between mb-0.5">
                            <span className="text-xs text-text-primary font-medium truncate">{s.label}</span>
                            <span className="text-[10px] font-bold text-orange-400 ml-1">{s.spreadScore}%</span>
                          </div>
                          <div className="h-1 rounded-full bg-white/[0.05] overflow-hidden">
                            <div
                              className="h-full rounded-full bg-orange-500/60"
                              style={{ width: `${s.spreadScore}%` }}
                            />
                          </div>
                        </div>
                        <span className="text-[9px] text-text-muted shrink-0">{s.degree} koneksi</span>
                      </div>
                    ))}
                  </div>
                ) : (
                  <p className="text-xs text-text-muted">Memuat data super-spreader...</p>
                )}
              </motion.div>

              {/* Path Finder Panel (A* / Dijkstra — Week 4) */}
              <motion.div
                initial={{ opacity: 0, y: 8 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.2 }}
                className="p-4 rounded-xl glass border border-white/[0.06] space-y-3"
              >
                <div className="flex items-center gap-2">
                  <div className="w-7 h-7 rounded-lg bg-blue-500/10 flex items-center justify-center">
                    <GitBranch className="w-4 h-4 text-blue-400" />
                  </div>
                  <div>
                    <h3 className="text-xs font-bold text-text-primary uppercase tracking-wider">Jalur Penyebaran</h3>
                    <p className="text-[9px] text-text-muted">A* Search / Dijkstra — Week 4</p>
                  </div>
                </div>

                {graphData && (
                  <div className="space-y-2">
                    <div className="grid grid-cols-2 gap-2">
                      <div>
                        <label className="text-[9px] text-text-muted block mb-1">Dari Node</label>
                        <select
                          value={fromId}
                          onChange={(e) => setFromId(e.target.value)}
                          className="w-full text-xs bg-surface-2 border border-white/[0.08] rounded-lg px-2 py-1.5 text-text-primary focus:outline-none focus:border-accent/50"
                        >
                          <option value="">Pilih sumber...</option>
                          {graphData.nodes.map((n) => (
                            <option key={n.id} value={n.id}>{n.label}</option>
                          ))}
                        </select>
                      </div>
                      <div>
                        <label className="text-[9px] text-text-muted block mb-1">Ke Node</label>
                        <select
                          value={toId}
                          onChange={(e) => setToId(e.target.value)}
                          className="w-full text-xs bg-surface-2 border border-white/[0.08] rounded-lg px-2 py-1.5 text-text-primary focus:outline-none focus:border-accent/50"
                        >
                          <option value="">Pilih tujuan...</option>
                          {graphData.nodes.map((n) => (
                            <option key={n.id} value={n.id}>{n.label}</option>
                          ))}
                        </select>
                      </div>
                    </div>

                    <div className="flex items-center gap-2">
                      <div className="flex gap-2 flex-1">
                        {(["astar", "dijkstra"] as const).map((a) => (
                          <button
                            key={a}
                            onClick={() => setAlgoChoice(a)}
                            className={`text-[10px] px-2.5 py-1 rounded-lg border transition-all ${
                              algoChoice === a
                                ? "border-accent/60 bg-accent/10 text-accent font-bold"
                                : "border-white/[0.08] text-text-muted hover:border-white/20"
                            }`}
                          >
                            {a === "astar" ? "A* (lebih efisien)" : "Dijkstra"}
                          </button>
                        ))}
                      </div>
                      <button
                        onClick={findPath}
                        disabled={!fromId || !toId || pathLoading}
                        className="flex items-center gap-1 px-3 py-1.5 rounded-lg bg-accent text-white text-xs font-semibold hover:bg-blue-500 transition-colors disabled:opacity-40"
                      >
                        {pathLoading
                          ? <Loader2 className="w-3 h-3 animate-spin" />
                          : <Search className="w-3 h-3" />}
                        Cari
                      </button>
                    </div>

                    {/* Path Result */}
                    {pathResult && (
                      <motion.div
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        className="p-2.5 rounded-lg bg-blue-500/5 border border-blue-500/15 space-y-1.5"
                      >
                        <div className="flex items-center justify-between">
                          <span className="text-[9px] font-bold text-blue-400 uppercase">
                            {pathResult.algorithm === "astar" ? "A* Search" : "Dijkstra"} — Jalur Ditemukan
                          </span>
                          <span className="text-[9px] text-text-muted">
                            {pathResult.nodesExplored} node dieksplorasi
                          </span>
                        </div>
                        {pathResult.path.length > 0 ? (
                          <>
                            <div className="flex flex-wrap items-center gap-1">
                              {pathResult.path.map((nodeId, i) => {
                                const node = graphData.nodes.find((n) => n.id === nodeId);
                                return (
                                  <span key={nodeId} className="flex items-center gap-1">
                                    <span className="text-[10px] px-1.5 py-0.5 rounded bg-blue-500/10 text-blue-300 font-medium">
                                      {node?.label || nodeId}
                                    </span>
                                    {i < pathResult.path.length - 1 && (
                                      <span className="text-[9px] text-text-muted">→</span>
                                    )}
                                  </span>
                                );
                              })}
                            </div>
                            <p className="text-[9px] text-text-muted">
                              Biaya jalur: <strong className="text-text-primary">{pathResult.totalCost.toFixed(2)}</strong>
                              {" · "}f(n) = g(n){pathResult.algorithm === "astar" ? " + h(n)" : " saja"}
                            </p>
                          </>
                        ) : (
                          <p className="text-[10px] text-text-muted">Tidak ada jalur langsung ditemukan.</p>
                        )}
                      </motion.div>
                    )}
                  </div>
                )}
              </motion.div>
            </div>
          </div>
        )}

        {/* Graph area */}
        <div className="flex-1 relative" style={{ minHeight: "calc(100vh - 380px)" }}>
          {/* Anotasi Heuristic Search A* (Rekomendasi Dosen / Penguji) */}
          <div className="absolute top-4 left-4 z-20 max-w-sm pointer-events-none">
            <div className="p-3 rounded-xl glass border border-blue-500/20 bg-surface-1/80 backdrop-blur-md shadow-lg space-y-1">
              <div className="flex items-center gap-1.5 text-blue-400 font-bold text-[10px] uppercase tracking-wider">
                <Info className="w-3.5 h-3.5" />
                <span>Anotasi Penelusuran Graf (Week 4)</span>
              </div>
              <p className="text-[10px] text-text-muted leading-relaxed">
                Penentuan rute transmisi hoaks menggunakan prinsip <strong className="text-text-primary">Heuristic Search A*</strong>:
                <br />
                <code className="text-accent font-mono">f(n) = g(n) + h(n)</code>
                <br />
                • <strong className="text-text-primary">g(n)</strong>: Biaya akumulatif jalur aktual (invers kekuatan relasi)
                <br />
                • <strong className="text-text-primary">h(n)</strong>: Estimasi heuristik jarak kategori (<em className="text-blue-300">admissible</em>)
              </p>
            </div>
          </div>

          {loading && (
            <div className="absolute inset-0 flex items-center justify-center z-10">
              <div className="flex flex-col items-center gap-4">
                <div className="relative w-16 h-16 rounded-2xl bg-gradient-to-br from-purple-600 to-blue-600 flex items-center justify-center shadow-glow-md">
                  <Network className="w-8 h-8 text-white animate-pulse" />
                  <div className="absolute -inset-2 rounded-2xl border border-purple-500/20 animate-ping opacity-40" />
                </div>
                <div className="text-center">
                  <p className="text-sm text-text-primary font-medium">Membangun jaringan hoaks...</p>
                  <p className="text-xs text-text-muted mt-1">Menganalisis {">"} 1.000 koneksi topik</p>
                </div>
                <Loader2 className="w-5 h-5 text-purple-400 animate-spin" />
              </div>
            </div>
          )}

          {error && (
            <div className="absolute inset-0 flex items-center justify-center">
              <div className="text-center space-y-4">
                <p className="text-text-muted">{error}</p>
                <button onClick={fetchGraph} className="px-6 py-2.5 rounded-xl bg-accent text-white text-sm hover:bg-blue-500 transition-colors">
                  Coba Lagi
                </button>
              </div>
            </div>
          )}

          {graphData && !loading && (
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              transition={{ duration: 0.5 }}
              className="absolute inset-0"
            >
              <HoaxGraph data={graphData} />
            </motion.div>
          )}
        </div>

        {/* Info strip */}
        <div className="border-t border-white/[0.06] px-4 py-3">
          <p className="text-center text-xs text-text-muted max-w-2xl mx-auto">
            🔗 Ukuran node menunjukkan <strong className="text-text-primary">frekuensi kemunculan</strong> · Tebal garis menunjukkan <strong className="text-text-primary">kekuatan koneksi</strong> ·
            Warna menunjukkan <strong className="text-text-primary">kategori topik</strong> ·
            🤖 Graf diproses dengan <strong className="text-text-primary">A* / Dijkstra (Week 4)</strong>
          </p>
        </div>
      </main>
      <Footer />
    </>
  );
}
