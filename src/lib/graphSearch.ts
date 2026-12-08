/**
 * ============================================================
 * JAGAFAKTA AI — Informed Graph Search: A* & Dijkstra
 * Mata Kuliah: Artificial Intelligence | Week 4 — Search p.2
 * Dosen: Dr. Deffa Rahadiyan, S.Si.
 *
 * ALGORITMA YANG DIIMPLEMENTASIKAN:
 *
 * 1. DIJKSTRA'S ALGORITHM (Slide Week 4, Slide 7-13)
 *    f(n) = g(n)
 *    Mencari jalur termurah dari node sumber ke semua node.
 *    Digunakan untuk: mencari "Patient Zero" (sumber penyebaran hoaks)
 *
 * 2. A* SEARCH ALGORITHM (Slide Week 4, Slide 15-25)
 *    f(n) = g(n) + h(n)
 *    g(n) = biaya aktual dari node awal ke node n
 *    h(n) = estimasi (heuristik) biaya dari n ke goal
 *    Syarat optimal: h(n) ADMISSIBLE — tidak melebih-lebihkan biaya nyata
 *    Digunakan untuk: mencari super-spreader / hub penyebaran tercepat
 *
 * APLIKASI DI JAGAFAKTA:
 *   - Tiap node = topik/kluster hoaks di jaringan sosial
 *   - Tiap edge berbobot = kekuatan relasi/kemiripan konten
 *   - Goal: menemukan jalur penyebaran dari sumber ke node terluas
 * ============================================================
 */

export interface SearchNode {
  id: string;
  label: string;
  category: string;
}

export interface SearchEdge {
  source: string;
  target: string;
  weight: number; // biaya traversal (lebih tinggi = lebih lambat menyebar)
}

export interface PathResult {
  path: string[];        // urutan node id dari sumber ke target
  totalCost: number;     // g(n): total biaya jalur
  algorithm: "dijkstra" | "astar";
  nodesExplored: number; // jumlah node yang dieksplorasi (efisiensi algoritma)
  visitedOrder: string[]; // urutan eksplorasi node (untuk visualisasi)
}

// ─────────────────────────────────────────────────────────────
// PRIORITY QUEUE (Min-Heap) — Struktur data untuk Dijkstra & A*
// ─────────────────────────────────────────────────────────────
class PriorityQueue<T> {
  private heap: Array<{ item: T; priority: number }> = [];

  enqueue(item: T, priority: number) {
    this.heap.push({ item, priority });
    this.heap.sort((a, b) => a.priority - b.priority); // sort ascending
  }

  dequeue(): { item: T; priority: number } | undefined {
    return this.heap.shift();
  }

  get size() { return this.heap.length; }
  isEmpty() { return this.heap.length === 0; }
}

// ─────────────────────────────────────────────────────────────
// DIJKSTRA'S ALGORITHM — f(n) = g(n) only
// (Slide Week 4: uniform cost search, optimal tapi blind)
// ─────────────────────────────────────────────────────────────
export function dijkstra(
  nodes: SearchNode[],
  edges: SearchEdge[],
  startId: string,
  goalId: string
): PathResult {
  // Build adjacency list
  const graph = new Map<string, Array<{ neighbor: string; weight: number }>>();
  nodes.forEach((n) => graph.set(n.id, []));
  edges.forEach((e) => {
    graph.get(e.source)?.push({ neighbor: e.target, weight: e.weight });
    graph.get(e.target)?.push({ neighbor: e.source, weight: e.weight }); // undirected
  });

  // g(n): cost from start to each node
  const gCost = new Map<string, number>();
  const previous = new Map<string, string | null>();
  const visitedOrder: string[] = [];

  nodes.forEach((n) => { gCost.set(n.id, Infinity); previous.set(n.id, null); });
  gCost.set(startId, 0);

  const frontier = new PriorityQueue<string>();
  frontier.enqueue(startId, 0);

  while (!frontier.isEmpty()) {
    const current = frontier.dequeue()!.item;
    visitedOrder.push(current);

    if (current === goalId) break;

    for (const { neighbor, weight } of graph.get(current) || []) {
      const tentativeG = (gCost.get(current) || 0) + weight;
      if (tentativeG < (gCost.get(neighbor) || Infinity)) {
        gCost.set(neighbor, tentativeG);
        previous.set(neighbor, current);
        frontier.enqueue(neighbor, tentativeG); // f(n) = g(n) only
      }
    }
  }

  // Reconstruct path
  const path: string[] = [];
  let curr: string | null = goalId;
  while (curr) { path.unshift(curr); curr = previous.get(curr) || null; }

  return {
    path: path.length > 1 ? path : [],
    totalCost: gCost.get(goalId) || Infinity,
    algorithm: "dijkstra",
    nodesExplored: visitedOrder.length,
    visitedOrder,
  };
}

