# ARSITEKTUR KEAMANAN JARINGAN BERTINGKAT & PERLINDUNGAN SISTEM JAGAFAKTA AI
**Mata Kuliah:** Artificial Intelligence (AI)  
**Dosen Pengampu:** Dr. Deffa Rahadiyan, S.Si.  
**Rujukan Materi:** Modul 09 (Keamanan Jaringan & Sistem AI) & Modul 11 (Keamanan Data & Web API)

---

## 1. Diagram Topologi Jaringan: Multi-Tier Firewall with Demilitarized Zone (DMZ)

Sesuai dengan prinsip **Defense-in-Depth** dan **Network Segmentation** pada Modul 09, JagaFakta mengisolasi komponen antarmuka publik, mesin analitik AI/DSS, dan basis data persistent ke dalam tier terpisah dengan firewall inspeksi paket bertingkat.

```mermaid
graph TD
    User["🌐 Internet / Klien Publik<br/>(Browser / Mobile User)"]
    
    subgraph EdgeTier["Edge Security & Perimeter Layer (Cloudflare / Edge CDN)"]
        WAF["🛡️ Web Application Firewall (WAF)<br/>• Anti-DDoS & Bot Mitigation<br/>• Rate Limiting (Upstash Redis)<br/>• TLS 1.3 Termination"]
    end

    subgraph DMZ["DMZ (Demilitarized Zone) - Tier 1"]
        NextServer["⚡ JagaFakta Web App & API Gateway (Next.js 15)<br/>• /api/check (Sanitasi Input & Regex Filter)<br/>• /api/graph (A* / Dijkstra Graph Service)<br/>• Expert System Rule Engine (Forward Chaining)"]
    end

    subgraph InternalSecure["Internal Secure Zone - Tier 2 (Private Network)"]
        subgraph EngineCluster["Inference & DSS Processing"]
            SAWEngine["📊 Decision Support System (SAW Method)<br/>• Pembobotan Kriteria C1-C5"]
            GeminiClient["🤖 Gemini Pro Multi-Modal Integration<br/>• Outbound-only TLS API Call"]
        end

        subgraph DataCluster["Data & Persistence Layer"]
            SupabaseDB[("🗄️ PostgreSQL Database (Supabase)<br/>• Parameterized ORM / Anti-SQLi<br/>• Row Level Security (RLS)<br/>• Encrypted at Rest (AES-256)")]
            RedisCache[("⚡ Upstash Redis Cache<br/>• In-memory Content Hash Cache<br/>• IP Rate Limiter Registry")]
        end
    end

    User -->|HTTPS :443| WAF
    WAF -->|Inspected Traffic| NextServer
    NextServer -->|Internal RPC / Logic| SAWEngine
    NextServer -->|Outbound HTTPS| GeminiClient
    NextServer -->|Parameterized Query Only| SupabaseDB
    NextServer -->|Key-Value Query| RedisCache
```

---

## 2. Mekanisme Keamanan Bertingkat (Defense-in-Depth)

### A. Pencegahan Injeksi (Anti-SQLi & Anti-XSS) - Modul 11
1. **Input Sanitization (`src/lib/security.ts`)**:
   - Menghapus tag HTML/XML (`<script>`, `<iframe>`, `onload=`, dll.).
   - Menghilangkan *null bytes* (`\0`) dan *control characters* (`\x00-\x1F`) yang sering dipakai untuk teknik SQL/NoSQL bypass.
   - Normalisasi spasi dan pembatasan panjang karakter (maksimal 3.000 karakter).
2. **Parameterized Query (Supabase SDK)**:
   - Seluruh interaksi database dilakukan melalui driver Supabase dengan query terparameterisasi (`.from("fact_checks").insert({...})`).
   - Tidak ada konstruksi query string mentah (`SELECT * FROM table WHERE input = '` + input + `'`), sehingga 100% kebal terhadap SQL Injection klasik (`' OR '1'='1`).

### B. Network Segmentation & DMZ Protection - Modul 09
1. **Perimeter Firewall (Tier 1)**:
   - Membatasi lalu lintas masuk hanya pada port standar web (HTTPS 443).
   - Rate limiting 10 request/menit per IP address via Redis sliding window algorithm untuk mencegah Denial-of-Service (DoS).
2. **Internal Firewall (Tier 2)**:
   - Database Supabase dan Redis **tidak pernah** terekspos langsung ke IP publik klien.
   - Akses data eksklusif hanya dapat dilakukan dari backend Next.js API route via `SUPABASE_SERVICE_ROLE_KEY` (disimpan dalam server-side environment variables, tidak pernah dibocorkan ke client bundle).

---

## 3. Matriks Pengujian Keamanan Input (Sanitization Test Matrix)

| Vektor Serangan | Payload Uji | Tindakan Sistem | Status |
| :--- | :--- | :--- | :--- |
| **SQL Injection (Tautology)** | `' OR '1'='1' --` | Diproses sebagai literal string terparameterisasi, sanitasi kontrol karakter | **PASSED (Aman)** |
| **SQL Injection (UNION)** | `test' UNION SELECT username, password FROM users--` | Tidak dieksekusi sebagai perintah SQL; DB menggunakan prepared statement | **PASSED (Aman)** |
| **Stored XSS** | `<script>alert('pwned')</script>` | Tag `<script>` distrip penuh oleh `sanitizeInput()` | **PASSED (Aman)** |
| **Event-based XSS** | `<img src=x onerror=alert(1)>` | Tag dan event handler `onerror=` dihapus total | **PASSED (Aman)** |
| **Buffer/Length Overflow** | Input teks > 3.000 karakter | Ditolak langsung di API validator dengan respon HTTP 400 | **PASSED (Aman)** |
| **Null Byte Poisoning** | `fakta\0evil_command` | Karakter `\0` dibersihkan sebelum mencapai engine AI | **PASSED (Aman)** |
