#!/usr/bin/env python3
"""verify_public_repo.py — automated security + quality verification for the
MCPLIX Agent Skills & MCP Directory (public draft).

Run from anywhere:  python3 projects/joyleestudio-skills-public/verify_public_repo.py
Exit code 0 and "ALL PASS (0 issues)" only when every check passes.

What it checks
  A. Required files, file-type hygiene (no server code / secrets files)
  B. Content leak scan (internal paths, secrets/tokens, personal PII, emoji-free claims guard)
  C. JSON syntax + manifest semantics (.well-known/mcp.json == mcp.json, 10 live endpoints, honest MCPize status)
  D. XML syntax (sitemap.xml) + every <loc> maps to a real file in the repo
  E. HTML + JSON-LD syntax (index.html, mcp.json json_ld: WebSite + SoftwareApplication + FAQPage), zero external requests
  F. URL allow-list across all docs + canonical URL consistency (endpoints / registry IDs / Glama / MCPize)
  G. MCPize honesty wording (Invoice #7 / CS #8 = direct link; Marketplace review pending — never listed)
  H. Skill frontmatter (name / description EN+KO triggers / metadata), live demo receipts
  I. Directory listings: length-measured blurbs, sections, verified-performance-number guard (no fabricated metrics)
"""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
SELF = Path(__file__).resolve()

BASE = "https://imloveleejoy-code.github.io/joyleestudio-agent-skills"
HUB = "https://imloveleejoy-code.github.io/joyleestudio-tools"

CORE_STATEMENT = (
    "Core server code is proprietary/private; this repository contains public documentation, "
    "schemas, and agent skills only."
)

# ---------------------------------------------------------------------------
# Canonical expectations (verified 2026-12-22 HST: hub data/tools.json, deploy records)
# id, order, endpoint, health, registry_id, glama_score, mcpize_url, mcpize_status, tools
# ---------------------------------------------------------------------------
CANONICAL = [
    ("completion-receipt-qa", 1, "https://completion-receipt-mcp.onrender.com/mcp", "https://completion-receipt-mcp.onrender.com/health", "io.github.imloveleejoy-code/completion-receipt-qa", 3.9, "https://mcpize.com/mcp/completionreceiptqa", "listed", ["audit_single_asset", "audit_asset_bundle"]),
    ("roblox-glb-spec-qa", 2, "https://roblox-glb-qa-mcp.onrender.com/mcp", "https://roblox-glb-qa-mcp.onrender.com/health", "io.github.imloveleejoy-code/roblox-glb-spec-qa", 4.3, "https://mcpize.com/mcp/robloxglbqamcp", "listed", ["validate_roblox_glb", "validate_roblox_glb_batch"]),
    ("web-seo-a11y", 3, "https://web-seo-a11y-mcp.onrender.com/mcp", "https://web-seo-a11y-mcp.onrender.com/health", "io.github.imloveleejoy-code/web-seo-a11y", 4.4, "https://mcpize.com/mcp/webseoa11y", "listed", ["audit_web_page", "check_color_contrast"]),
    ("youtube-hook-analyzer", 4, "https://youtube-transcript-hook-mcp.onrender.com/mcp", "https://youtube-transcript-hook-mcp.onrender.com/health", "io.github.imloveleejoy-code/youtube-transcript-hook", 4.0, None, None, ["extract_transcript_hook", "extract_transcript_batch"]),
    ("global-size-converter", 5, "https://global-size-converter-mcp.onrender.com/mcp", "https://global-size-converter-mcp.onrender.com/health", "io.github.imloveleejoy-code/global-size-converter", 4.2, None, None, ["convert_single_size", "convert_size_chart_bundle", "list_supported_categories"]),
    ("tastefullyjoy-kitchen", 6, "https://tastefullyjoy-kitchen-mcp.onrender.com/mcp", "https://tastefullyjoy-kitchen-mcp.onrender.com/health", "io.github.imloveleejoy-code/tastefullyjoy-kitchen", 4.1, None, None, ["scale_recipe", "convert_cooking_unit", "convert_appliance", "decode_allergens", "calc_kimchi_salt"]),
    ("invoice-receipt-qa", 7, "https://invoice-receipt-qa-mcp.onrender.com/mcp", "https://invoice-receipt-qa-mcp.onrender.com/health", "io.github.imloveleejoy-code/invoice-receipt-qa", 4.6, "https://mcpize.com/mcp/invoicereceiptqa", "pending", ["audit_invoice_math", "detect_duplicate_charges", "screen_invoice_fraud", "normalize_financial_fields", "calc_margin_breakeven"]),
    ("cs-review-qa", 8, "https://cs-review-qa-mcp.onrender.com/mcp", "https://cs-review-qa-mcp.onrender.com/health", "io.github.imloveleejoy-code/cs-review-qa", 4.6, "https://mcpize.com/mcp/csreviewqa", "pending", ["audit_cs_reply", "detect_spam_review", "check_refund_eligibility", "redact_pii", "check_tone_brand"]),
    ("roblox-ugc-policy", 9, "https://roblox-ugc-policy-mcp.onrender.com/mcp", "https://roblox-ugc-policy-mcp.onrender.com/health", "io.github.imloveleejoy-code/roblox-ugc-policy", 4.5, None, None, ["audit_ugc_metadata", "validate_attachment_category", "check_texture_policy", "triage_ugc_rejection", "calc_ugc_robux_net"]),
    ("grain-woodworking", 10, "https://grain-woodworking-mcp.onrender.com/mcp", "https://grain-woodworking-mcp.onrender.com/health", "io.github.imloveleejoy-code/grain-woodworking", 4.6, None, None, ["convert_wood_length", "calc_board_feet", "lookup_lumber_size", "lookup_wood_term", "convert_hardware_grit"]),
]

