/**
 * ============================================================
 * JAGAFAKTA AI — Security Module
 * Mata Kuliah: Artificial Intelligence | Modul 09 — Keamanan AI
 * Dosen: Dr. Deffa Rahadiyan, S.Si.
 *
 * ARSITEKTUR KEAMANAN (Slide Modul 09):
 *   - Input Sanitization : Strip HTML tags, control chars, SQL injection patterns
 *   - Defense in Depth   : Multi-layer validation (client → API → DB)
 *   - Parameterized Queries: Supabase SDK auto-parameterizes all queries
 *   - Rate Limiting       : IP-based via Redis Upstash (implemented in route.ts)
 *   - Content Length      : Max 3000 chars enforced before processing
 *
 * ANCAMAN YANG DIATASI (OWASP Top 10 relevan):
 *   A03 — Injection       : sanitizeInput() strips HTML & script tags
 *   A05 — Security Misconfig: env variables tidak di-expose ke client
 *   A07 — Auth Failure    : Rate limiting per-IP mencegah brute force
 * ============================================================
 */

/**
 * Sanitasi input teks: hapus HTML tags, script injection, karakter kontrol.
 * Dijalankan sebelum teks dikirim ke Gemini API atau disimpan ke database.
 *
 * @param text - Raw user input
 * @returns Sanitized text safe for processing
 */
export function sanitizeInput(text: string): string {
  if (!text || typeof text !== "string") return "";

  return text
    // 1. Remove HTML/XML tags (XSS prevention)
    .replace(/<[^>]*>/g, " ")
    // 2. Remove script/style content (defense in depth)
    .replace(/javascript\s*:/gi, "")
    .replace(/on\w+\s*=/gi, "")
    // 3. Remove null bytes and control characters (SQL/NoSQL injection)
    .replace(/\0/g, "")
    .replace(/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/g, "")
    // 4. Normalize excessive whitespace
    .replace(/\s{3,}/g, "  ")
    // 5. Trim
    .trim();
}

/**
 * Validasi apakah URL aman (bukan javascript: atau data: scheme)
 */
export function sanitizeUrl(url: string): string | null {
  try {
    const parsed = new URL(url);
    if (!["http:", "https:"].includes(parsed.protocol)) return null;
    return parsed.toString();
  } catch {
    return null;
  }
}

/**
 * Log security event (untuk audit trail)
 */
export function logSecurityEvent(event: {
  type: "rate_limit" | "invalid_input" | "sanitized";
  ip?: string;
  details?: string;
}) {
  console.warn(`[SECURITY][${event.type.toUpperCase()}]`, event.ip || "unknown", event.details || "");
}
