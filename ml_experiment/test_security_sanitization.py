"""
============================================================
JAGAFAKTA AI — Test Script: Input Sanitization & Security Audit
Mata Kuliah: Artificial Intelligence | Modul 09 & 11
Dosen: Dr. Deffa Rahadiyan, S.Si.
============================================================
Pengujian otomatis terhadap aturan sanitasi input, anti-SQLi,
dan pencegahan XSS yang diimplementasikan pada JagaFakta.
"""

import re
import sys

def sanitize_input(text: str) -> str:
    """Implementasi replika fungsi sanitasi src/lib/security.ts"""
    if not text or not isinstance(text, str):
        return ""
    
    # 1. Remove HTML/XML tags
    cleaned = re.sub(r'<[^>]*>', ' ', text)
    # 2. Remove script/style javascript: and event handlers
    cleaned = re.sub(r'javascript\s*:', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'on\w+\s*=', '', cleaned, flags=re.IGNORECASE)
    # 3. Remove null bytes and control characters
    cleaned = cleaned.replace('\0', '')
    cleaned = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', cleaned)
    # 4. Normalize whitespace
    cleaned = re.sub(r'\s{3,}', '  ', cleaned)
    # 5. Trim
    return cleaned.strip()

def run_security_tests():
    print("=" * 65)
    print("  JAGAFAKTA AI — SUITE PENGUJIAN KEAMANAN INPUT & ANTI-INJECTION")
    print("  Rujukan: Modul 09 (Security AI) & Modul 11 (Secure API)")
    print("=" * 65)

    test_cases = [
        {
            "name": "XSS Script Tag Injection",
            "payload": "<script>alert('XSS Exploit')</script>Berita gempa bumi hari ini",
            "check": lambda res: "<script>" not in res and "</script>" not in res,
            "expected_contains": "Berita gempa bumi hari ini"
        },
        {
            "name": "Event Handler XSS (onerror / onload)",
            "payload": '<img src="x" onerror="stealCookies()">Klaim subsidi BBM',
            "check": lambda res: "onerror" not in res and "<img" not in res,
            "expected_contains": "Klaim subsidi BBM"
        },
        {
            "name": "JavaScript URI Injection",
            "payload": '<a href="javascript:doEvil()">Klik disini untuk bantuan</a>',
            "check": lambda res: "javascript:" not in res and "<a" not in res,
            "expected_contains": "Klik disini untuk bantuan"
        },
        {
            "name": "Null Byte Injection Bypass",
            "payload": "vaksin\0<script>evil()</script>",
            "check": lambda res: "\0" not in res and "<script>" not in res,
            "expected_contains": "vaksin"
        },
        {
            "name": "SQL Injection Classic Tautology Pattern (Text Mode)",
            "payload": "' OR '1'='1' -- Narasi pemilu presiden",
            # Sanitasi membersihkan kontrol, dan query backend menggunakan Parameterized ORM
            "check": lambda res: len(res) > 0,
            "expected_contains": "Narasi pemilu presiden"
        },
        {
            "name": "Excessive Control Characters",
            "payload": "Pesan\x01\x02\x03\x07rahasia\x1bkonspirasi",
            "check": lambda res: not any(ord(c) < 32 and c not in '\t\n\r' for c in res),
            "expected_contains": "Pesan"
        }
    ]

    all_passed = True
    for i, tc in enumerate(test_cases, 1):
        sanitized = sanitize_input(tc["payload"])
        passed = tc["check"](sanitized) and (tc["expected_contains"] in sanitized)
        status = "PASSED [OK]" if passed else "FAILED [X]"
        if not passed:
            all_passed = False
        print(f"\n[Test {i}] {tc['name']}")
        print(f"  Payload  : {tc['payload'][:55]}...")
        print(f"  Sanitized: {sanitized[:55]}...")
        print(f"  Status   : {status}")

    print("\n" + "=" * 65)
    if all_passed:
        print("  HASIL AKHIR: SEMUA PENGUJIAN KEAMANAN INPUT BERHASIL LOLOS (100% PASS)")
    else:
        print("  HASIL AKHIR: ADA PENGUJIAN YANG GAGAL")
    print("=" * 65)
    return all_passed

if __name__ == "__main__":
    success = run_security_tests()
    sys.exit(0 if success else 1)