SKILLS = {
    "reply-guard": {"server": "cs-review-qa", "endpoint": "https://cs-review-qa-mcp.onrender.com/mcp"},
    "invoice-guard": {"server": "invoice-receipt-qa", "endpoint": "https://invoice-receipt-qa-mcp.onrender.com/mcp"},
    "ship-check": {"server": "web-seo-a11y", "endpoint": "https://web-seo-a11y-mcp.onrender.com/mcp"},
}

REQUIRED_FILES = [
    "README.md",
    "llms.txt",
    "llms-full.txt",
    "LICENSE",
    "CONTRIBUTING.md",
    "DIRECTORY_LISTINGS.md",
    "PUBLISH_CHECKLIST.md",
    "robots.txt",
    "sitemap.xml",
    ".nojekyll",
    ".well-known/mcp.json",
    "mcp.json",
    "index.html",
    "verify_public_repo.py",
    "skills/reply-guard/SKILL.md",
    "skills/reply-guard/README.md",
    "skills/invoice-guard/SKILL.md",
    "skills/invoice-guard/README.md",
    "skills/ship-check/SKILL.md",
    "skills/ship-check/README.md",
    "skills/reply-guard/examples/demo_01_pii_refund_ko.json",
    "skills/reply-guard/examples/demo_02_angry_review_en.json",
    "skills/reply-guard/examples/demo_03_clean_pass_en.json",
    "skills/invoice-guard/examples/demo_01_math_error_fix_en.json",
    "skills/invoice-guard/examples/demo_02_phishing_dup_strict_en.json",
    "skills/invoice-guard/examples/demo_03_clean_pass_ko.json",
    "skills/ship-check/examples/demo_01_example_com_head_en.json",
    "skills/ship-check/examples/demo_02_ogpme_broken_links_en.json",
    "skills/ship-check/examples/demo_03_hn_a11y_contrast_en.json",
]

DOC_URL_FILES = [
    "README.md", "llms.txt", "llms-full.txt", "CONTRIBUTING.md", "DIRECTORY_LISTINGS.md",
    "PUBLISH_CHECKLIST.md", "index.html", "robots.txt", "sitemap.xml", "mcp.json",
    ".well-known/mcp.json", "LICENSE",
    "skills/reply-guard/SKILL.md", "skills/reply-guard/README.md",
    "skills/invoice-guard/SKILL.md", "skills/invoice-guard/README.md",
    "skills/ship-check/SKILL.md", "skills/ship-check/README.md",
]

TEXT_EXT = {".md", ".txt", ".json", ".xml", ".html", ".py"}