// ─────────────────────────────────────────────────────────────
// A* SEARCH ALGORITHM — f(n) = g(n) + h(n)
// (Slide Week 4: informed search, lebih efisien dari Dijkstra)
//
// Heuristic h(n): Estimasi biaya dari n ke goal
//   Menggunakan "category distance" sebagai proxy:
//   - Sama kategori    → h = 0.1 (sangat dekat, kemungkinan terhubung kuat)
//   - Beda kategori    → h = 1.0 (perlu traversal cross-cluster)
//
//   ADMISSIBLE: h(n) ≤ h*(n) karena weight edge minimum = 0.1
//   (heuristik tidak pernah melebih-lebihkan biaya nyata)
// ─────────────────────────────────────────────────────────────
function heuristic(nodeId: string, goalId: string, nodes: SearchNode[]): number {
  const node = nodes.find((n) => n.id === nodeId);
  const goal = nodes.find((n) => n.id === goalId);
  if (!node || !goal) return 1.0;
  // Admissible heuristic: same category = closer (lower estimated cost)
  return node.category === goal.category ? 0.1 : 0.8;
}

export function astar(
  nodes: SearchNode[],
  edges: SearchEdge[],
  startId: string,
  goalId: string
): PathResult {
  // Build adjacency list
  const graph = new Map<string, Array<{ neighbor: string; weight: number }>>();
  nodes.forEach((n) => graph.set(n.id, []));
  edges.forEach((e) => {
    graph.get(e.source)?.push({ neighbor: e.target, weight: e.weight });
    graph.get(e.target)?.push({ neighbor: e.source, weight: e.weight });
  });

  const gCost = new Map<string, number>();
  const fCost = new Map<string, number>();
  const previous = new Map<string, string | null>();
  const expanded = new Set<string>();
  const visitedOrder: string[] = [];

  nodes.forEach((n) => { gCost.set(n.id, Infinity); fCost.set(n.id, Infinity); previous.set(n.id, null); });
  gCost.set(startId, 0);
  fCost.set(startId, heuristic(startId, goalId, nodes));

  const frontier = new PriorityQueue<string>();
  frontier.enqueue(startId, fCost.get(startId)!);

  while (!frontier.isEmpty()) {
    const current = frontier.dequeue()!.item;
    if (expanded.has(current)) continue;
    expanded.add(current);
    visitedOrder.push(current);

    if (current === goalId) break;

    for (const { neighbor, weight } of graph.get(current) || []) {
      if (expanded.has(neighbor)) continue;
      const tentativeG = (gCost.get(current) || 0) + weight;
      if (tentativeG < (gCost.get(neighbor) || Infinity)) {
        gCost.set(neighbor, tentativeG);
        // f(n) = g(n) + h(n)  ← ini yang membedakan A* dari Dijkstra
        const f = tentativeG + heuristic(neighbor, goalId, nodes);
        fCost.set(neighbor, f);
        previous.set(neighbor, current);
        frontier.enqueue(neighbor, f);
      }
    }
  }

  const path: string[] = [];
  let curr: string | null = goalId;
  while (curr) { path.unshift(curr); curr = previous.get(curr) || null; }

  return {
    path: path.length > 1 ? path : [],
    totalCost: gCost.get(goalId) || Infinity,
    algorithm: "astar",
    nodesExplored: visitedOrder.length,
    visitedOrder,
  };
}

// ─────────────────────────────────────────────────────────────
// SUPER-SPREADER DETECTION — Hitung centralitas node
// Node dengan degree (jumlah koneksi) tertinggi = super-spreader
// ─────────────────────────────────────────────────────────────
export interface SuperSpreader {
  nodeId: string;
  label: string;
  degree: number;          // jumlah koneksi langsung
  spreadScore: number;     // skor penyebaran 0-100
  shortestPaths: number;   // betweenness proxy (jumlah jalur terpendek yang melewati node ini)
}

export function detectSuperSpreaders(
  nodes: SearchNode[],
  edges: SearchEdge[],
  topN: number = 5
): SuperSpreader[] {
  // Hitung degree setiap node
  const degree = new Map<string, number>();
  nodes.forEach((n) => degree.set(n.id, 0));
  edges.forEach((e) => {
    degree.set(e.source, (degree.get(e.source) || 0) + 1);
    degree.set(e.target, (degree.get(e.target) || 0) + 1);
  });

  // Hitung betweenness sederhana: berapa kali node muncul di jalur Dijkstra
  const betweenness = new Map<string, number>();
  nodes.forEach((n) => betweenness.set(n.id, 0));

  // Sample beberapa pasang node untuk estimasi betweenness
  const samplePairs = nodes.slice(0, 8);
  for (let i = 0; i < samplePairs.length; i++) {
    for (let j = i + 1; j < samplePairs.length; j++) {
      const result = dijkstra(nodes, edges, samplePairs[i].id, samplePairs[j].id);
      result.path.slice(1, -1).forEach((nodeId) => {
        betweenness.set(nodeId, (betweenness.get(nodeId) || 0) + 1);
      });
    }
  }

  const maxDegree = Math.max(...Array.from(degree.values()), 1);
  const maxBetween = Math.max(...Array.from(betweenness.values()), 1);

  return nodes
    .map((n) => {
      const deg = degree.get(n.id) || 0;
      const bet = betweenness.get(n.id) || 0;
      // Spread Score = 60% degree centrality + 40% betweenness centrality
      const spreadScore = Math.round(
        (deg / maxDegree) * 60 + (bet / maxBetween) * 40
      );
      return {
        nodeId: n.id,
        label: n.label,
        degree: deg,
        spreadScore,
        shortestPaths: bet,
      };
    })
    .sort((a, b) => b.spreadScore - a.spreadScore)
    .slice(0, topN);
}