# Synthetic / example domains that are allowed in documentation and demo receipts
ALLOWED_EMAIL_DOMAINS = {
    "example.com", "example.org", "example.net",
    "brand.com", "acmeprinting.com", "acme-payments.com", "acme-invoice.net", "northwind-office.com",
}
FORBIDDEN_EMAIL_DOMAINS = {"gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "naver.com", "kakao.com", "icloud.com"}

ALLOWED_NUMERIC_TOKENS = {
    # verified performance / reliability values only (see README §Verified performance & reliability specs)
    "~2.5 ms", "~3 ms", "292.9 ms", "5 ms",
    "0.50 s", "0.09 s", "0.19 s", "0.087 s", "0.101 s", "0.097 s", "0.090 s", "0.100 s", "0.088 s", "0.092 s",
    "0.5–1.3 s", "0.5-1.3 s", "~0.5 s", "~0.8 s",
    "24.5 MB", "~24 MB", "28.3 MB",
    "3.3 KB", "5.8 KB",
    "~50 s", "50 s", "90 s", "60 s",   # cold start, client timeout, rate-limit window
}
UNVERIFIED_PERF_TOKENS = ["0.70 ms", "25.9 MB", "1.12 ms", "25.6 MB"]  # steering-cited values not found in source records

HYPE_PATTERNS = [
    r"\b100%\s*accurate\b", r"\bzero[-\s]latency\b", r"\binstantaneous\b", r"\bfastest\b",
    r"world'?s\s+best", r"#1\s+MCP", r"\bunbeatable\b", r"guaranteed\s+(?:accuracy|pass|result)",
    r"\bnumber\s+one\b", r"\bblazing\s+fast\b",
]

# ---------------------------------------------------------------------------
results: list[tuple[str, str, bool, str]] = []


def check(cid: str, name: str, ok: bool, detail: str = "") -> bool:
    results.append((cid, name, bool(ok), detail))
    return bool(ok)


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def all_repo_files() -> list[Path]:
    out = []
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file():
            continue
        if any(part in (".git", "__pycache__") for part in p.parts):
            continue
        out.append(p)
    return out


def url_allowed(u: str, demo: bool = False) -> bool:
    try:
        p = urlparse(u)
    except ValueError:
        return False
    if p.scheme not in ("http", "https"):
        return False
    h = (p.hostname or "").lower()
    path = p.path or "/"
    if h == "imloveleejoy-code.github.io":
        return path.startswith("/joyleestudio-agent-skills") or path.startswith("/joyleestudio-tools")
    if h.endswith(".onrender.com"):
        return path in ("/mcp", "/health", "/") or h in ("$h.onrender.com", "${h}.onrender.com")  # shell template in the publish checklist
    if h == "registry.modelcontextprotocol.io":
        return path.startswith("/v0.1/servers")
    if h == "glama.ai":
        return path.startswith("/mcp/connectors")
    if h == "mcpize.com":
        return path == "/mcp" or path.startswith("/mcp/")
    if h == "apify.com":
        return path in (
            "/joyleestudio/invoice-receipt-qa",
            "/joyleestudio/cs-review-qa",
            "/joyleestudio/web-seo-a11y",
            "/joyleestudio/roblox-glb-spec-qa",
        )
    if h in (
        "joyleestudio--invoice-receipt-qa.apify.actor",
        "joyleestudio--cs-review-qa.apify.actor",
        "joyleestudio--web-seo-a11y.apify.actor",
        "joyleestudio--roblox-glb-spec-qa.apify.actor",
    ):
        return path == "/mcp"
    if h == "github.com":
        return path.startswith("/imloveleejoy-code/joyleestudio-agent-skills")
    if h == "schema.org":
        return True
    if h == "www.sitemaps.org":
        return path == "/schemas/sitemap/0.9"  # XML namespace of the sitemap protocol
    if h in ("example.com", "www.example.com"):
        return True
    if h == "ogp.me":
        return True
    if h == "news.ycombinator.com":
        return True
    if h == "www.w3.org":
        return path.startswith("/WAI")
    if h == "en.wikipedia.org":
        return path in ("/wiki/QName", "/wiki/CURIE")
    if demo and h in ("your-domain", "www.your-domain"):
        return True
    return False


URL_RE = re.compile(r"https?://[^\s\)\]\}\"'<>`&\\]+")


def extract_urls(text: str) -> list[str]:
    out = []
    for m in URL_RE.finditer(text):
        u = m.group(0).rstrip(".,;:!*_)]}'\"`")
        out.append(u)
    return out


def iter_json_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from iter_json_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from iter_json_strings(v)


def main() -> int:
    # ------------------------------------------------------------------ A
    missing = [f for f in REQUIRED_FILES if not (ROOT / f).is_file()]
    check("A1", "All required files present", not missing, f"{len(REQUIRED_FILES)} required; missing: {missing or 'none'}")

    files = all_repo_files()
    rel_files = [p.relative_to(ROOT).as_posix() for p in files]
    bad_ext_files = []
    forbidden_names = re.compile(r"(^|/)(\.env(\..*)?|.*\.pem|.*\.key|.*\.p12|.*\.sqlite|.*\.db|.*\.log|.*\.sh|.*\.bat|.*\.ps1|.*\.toml|.*\.yml|.*\.yaml|.*\.zip|.*\.wav|.*\.png|.*\.jpg|.*\.pyc)$", re.I)
    for rel in rel_files:
        if forbidden_names.search(rel):
            bad_ext_files.append(rel)
        low = rel.lower()
        if low.endswith(".py") and rel != "verify_public_repo.py":
            bad_ext_files.append(rel)
    check("A2", "No server code / secrets / binary files (only verify_public_repo.py is .py)", not bad_ext_files, f"files: {len(rel_files)}; offenders: {bad_ext_files or 'none'}")

    empty_files = [rel for rel in rel_files if rel != ".nojekyll" and (ROOT / rel).stat().st_size == 0]
    check("A3", "No unintended empty files", not empty_files, f"empty (excluding .nojekyll): {empty_files or 'none'}")

    total_bytes = sum((ROOT / rel).stat().st_size for rel in rel_files)

    # ------------------------------------------------------------------ B
    scan_files = [rel for rel in rel_files if rel != "verify_public_repo.py" and (ROOT / rel).suffix in TEXT_EXT]
    leak_patterns = {
        "internal workspace path": re.compile(r"/workspace\b|handoffs/|projects/(?:skills-|joyleestudio-|mcp-|apify-launch)|memory/(?:history|episodes|topics)|USER\.md|SOUL\.md"),
        "absolute local path": re.compile(r"(?<![A-Za-z0-9])/(?:Users|home)/[A-Za-z0-9._-]+|C:\\\\Users\\\\|file://"),
        "credential / secret": re.compile(r"sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{20,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|os\.environ|client_secret\s*[=:]|password\s*[=:]|Bearer\s+[A-Za-z0-9._-]{20,}"),
    }
    leak_hits = []
    for rel in scan_files:
        text = read(rel)
        for label, rx in leak_patterns.items():
            for m in rx.finditer(text):
                leak_hits.append(f"{rel}: {label}: {m.group(0)[:60]!r}")
    check("B1", "Leak scan: internal paths / credentials / secrets = 0", not leak_hits, f"scanned {len(scan_files)} files; hits: {leak_hits[:5] or 'none'}")

    email_rx = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
    masked_ok = lambda e: ("*" in e.split("@")[0]) or ("*" in e.split("@")[1])
    pii_email_hits = []
    for rel in scan_files:
        for m in email_rx.finditer(read(rel)):
            e = m.group(0)
            dom = e.rsplit("@", 1)[1].lower()
            if masked_ok(e) or dom in ALLOWED_EMAIL_DOMAINS:
                continue
            pii_email_hits.append(f"{rel}: {e}")
    check("B2", "PII scan: only synthetic/example e-mail domains (or masked) = 0 violations", not pii_email_hits, f"hits: {pii_email_hits[:5] or 'none'}")

    phone_rx = re.compile(r"(?<!\d)(?:\+?1[\s.\-]?)?(?:\(?\d{3}\)?[\s.\-]){1,2}\d{4}(?!\d)")
    pii_phone_hits = []
    for rel in scan_files:
        text = read(rel)
        for m in phone_rx.finditer(text):
            tok = m.group(0)
            digits = re.sub(r"\D", "", tok)
            # allow synthetic 555-01xx numbers and dotted/version-like / numeric-decimal strings handled by \d{4} boundary
            if "555" in digits and digits.endswith(("0100", "0101", "0199")) or digits.startswith("555"):
                continue
            if "." in tok and not re.search(r"[\s\-)]\d{4}$", tok):
                continue
            pii_phone_hits.append(f"{rel}: {tok}")
    # drop obvious non-phone matches (dates like 2026-12-22 -> 4-digit-only tail, JSON-LD numbers)
    pii_phone_hits = [h for h in pii_phone_hits if not re.search(r"(20\d\d|19\d\d)", h.split(": ")[-1])]
    check("B3", "PII scan: no personal phone numbers (synthetic 555 only)", not pii_phone_hits, f"hits: {pii_phone_hits[:5] or 'none'}")

    card_rx = re.compile(r"(?<!\d)(?:\d{4}[\s\-]){3}\d{4}(?!\d)")
    pii_card_hits = []
    for rel in scan_files:
        for m in card_rx.finditer(read(rel)):
            pii_card_hits.append(f"{rel}: {m.group(0)}")
    check("B4", "PII scan: no raw card-like / national-ID digit sequences", not pii_card_hits, f"hits: {pii_card_hits[:5] or 'none'}")

    personal_rx = re.compile(r"joylee4|@joylee|764-1757|7641757", re.I)
    personal_hits = [rel for rel in scan_files if personal_rx.search(read(rel))]
    check("B5", "PII scan: no personal handle / phone from the owner's profile", not personal_hits, f"hits: {personal_hits or 'none'}")

    hype_hits = []
    for rel in scan_files:
        for rx in HYPE_PATTERNS:
            for m in re.finditer(rx, read(rel), re.I):
                hype_hits.append(f"{rel}: {m.group(0)}")
    check("B6", "No hype / unverifiable superlative claims", not hype_hits, f"hits: {hype_hits[:5] or 'none'}")

    # ------------------------------------------------------------------ C
    json_files = [rel for rel in rel_files if rel.endswith(".json")]
    bad_json = []
    for rel in json_files:
        try:
            json.loads(read(rel))
        except Exception as exc:  # noqa: BLE001
            bad_json.append(f"{rel}: {exc}")
    check("C1", "All JSON files parse (incl. .well-known/mcp.json, mcp.json, 9 demo receipts)", not bad_json, f"parsed {len(json_files)} JSON files; errors: {bad_json[:3] or 'none'}")

    manifest_text = read(".well-known/mcp.json")
    mirror_text = read("mcp.json")
    check("C2", "mcp.json mirror is byte-identical to .well-known/mcp.json", manifest_text == mirror_text, f"{len(manifest_text)} bytes vs {len(mirror_text)} bytes")

    try:
        m = json.loads(manifest_text)
    except Exception:  # noqa: BLE001
        m = {}
    servers = m.get("servers", []) if isinstance(m, dict) else []
    check("C3", "Manifest lists exactly 10 servers with unique ids and endpoints", len(servers) == 10 and len({s.get("id") for s in servers}) == 10 and len({s.get("endpoint") for s in servers}) == 10, f"servers: {len(servers)}")

    sem_errors = []
    by_id = {s.get("id"): s for s in servers}
    for cid, order, ep, health, reg_id, score, mcpize_url, mcpize_status, tools in CANONICAL:
        s = by_id.get(cid)
        if not s:
            sem_errors.append(f"missing server {cid}")
            continue
        if s.get("endpoint") != ep: sem_errors.append(f"{cid}: endpoint mismatch")
        if s.get("health") != health: sem_errors.append(f"{cid}: health mismatch")
        if s.get("registry", {}).get("id") != reg_id: sem_errors.append(f"{cid}: registry id mismatch")
        if s.get("glama", {}).get("tdqs_grade") != "A" or abs(float(s.get("glama", {}).get("tdqs_score", 0)) - score) > 1e-9: sem_errors.append(f"{cid}: glama score mismatch")
        suffix = reg_id.split("/")[-1]
        if s.get("registry", {}).get("url") != f"https://registry.modelcontextprotocol.io/v0.1/servers/io.github.imloveleejoy-code%2F{suffix}/versions/1.0.0": sem_errors.append(f"{cid}: registry url mismatch")
        if s.get("glama", {}).get("url") != f"https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/{suffix}": sem_errors.append(f"{cid}: glama url mismatch")
        if s.get("tool_names") != tools: sem_errors.append(f"{cid}: tool list mismatch")
        if s.get("pricing", {}).get("free_per_day") != 3: sem_errors.append(f"{cid}: free_per_day != 3")
        if s.get("auth") != "none" or s.get("transport") != "streamable-http": sem_errors.append(f"{cid}: transport/auth mismatch")
        if not s.get("performance", {}).get("tests") or not s.get("performance", {}).get("speed"): sem_errors.append(f"{cid}: performance block incomplete")
        if not s.get("keywords"): sem_errors.append(f"{cid}: keywords missing")
        got = s.get("mcpize")
        if mcpize_url is None:
            if got is not None: sem_errors.append(f"{cid}: mcpize should be null (direct only)")
        else:
            want = "marketplace_listed" if mcpize_status == "listed" else "direct_link_marketplace_review_pending"
            if not got or got.get("url") != mcpize_url or got.get("status") != want: sem_errors.append(f"{cid}: mcpize mismatch {got}")
            if want == "direct_link_marketplace_review_pending" and "pending" not in (got.get("note", "").lower()): sem_errors.append(f"{cid}: mcpize pending note missing")
    check("C4", "Manifest semantics match canonical records (endpoints, registry, Glama A scores, tools, pricing, honest MCPize status)", not sem_errors, f"{len(CANONICAL)} servers checked; errors: {sem_errors[:5] or 'none'}")

    taxonomy = m.get("taxonomy", {}) if isinstance(m, dict) else {}
    want_clusters = {"protocol_ecosystem", "finance_invoice", "cs_review_trust_safety", "web_seo_a11y", "creator_domain"}
    kw_ok = bool(m.get("keywords")) and want_clusters.issubset(set(taxonomy.keys())) and all(taxonomy.get(k) for k in want_clusters)
    check("C5", "Manifest keywords + 5 taxonomy clusters present and non-empty", kw_ok, f"keywords: {len(m.get('keywords', []))}; clusters: {sorted(taxonomy.keys())}")

    # ------------------------------------------------------------------ D
    try:
        tree = ET.parse(ROOT / "sitemap.xml")
        root = tree.getroot()
        ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
        xml_errors = [] if root.tag == ns + "urlset" else [f"unexpected root tag {root.tag}"]
        locs = []
        for url in root.findall(ns + "url"):
            loc = (url.findtext(ns + "loc") or "").strip()
            lastmod = (url.findtext(ns + "lastmod") or "").strip()
            if not loc.startswith(BASE + "/"):
                xml_errors.append(f"loc outside base: {loc}")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", lastmod):
                xml_errors.append(f"bad lastmod for {loc}: {lastmod!r}")
            locs.append(loc)
    except Exception as exc:  # noqa: BLE001
        xml_errors = [str(exc)]
        locs = []
    check("D1", "sitemap.xml is valid XML (urlset, lastmod YYYY-MM-DD, all <loc> under the Pages base URL)", not xml_errors, f"{len(locs)} urls; errors: {xml_errors[:3] or 'none'}")

    sitemap_missing = []
    for loc in locs:
        rel = loc[len(BASE) + 1:]
        if rel == "":
            if not (ROOT / "index.html").is_file():
                sitemap_missing.append("index.html")
            continue
        if not (ROOT / rel).is_file():
            sitemap_missing.append(rel)
    check("D2", "Every sitemap URL resolves to a real file in this repository", not sitemap_missing, f"missing targets: {sitemap_missing or 'none'}")

    robots = read("robots.txt")
    robots_need = ["User-agent: *", "Allow: /", "User-agent: GPTBot", "User-agent: ClaudeBot", "User-agent: PerplexityBot", "User-agent: Googlebot", "Sitemap: " + BASE + "/sitemap.xml"]
    robots_missing = [x for x in robots_need if x not in robots]
    check("D3", "robots.txt allows all crawlers + GPTBot / ClaudeBot / PerplexityBot / Googlebot and points to the sitemap", not robots_missing, f"missing: {robots_missing or 'none'}")

    # ------------------------------------------------------------------ E
    page = read("index.html")
    ld_blocks = re.findall(r'<script\s+type="application/ld\+json">(.*?)</script>', page, flags=re.S | re.I)
    ld_errors = []
    ld_parsed = []
    for i, block in enumerate(ld_blocks):
        try:
            ld_parsed.append(json.loads(block))
        except Exception as exc:  # noqa: BLE001
            ld_errors.append(f"block {i}: {exc}")
    check("E1", "index.html JSON-LD syntax valid (application/ld+json parses)", bool(ld_blocks) and not ld_errors, f"blocks: {len(ld_blocks)}; errors: {ld_errors or 'none'}")

    def graph_types(obj):
        if isinstance(obj, dict) and "@graph" in obj:
            return obj["@graph"]
        return obj if isinstance(obj, list) else [obj]

    nodes = []
    for obj in ld_parsed:
        nodes.extend(graph_types(obj))
    types = [n.get("@type") for n in nodes if isinstance(n, dict)]
    html_sw = [n for n in nodes if isinstance(n, dict) and n.get("@type") == "SoftwareApplication"]
    html_faq = [n for n in nodes if isinstance(n, dict) and n.get("@type") == "FAQPage"]
    check("E2", "index.html JSON-LD has @context schema.org, WebSite, 10 SoftwareApplication, FAQPage", all(isinstance(o, dict) and o.get("@context") == "https://schema.org" for o in ld_parsed) and types.count("WebSite") >= 1 and len(html_sw) == 10 and len(html_faq) == 1, f"types: WebSite={types.count('WebSite')} SoftwareApplication={len(html_sw)} FAQPage={len(html_faq)}")

    faq_qs = html_faq[0].get("mainEntity", []) if html_faq else []
    faq_ok = len(faq_qs) == 10 and all(q.get("@type") == "Question" and q.get("acceptedAnswer", {}).get("@type") == "Answer" and q.get("acceptedAnswer", {}).get("text") for q in faq_qs)
    check("E3", "FAQPage JSON-LD has 10 Question/Answer pairs (and manifest faq has 10)", faq_ok and len(m.get("faq", [])) == 10, f"questions: {len(faq_qs)}; manifest faq: {len(m.get('faq', []))}")

    m_jsonld = m.get("json_ld", {}) if isinstance(m, dict) else {}
    m_nodes = graph_types(m_jsonld)
    m_types = [n.get("@type") for n in m_nodes if isinstance(n, dict)]
    m_sw_urls = {n.get("url") for n in m_nodes if isinstance(n, dict) and n.get("@type") == "SoftwareApplication"}
    endpoints_set = {c[2] for c in CANONICAL}
    check("E4", "mcp.json json_ld valid: SoftwareApplication x10 (urls = live endpoints) + FAQPage + WebSite; offers price 0", m_jsonld.get("@context") == "https://schema.org" and len([t for t in m_types if t == "SoftwareApplication"]) == 10 and "FAQPage" in m_types and m_sw_urls == endpoints_set and all(n.get("offers", {}).get("price") == "0" for n in m_nodes if isinstance(n, dict) and n.get("@type") == "SoftwareApplication"), f"types: SoftwareApplication={m_types.count('SoftwareApplication')} FAQPage={m_types.count('FAQPage')} WebSite={m_types.count('WebSite')}")

    ext_refs = []
    ext_refs += re.findall(r"<script[^>]+\bsrc\s*=\s*['\"]?[^'\"> ]+", page, flags=re.I)
    ext_refs += re.findall(r"<link[^>]+rel\s*=\s*['\"]?stylesheet[^>]*>", page, flags=re.I)
    ext_refs += re.findall(r"<img\b[^>]*>", page, flags=re.I)
    ext_refs += re.findall(r"<iframe\b[^>]*>", page, flags=re.I)
    ext_refs += re.findall(r"@import\b", page, flags=re.I)
    ext_refs += re.findall(r"url\(\s*['\"]?https?://", page, flags=re.I)
    check("E5", "index.html makes zero external resource requests (inline CSS/JS only; no img/iframe/font/CDN)", not ext_refs, f"external refs: {ext_refs[:3] or 'none'}")

    idx_urls = extract_urls(page)
    idx_bad = [u for u in idx_urls if not url_allowed(u)]
    idx_need = ['<meta name="description"', f'<link rel="canonical" href="{BASE}/"', 'class="lead"']
    check("E6", "index.html canonical/description present and every URL passes the allow-list", not idx_bad and all(x in page for x in idx_need), f"urls: {len(idx_urls)}; bad: {idx_bad[:3] or 'none'}")

    # ------------------------------------------------------------------ F
    url_issues = []
    for rel in DOC_URL_FILES:
        for u in extract_urls(read(rel)):
            if not url_allowed(u):
                url_issues.append(f"{rel}: {u}")
    check("F1", "URL allow-list: 0 fabricated / unknown URLs across all docs, manifest and HTML", not url_issues, f"scanned {len(DOC_URL_FILES)} files; bad: {url_issues[:5] or 'none'}")

    demo_url_issues = []
    demo_files = [rel for rel in rel_files if rel.startswith("skills/") and "/examples/" in rel and rel.endswith(".json")]
    for rel in demo_files:
        try:
            obj = json.loads(read(rel))
        except Exception:  # noqa: BLE001
            continue
        for sval in iter_json_strings(obj):
            for u in extract_urls(sval):
                if not url_allowed(u, demo=True):
                    demo_url_issues.append(f"{rel}: {u}")
    check("F2", "Demo receipts contain only live endpoints and public demo target URLs", not demo_url_issues, f"scanned {len(demo_files)} demo files; bad: {demo_url_issues[:5] or 'none'}")

    readme = read("README.md")
    llms = read("llms.txt")
    llms_full = read("llms-full.txt")
    listings = read("DIRECTORY_LISTINGS.md")
    missing_ep = []
    for cid, order, ep, health, reg_id, score, mcpize_url, mcpize_status, tools in CANONICAL:
        for name, txt in (("README.md", readme), ("llms.txt", llms), ("llms-full.txt", llms_full), ("mcp.json", manifest_text)):
            if ep not in txt: missing_ep.append(f"{name}: {ep}")
        for name, txt in (("README.md", readme), ("llms.txt", llms), ("llms-full.txt", llms_full)):
            if reg_id not in txt: missing_ep.append(f"{name}: {reg_id}")
        glama_url = f"https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/{reg_id.split('/')[-1]}"
        for name, txt in (("README.md", readme), ("llms.txt", llms)):
            if glama_url not in txt: missing_ep.append(f"{name}: {glama_url}")
        if mcpize_url and mcpize_url not in readme: missing_ep.append(f"README.md: {mcpize_url}")
        if mcpize_url and mcpize_url not in llms: missing_ep.append(f"llms.txt: {mcpize_url}")
    check("F3", "URL consistency: all 10 endpoints / registry IDs / Glama URLs / MCPize URLs present in README, llms.txt, llms-full.txt, manifest", not missing_ep, f"missing refs: {missing_ep[:5] or 'none'}")

    base_missing = []
    for name, txt in (("README.md", readme), ("llms.txt", llms), ("llms-full.txt", llms_full), ("robots.txt", robots), ("sitemap.xml", read("sitemap.xml")), ("index.html", page), ("mcp.json", manifest_text)):
        if BASE + "/" not in txt:
            base_missing.append(name)
    check("F4", "GitHub Pages base URL present in README, llms.txt, llms-full.txt, robots.txt, sitemap.xml, index.html, mcp.json", not base_missing, f"missing: {base_missing or 'none'}")

    stmt_missing = [name for name, txt in (("README.md", readme), ("llms.txt", llms), ("llms-full.txt", llms_full), ("mcp.json", manifest_text), ("CONTRIBUTING.md", read("CONTRIBUTING.md")), ("index.html", page)) if CORE_STATEMENT not in txt.replace("**", "")]
    check("F5", "Required statement 'Core server code is proprietary/private; …' present in README, llms.txt, llms-full.txt, mcp.json, CONTRIBUTING.md, index.html", not stmt_missing, f"missing: {stmt_missing or 'none'}")

    lic = read("LICENSE")
    check("F6", "LICENSE is MIT, Copyright (c) 2026 MCPLIX, with proprietary-code scope note", "MIT License" in lic and "Copyright (c) 2026 MCPLIX" in lic and "proprietary/private" in lic, "")

    llms_head = llms.lstrip().splitlines()
    llms_struct = bool(llms_head) and llms_head[0].startswith("# ") and any(l.startswith("> ") for l in llms_head[:8]) and llms.count("\n## ") >= 5
    check("F7", "llms.txt follows the llmstxt.org structure (# title, > summary, H2 link sections)", llms_struct, f"H2 sections: {llms.count(chr(10) + '## ')}")

    # ------------------------------------------------------------------ G
    honesty_files = ["README.md", "llms.txt", "llms-full.txt", "DIRECTORY_LISTINGS.md", "PUBLISH_CHECKLIST.md", "index.html", "CONTRIBUTING.md"]
    pending_lines_bad = []
    overstated = []
    for rel in honesty_files:
        for ln, line in enumerate(read(rel).splitlines(), 1):
            low = line.lower()
            if ("invoicereceiptqa" in low or "csreviewqa" in low):
                # allow negative examples in claims-guardrails (“Never say: ❌ … are listed”) and pending/ direct-link lines
                if not any(w in low for w in ("pending", "direct link", "never say")) and "❌" not in line:
                    pending_lines_bad.append(f"{rel}:{ln}: {line.strip()[:100]}")
            for slug in ("invoicereceiptqa", "csreviewqa"):
                m2 = re.search(slug + r"[^\n]{0,60}?(?:marketplace[ -]?)?listed", low)
                if m2 and "pending" not in low and "never say" not in low and "❌" not in line:
                    overstated.append(f"{rel}:{ln}: {line.strip()[:100]}")
    check("G1", "MCPize honesty (text): every line naming invoicereceiptqa / csreviewqa says direct link / review pending", not pending_lines_bad, f"bad lines: {pending_lines_bad[:3] or 'none'}")
    check("G2", "MCPize honesty: no overstated 'listed' claim for Invoice (#7) or CS (#8)", not overstated, f"overstated: {overstated[:3] or 'none'}")

    listed = [s["id"] for s in servers if (s.get("mcpize") or {}).get("status") == "marketplace_listed"]
    pending = [s["id"] for s in servers if (s.get("mcpize") or {}).get("status") == "direct_link_marketplace_review_pending"]
    direct_only = [s["id"] for s in servers if s.get("mcpize") is None]
    check("G3", "Manifest MCPize split = 3 listed + 2 pending + 5 direct-only (Free plan cap 5/5)", listed == ["completion-receipt-qa", "roblox-glb-spec-qa", "web-seo-a11y"] and pending == ["invoice-receipt-qa", "cs-review-qa"] and len(direct_only) == 5, f"listed={listed}; pending={pending}; direct_only={len(direct_only)}")

    billing_need = "not wired to a payment provider yet"
    billing_missing = [name for name, txt in (("README.md", readme), ("llms.txt", llms), ("llms-full.txt", llms_full), ("mcp.json", manifest_text), ("DIRECTORY_LISTINGS.md", listings)) if billing_need not in txt.lower()]
    check("G4", "Honest billing note present everywhere ('not wired to a payment provider yet')", not billing_missing, f"missing: {billing_missing or 'none'}")

    cold_missing = [name for name, txt in (("README.md", readme), ("llms.txt", llms), ("llms-full.txt", llms_full), ("DIRECTORY_LISTINGS.md", listings)) if "50 s" not in txt or "90 s" not in txt]
    check("G5", "Render Free cold-start honesty (~50 s) + 90 s timeout guidance present in README, llms.txt, llms-full.txt, DIRECTORY_LISTINGS.md", not cold_missing, f"missing: {cold_missing or 'none'}")

    apify_urls = [
        "https://apify.com/joyleestudio/invoice-receipt-qa",
        "https://apify.com/joyleestudio/cs-review-qa",
        "https://apify.com/joyleestudio/web-seo-a11y",
        "https://apify.com/joyleestudio/roblox-glb-spec-qa",
    ]
    apify_missing = []
    for name, txt in (("README.md", readme), ("llms.txt", llms), ("llms-full.txt", llms_full), ("index.html", page), ("mcp.json", manifest_text)):
        for u in apify_urls:
            if u not in txt:
                apify_missing.append(f"{name}: {u}")
    stale_terms = ["1 paid live", "one paid live", "only paid-live checkout", "the Apify Store actor for Roblox GLB Spec QA", "Apify Store #1"]
    apify_stale = [f"{rel}: {t}" for rel in ("README.md", "llms.txt", "llms-full.txt", "index.html", "DIRECTORY_LISTINGS.md", "mcp.json", ".well-known/mcp.json") for t in stale_terms if t in read(rel)]
    apify_pricing = m.get("pricing", {}).get("apify_store", {})
    apify_servers_bad = []
    for cid in ("invoice-receipt-qa", "cs-review-qa", "web-seo-a11y", "roblox-glb-spec-qa"):
        ap = by_id.get(cid, {}).get("apify") or {}
        if ap.get("status") != "published" or ap.get("url") not in apify_urls or not ap.get("endpoint"):
            apify_servers_bad.append(cid)
    apify_ok = (
        apify_pricing.get("paid_live") == 4
        and len(apify_pricing.get("actors", [])) == 4
        and m.get("verification_summary", {}).get("apify_store", {}).get("paid_live") == 4
        and m.get("pricing", {}).get("completion_receipt_qa", {}).get("single_usd") == "0.90"
        and m.get("pricing", {}).get("completion_receipt_qa", {}).get("bundle_usd") == "4.50"
        and not apify_missing
        and not apify_stale
        and not apify_servers_bad
    )
    check("G6", "Apify Store 4 paid live: 4 actor URLs in README/llms/llms-full/index/mcp.json, 4 manifest servers, no stale '1 paid live' wording, Completion Receipt QA $0.90/$4.50", apify_ok, f"missing: {apify_missing[:4] or 'none'}; stale: {apify_stale[:4] or 'none'}; servers: {apify_servers_bad or 'ok'}")

    # ------------------------------------------------------------------ H
    fm_errors = []
    for skill, meta in SKILLS.items():
        p = ROOT / "skills" / skill / "SKILL.md"
        txt = p.read_text(encoding="utf-8")
        if not txt.startswith("---\n"):
            fm_errors.append(f"{skill}: missing frontmatter")
            continue
        end = txt.find("\n---", 4)
        fm = txt[4:end] if end != -1 else ""
        m_name = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
        if not m_name or m_name.group(1).strip("\"'") != skill:
            fm_errors.append(f"{skill}: name mismatch")
        m_desc = re.search(r"^description:\s*(.+?)(?=\nmetadata:|\Z)", fm, re.M | re.S)
        desc = m_desc.group(1) if m_desc else ""
        if len(desc) < 150 or not re.search(r"[가-힣]", desc) or "Use" not in desc:
            fm_errors.append(f"{skill}: description missing EN/KO trigger phrases")
        if "metadata:" not in fm or "version:" not in fm or "mcp_server:" not in fm:
            fm_errors.append(f"{skill}: metadata block incomplete")
        if meta["endpoint"] not in fm:
            fm_errors.append(f"{skill}: mcp_server endpoint mismatch")
        if meta["endpoint"] not in txt:
            fm_errors.append(f"{skill}: endpoint missing in body")
        if "No receipt" not in txt and "no receipt" not in txt.lower():
            fm_errors.append(f"{skill}: hard rule 'No receipt' missing")
        demo_dir = ROOT / "skills" / skill / "examples"
        demos = sorted(demo_dir.glob("demo_*.json"))
        if len(demos) != 3:
            fm_errors.append(f"{skill}: expected 3 demo receipts, found {len(demos)}")
        for d in demos:
            try:
                dj = json.loads(d.read_text(encoding="utf-8"))
                if dj.get("endpoint") != meta["endpoint"]:
                    fm_errors.append(f"{skill}/{d.name}: endpoint mismatch")
                if "before" not in dj or "after" not in dj:
                    fm_errors.append(f"{skill}/{d.name}: before/after missing")
            except Exception as exc:  # noqa: BLE001
                fm_errors.append(f"{skill}/{d.name}: {exc}")
        rd = (ROOT / "skills" / skill / "README.md").read_text(encoding="utf-8")
        if meta["endpoint"] not in rd or "verify_skill.py" in rd or "build_examples.py" in rd or "projects/" in rd:
            fm_errors.append(f"{skill}/README.md: stale internal reference or missing endpoint")
    check("H1", "Skills x3: valid frontmatter (name/description EN+KO triggers/metadata), hard rule text, endpoint, 3 demo receipts each, clean README", not fm_errors, f"errors: {fm_errors[:5] or 'none'}")

    # ------------------------------------------------------------------ I
    sections_need = [
        "One-liner — 96 chars", "Meta description — 147 chars", "300-character catalog blurb — 298 chars",
        "English full description", "Suggested tags & search keyword clusters", "Verified performance & reliability specs",
        "Smithery", "PulseMCP", "mcp.so", "awesome-mcp-servers", "Reddit `r/mcp`", "Show HN", "Claims guardrails",
    ]
    sec_missing = [s for s in sections_need if s not in listings]
    check("I1", "DIRECTORY_LISTINGS.md covers all blurb lengths + directories + guardrails", not sec_missing, f"missing: {sec_missing or 'none'}")

    def fenced_after(text: str, anchor: str) -> str | None:
        i = text.find(anchor)
        if i == -1:
            return None
        mm = re.search(r"```(?:text|markdown)?\n(.*?)\n```", text[i:], flags=re.S)
        return mm.group(1) if mm else None

    blurb_errors = []
    for anchor, claimed in (("### One-liner — 96 chars", 96), ("### Meta description — 147 chars", 147), ("### 300-character catalog blurb — 298 chars", 298)):
        blk = fenced_after(listings, anchor)
        if blk is None:
            blurb_errors.append(f"{anchor}: no code block")
        elif len(blk.strip()) != claimed:
            blurb_errors.append(f"{anchor}: claimed {claimed}, measured {len(blk.strip())}")
    one = fenced_after(listings, "### One-liner — 96 chars") or ""
    meta_b = fenced_after(listings, "### Meta description — 147 chars") or ""
    cat_b = fenced_after(listings, "### 300-character catalog blurb — 298 chars") or ""
    if len(one.strip()) > 100: blurb_errors.append("one-liner > 100 chars")
    if not (120 <= len(meta_b.strip()) <= 160): blurb_errors.append("meta description outside 120-160")
    if len(cat_b.strip()) > 300: blurb_errors.append("catalog blurb > 300 chars")
    check("I2", "DIRECTORY_LISTINGS.md blurb lengths match their labels (96 / 147 / 298; within 100 / 120-160 / 300)", not blurb_errors, f"errors: {blurb_errors or 'none'}")

    # performance-number guard: every number+unit token in specs/README/listings must be in the verified allow-list
    perf_files = ["README.md", "llms.txt", "llms-full.txt", "DIRECTORY_LISTINGS.md", "index.html", "mcp.json"]
    num_rx = re.compile(r"(?<![\w.])(~?\d+(?:\.\d+)?(?:\s?[–-]\s?\d+(?:\.\d+)?)?)\s?(ms|MB|KB|s)\b")
    unknown_tokens = []
    for rel in perf_files:
        txt = read(rel)
        for mt in num_rx.finditer(txt):
            tok = (mt.group(1) + " " + mt.group(2)).replace("-", "–") if "–" in mt.group(0) else mt.group(1) + " " + mt.group(2)
            cand = {tok, tok.replace("–", "-")}
            if not (cand & ALLOWED_NUMERIC_TOKENS):
                unknown_tokens.append(f"{rel}: {mt.group(0)!r}")
    check("I3", "Verified-performance guard: 0 unverified number+unit tokens (ms / MB / KB / s) in specs, README, llms files, listings, index.html", not unknown_tokens, f"unlisted tokens: {sorted(set(unknown_tokens))[:8] or 'none'}")

    fabricated = []
    for rel in scan_files + ["mcp.json", ".well-known/mcp.json"]:
        txt = read(rel)
        for tok in UNVERIFIED_PERF_TOKENS:
            if tok in txt:
                fabricated.append(f"{rel}: {tok}")
    check("I4", "No unverified steering-cited perf numbers (0.70 ms / 25.9 MB / 1.12 ms / 25.6 MB) anywhere — 'not benchmarked' instead", not fabricated, f"hits: {fabricated[:5] or 'none'}")

    not_bench_count = sum(read(f).count("not benchmarked") for f in ("README.md", "DIRECTORY_LISTINGS.md", "mcp.json"))
    check("I5", "Honest 'not benchmarked' markers present for unmeasured fields", not_bench_count >= 10, f"occurrences: {not_bench_count}")

    # ------------------------------------------------------------------ report
    width = max(len(r[0]) for r in results) + 1
    failures = [r for r in results if not r[2]]
    print("== MCPLIX public repo verification ==")
    for cid, name, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {cid:<{width}} {name}" + (f"  — {detail}" if detail else ""))
    print()
    print(f"File tree: {len(rel_files)} files, {total_bytes:,} bytes ({total_bytes / 1024:.1f} KB)")
    print(f"Checks: {len(results)} total, {len(results) - len(failures)} passed, {len(failures)} failed")
    print(f"Security scan: {len(scan_files)} text files, leak hits 0" if not leak_hits else f"Security scan: {len(leak_hits)} leak hits")
    if failures:
        print("RESULT: FAILED — " + "; ".join(f"{r[0]} ({r[1]})" for r in failures))
        return 1
    print("RESULT: ALL PASS (0 issues)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
