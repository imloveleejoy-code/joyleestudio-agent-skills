# MCPLIX Agent Skills & MCP Directory

**Drop-in Agent Skills plus 10 live, deterministic MCP servers for Claude, Cursor, Codex, ChatGPT and any Streamable HTTP agent.** Every server returns a compact JSON receipt with a `verdict`, a 0–100 `score` where applicable, rule IDs, one-line fixes, and an explicit `unverified` list for what it could not prove. No LLM in the loop. No API key for the free tier. **3 free calls/day** on every server.

> **Core server code is proprietary/private; this repository contains public documentation, schemas, and agent skills only.**

- Repository (GitHub Pages): <https://imloveleejoy-code.github.io/joyleestudio-agent-skills/>
- Tool Hub: <https://imloveleejoy-code.github.io/joyleestudio-tools/> · machine-readable catalog: <https://imloveleejoy-code.github.io/joyleestudio-tools/data/tools.json>
- Agent index: [`llms.txt`](llms.txt) · full guide: [`llms-full.txt`](llms-full.txt) · MCP manifest: [`.well-known/mcp.json`](.well-known/mcp.json) (mirror: [`mcp.json`](mcp.json))
- Status snapshot: verified **2026-12-22 HST** — Official MCP Registry **10/10 Active** (v1.0.0) · Glama **10/10 Healthy**, ownership verified, uptime 100.0%, **TDQS grade A** (3.9–4.6 / 5.0) · MCPize **5 live** (3 marketplace-listed · 2 direct link with marketplace review pending) · Apify Store **4 paid live** (Invoice & Receipt QA · CS & Review Safety QA · Web SEO, OG & WCAG Audit · Roblox GLB Spec QA; $0.02 per single check · $0.08 per 5-check batch) · MCP server schema v1.1 (tool annotations + `outputSchema`).

---

## Quick table — 3 free drop-in Agent Skills

Each skill is a portable `SKILL.md` that makes an AI agent stop and run deterministic MCP QA before an irreversible act. All three are free to start (3 calls/day per account, UTC) and work with any Agent Skills host (Claude Code, Cursor, Codex, or a generic `SKILL.md` loader).

| Skill | Sits on MCP server | **When an AI agent MUST call this** | Docs |
| --- | --- | --- | --- |
| **reply-guard** — pre-send gate for customer replies & review responses (EN/KO) | CS & Review Safety QA (`cs-review-qa`) | **Before sending or posting ANY customer-service reply, review response, apology, complaint answer, refund/return message or shipping-delay message** — and whenever asked to write, fix or check one, or before replying to an inbound review that looks fake (`detect_spam_review`). | [`skills/reply-guard/SKILL.md`](skills/reply-guard/SKILL.md) · [`README`](skills/reply-guard/README.md) |
| **invoice-guard** — pre-pay gate for invoices, receipts, quotes & vendor payment requests (EN/KO) | Invoice & Receipt QA (`invoice-receipt-qa`) | **Before approving, paying, entering or filing ANY invoice, receipt, quote, bill, purchase-order total, expense report, vendor payment request or remittance-change email** — and before quoting a price, discount or margin. | [`skills/invoice-guard/SKILL.md`](skills/invoice-guard/SKILL.md) · [`README`](skills/invoice-guard/README.md) |
| **ship-check** — pre-ship gate for SEO, Open Graph, accessibility & broken links | Web SEO, OG & WCAG Audit (`web-seo-a11y`) | **Before publishing, deploying, shipping or sharing ANY public URL** (landing page, blog post, product page, docs, portfolio, mini-app) — and before outputting an HTML `<head>` block or page copy for a site. | [`skills/ship-check/SKILL.md`](skills/ship-check/SKILL.md) · [`README`](skills/ship-check/README.md) |

**One-line trigger examples**

- reply-guard: "reply to this customer", "is this safe to send?", "check this review reply", "고객 답장 써줘", "이 리뷰 답글 발송해도 돼?", "환불 답장"
- invoice-guard: "does this invoice add up?", "is this vendor email legit?", "did I get charged twice?", "이 인보이스 검산해줘", "입금 전에 확인해줘", "중복 청구 확인해줘"
- ship-check: "is my SEO meta ok?", "check Open Graph tags", "find broken links", "배포 전에 확인해줘", "SEO 점검해줘", "색 대비 ok야?"

**Hard rule in every skill:** no live `tools/call` receipt from this turn means the verdict is `unverified` — never a fabricated `pass`. Every skill ships real Before→After receipts in its `examples/` folder.

### Install a skill in 60 seconds

1. Connect the MCP server (see [Connect](#connect-copy-paste) below — no API key needed on the direct Render endpoints).
2. Copy the skill folder so the path is `<skills-dir>/<skill-name>/SKILL.md`:

| Agent | Personal | Project |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/<skill>/` | `.claude/skills/<skill>/` |
| Cursor | `~/.cursor/skills/<skill>/` or `~/.agents/skills/<skill>/` | `.cursor/skills/<skill>/` or `.agents/skills/<skill>/` |
| Codex | `~/.agents/skills/<skill>/` (or `~/.codex/skills/`) | `.agents/skills/<skill>/` |
| Generic Agent Skills host | whatever directory loads `SKILL.md` | same |

```bash
# example: Claude Code, personal
mkdir -p ~/.claude/skills/reply-guard && cp skills/reply-guard/SKILL.md ~/.claude/skills/reply-guard/
```

---

## Live MCP servers (10)

All 10 are stateless **Streamable HTTP** endpoints speaking **JSON-RPC 2.0** (`initialize`, `tools/list`, `tools/call`), protocol version `2025-03-26`, **no authentication on the direct Render endpoints**, health check at `GET /health` on the same host, and MCP schema **v1.1** (tool annotations + `outputSchema`).

| # | Server | What it returns | Live MCP endpoint | Official MCP Registry ID | Glama TDQS | MCPize / other channels |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Completion Receipt QA** | Pre-release image & asset QA: 100-point deterministic receipt (`pass` / `needs_fix` / `unverified`, 0–100 score, 3-line fix) for thumbnails, UI screenshots, social images — edge clipping, alpha, focal clarity, contrast, 180px legibility, near-duplicates, request-spec mismatch. Tools: `audit_single_asset`, `audit_asset_bundle`. | `https://completion-receipt-mcp.onrender.com/mcp` | `io.github.imloveleejoy-code/completion-receipt-qa` | [A · 3.9/5.0](https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/completion-receipt-qa) | [MCPize — marketplace listed](https://mcpize.com/mcp/completionreceiptqa) |
| 2 | **Roblox GLB Spec QA** | Validates any `.glb` against documented Roblox UGC & prop specs in ~3 ms: 4,000-triangle rigid accessory budget (20,000 props), single mesh & material, embedded textures ≤1024×1024 MCPlix optimization target (Roblox official max 2048×2048), UVs, normals, bounding-box reference sizes, GLB integrity across 9 asset types. Tools: `validate_roblox_glb`, `validate_roblox_glb_batch`. | `https://roblox-glb-qa-mcp.onrender.com/mcp` | `io.github.imloveleejoy-code/roblox-glb-spec-qa` | [A · 4.3/5.0](https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/roblox-glb-spec-qa) | [MCPize — marketplace listed](https://mcpize.com/mcp/robloxglbqamcp) · [Apify Store — paid live](https://apify.com/joyleestudio/roblox-glb-spec-qa) |
| 3 | **Web SEO, OG & WCAG Audit** | Zero-browser audit of any public URL: SEO meta, Open Graph / Twitter cards, JSON-LD, WCAG 2.1 literal contrast, image alt, form labels, up to 20 broken links; 0–100 score, up to 3 fixes, honest `unverified` list. Tools: `audit_web_page`, `check_color_contrast` (free). | `https://web-seo-a11y-mcp.onrender.com/mcp` | `io.github.imloveleejoy-code/web-seo-a11y` | [A · 4.4/5.0](https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/web-seo-a11y) | [MCPize — marketplace listed](https://mcpize.com/mcp/webseoa11y) · [Apify Store — paid live](https://apify.com/joyleestudio/web-seo-a11y) |
| 4 | **YouTube & Shorts Hook Analyzer** | Any YouTube URL / Short → deduped transcript, exact `hook_3s` / `hook_10s` text, EN/KO pattern tags, 0–100 `hook_score`, slow-intro detection, grounded notes. Tools: `extract_transcript_hook`, `extract_transcript_batch`. | `https://youtube-transcript-hook-mcp.onrender.com/mcp` | `io.github.imloveleejoy-code/youtube-transcript-hook` | [A · 4.0/5.0](https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/youtube-transcript-hook) | Direct Render endpoint only — MCPize Free 5-server cap reached (5/5) |
| 5 | **Global Size Converter** | Exact-row size lookups: Women / Men / Kids shoes & apparel, rings, belts, hats, dog & cat — 11 tables, 150 rows, 30 cited sources; `unverified` + nearest rows instead of invented sizes; CSV export. Tools: `convert_single_size`, `convert_size_chart_bundle`, `list_supported_categories`. | `https://global-size-converter-mcp.onrender.com/mcp` | `io.github.imloveleejoy-code/global-size-converter` | [A · 4.2/5.0](https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/global-size-converter) | Direct Render endpoint only — MCPize Free 5-server cap reached (5/5) |
| 6 | **TastefullyJOY Kitchen MCP** | Deterministic kitchen calculator: non-linear recipe scaling, 5-country cup systems (US · UK · AU · KR · JP), verified-density volume↔mass, oven / air-fryer / microwave / stovetop, US FDA 9 · KR MFDS 19 · EU 14 allergens, kimchi salt %. Tools: `scale_recipe`, `convert_cooking_unit`, `convert_appliance`, `decode_allergens`, `calc_kimchi_salt`. | `https://tastefullyjoy-kitchen-mcp.onrender.com/mcp` | `io.github.imloveleejoy-code/tastefullyjoy-kitchen` | [A · 4.1/5.0](https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/tastefullyjoy-kitchen) | Direct Render endpoint only — MCPize Free 5-server cap reached (5/5) |
| 7 | **Invoice & Receipt QA MCP** | Decimal-exact invoice math audit, duplicate-charge detection (1–200 transactions), EN/KO invoice-fraud screening, ambiguity-safe date/money/phone/postal normalization, margin & breakeven. Tools: `audit_invoice_math`, `detect_duplicate_charges`, `screen_invoice_fraud`, `normalize_financial_fields`, `calc_margin_breakeven`. | `https://invoice-receipt-qa-mcp.onrender.com/mcp` | `io.github.imloveleejoy-code/invoice-receipt-qa` | [A · 4.6/5.0](https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/invoice-receipt-qa) | [MCPize — direct link; Marketplace review pending](https://mcpize.com/mcp/invoicereceiptqa) · [Apify Store — paid live](https://apify.com/joyleestudio/invoice-receipt-qa) |
| 8 | **CS & Review Safety QA MCP** | Pre-send CS reply audit (PII, refund promises, legal/medical certainty, tone, missing apology/next step/contact), spam/fake review risk 0–100, refund eligibility from store policy JSON, deterministic PII redaction, tone/brand/SLA checks. Tools: `audit_cs_reply`, `detect_spam_review`, `check_refund_eligibility`, `redact_pii`, `check_tone_brand`. | `https://cs-review-qa-mcp.onrender.com/mcp` | `io.github.imloveleejoy-code/cs-review-qa` | [A · 4.6/5.0](https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/cs-review-qa) | [MCPize — direct link; Marketplace review pending](https://mcpize.com/mcp/csreviewqa) · [Apify Store — paid live](https://apify.com/joyleestudio/cs-review-qa) |
| 9 | **Roblox UGC Policy QA MCP** | Pre-upload policy layer complementing the GLB checker: metadata audit (120 prohibited IP/brand terms, obfuscation, impersonation, links, promo), attachment name validation (8 categories · 14 canonical names), texture metadata policy, rejection triage, Robux net earnings / DevEx. Tools: `audit_ugc_metadata`, `validate_attachment_category`, `check_texture_policy`, `triage_ugc_rejection`, `calc_ugc_robux_net`. | `https://roblox-ugc-policy-mcp.onrender.com/mcp` | `io.github.imloveleejoy-code/roblox-ugc-policy` | [A · 4.5/5.0](https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/roblox-ugc-policy) | Direct Render endpoint only — MCPize Free 5-server cap reached (5/5) |
| 10 | **Grain by Joy Woodworking MCP** | Woodworking calculator: mm ↔ inch ↔ fractional inch ↔ ft+in, board feet with m³ and Korean 재(사이), lumber lookup (17 sizes · 5 plywood thicknesses · 8 grades · 18 Korean field terms), 60-term multilingual glossary, M3–M12 ↔ UNC, pilot holes, sandpaper grit. Tools: `convert_wood_length`, `calc_board_feet`, `lookup_lumber_size`, `lookup_wood_term`, `convert_hardware_grit`. | `https://grain-woodworking-mcp.onrender.com/mcp` | `io.github.imloveleejoy-code/grain-woodworking` | [A · 4.6/5.0](https://glama.ai/mcp/connectors/io.github.imloveleejoy-code/grain-woodworking) | Direct Render endpoint only — MCPize Free 5-server cap reached (5/5) |

**Official MCP Registry** — 10/10 Active, version `1.0.0`, `isLatest: true`. Every record follows the pattern
`https://registry.modelcontextprotocol.io/v0.1/servers/io.github.imloveleejoy-code%2F<id>/versions/1.0.0`
(search: <https://registry.modelcontextprotocol.io/v0.1/servers?search=io.github.imloveleejoy-code>).

**Glama** — 10/10 connectors `Healthy`, ownership verified via GitHub, uptime 100.0%, **TDQS grade A on all ten** (3.9–4.6 / 5.0; 0 pending). Connector index: <https://glama.ai/mcp/connectors?query=imloveleejoy-code>.

**MCPize (Free Community Catalog)** — 5 servers live: **3 marketplace-listed** (Completion Receipt QA, Roblox GLB Spec QA, Web SEO, OG & WCAG Audit) and **2 working by direct link while marketplace review is pending** (Invoice & Receipt QA, CS & Review Safety QA — hidden from the catalogue during review). The MCPize Free plan holds 5 servers and all 5 slots are used, so the remaining 5 servers are direct Render endpoints only (they are still Active in the Official MCP Registry and Healthy on Glama).

**Apify Store** — **4 paid live** (4 of the 9 standard-rate tools; pay-per-event $0.02 per single check · $0.08 per 5-check batch, billed by Apify): [Invoice & Receipt QA](https://apify.com/joyleestudio/invoice-receipt-qa) · [CS & Review Safety QA](https://apify.com/joyleestudio/cs-review-qa) · [Web SEO, OG & WCAG Audit](https://apify.com/joyleestudio/web-seo-a11y) · [Roblox GLB Spec QA](https://apify.com/joyleestudio/roblox-glb-spec-qa). Direct Apify Actor calls require an Apify API token. Completion Receipt QA is not on Apify — it is priced per image ($0.90 per image · $4.50 per 5-image bundle).

---

## Connect (copy-paste)

### Claude Desktop

Settings → **Connectors** → **Add custom connector** → paste any `/mcp` URL from the table above. No API key is required on the direct Render endpoints.

### Cursor — `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global)

```json
{
  "mcpServers": {
    "cs-review-qa": {
      "url": "https://cs-review-qa-mcp.onrender.com/mcp"
    },
    "invoice-receipt-qa": {
      "url": "https://invoice-receipt-qa-mcp.onrender.com/mcp"
    },
    "web-seo-a11y": {
      "url": "https://web-seo-a11y-mcp.onrender.com/mcp"
    }
  }
}
```

### Claude Code — CLI or `.mcp.json`

```bash
claude mcp add --transport http cs-review-qa https://cs-review-qa-mcp.onrender.com/mcp
claude mcp add --transport http invoice-receipt-qa https://invoice-receipt-qa-mcp.onrender.com/mcp
claude mcp add --transport http web-seo-a11y https://web-seo-a11y-mcp.onrender.com/mcp
```

```json
{
  "mcpServers": {
    "cs-review-qa": {
      "type": "http",
      "url": "https://cs-review-qa-mcp.onrender.com/mcp"
    }
  }
}
```

### Codex — CLI or `~/.codex/config.toml`

```bash
codex mcp add cs-review-qa --url https://cs-review-qa-mcp.onrender.com/mcp
```

```toml
[mcp_servers.cs-review-qa]
url = "https://cs-review-qa-mcp.onrender.com/mcp"
```

### Any MCP client — all 10 servers (JSON `mcpServers`, Streamable HTTP)

```json
{
  "mcpServers": {
    "completion-receipt-qa":  { "type": "http", "url": "https://completion-receipt-mcp.onrender.com/mcp" },
    "roblox-glb-spec-qa":     { "type": "http", "url": "https://roblox-glb-qa-mcp.onrender.com/mcp" },
    "web-seo-a11y":           { "type": "http", "url": "https://web-seo-a11y-mcp.onrender.com/mcp" },
    "youtube-hook-analyzer":  { "type": "http", "url": "https://youtube-transcript-hook-mcp.onrender.com/mcp" },
    "global-size-converter":  { "type": "http", "url": "https://global-size-converter-mcp.onrender.com/mcp" },
    "tastefullyjoy-kitchen":  { "type": "http", "url": "https://tastefullyjoy-kitchen-mcp.onrender.com/mcp" },
    "invoice-receipt-qa":     { "type": "http", "url": "https://invoice-receipt-qa-mcp.onrender.com/mcp" },
    "cs-review-qa":           { "type": "http", "url": "https://cs-review-qa-mcp.onrender.com/mcp" },
    "roblox-ugc-policy":      { "type": "http", "url": "https://roblox-ugc-policy-mcp.onrender.com/mcp" },
    "grain-woodworking":      { "type": "http", "url": "https://grain-woodworking-mcp.onrender.com/mcp" }
  }
}
```

**Connection notes**

- Stagger your calls: the per-IP limit is **60 calls / 60 s** (HTTP 429 with `Retry-After`).
- Render Free sleeps after ~15 minutes idle; **the first call can take up to ~50 s** to wake — set a 90 s timeout and retry once.
- Every tool returns a compact JSON receipt (`verdict`, `score`, `issues[]`, `fixes[]`, `unverified[]`); structured `error_code`s replace guesses.
- Health check: `GET /health` on each host (for example <https://cs-review-qa-mcp.onrender.com/health>).

---

## Pricing & free tier

| Server | Free tier | After the free tier | Notes |
| --- | --- | --- | --- |
| Completion Receipt QA | 3 free single-image checks / day | **$0.90** per image · **$4.50** per 5-image bundle | MCPize marketplace listed · not on Apify (per-image pricing) |
| Roblox GLB Spec QA | 3 free single checks / day | **$0.02** per GLB · **$0.08** per 5-GLB batch | Also paid live on the Apify Store (pay per event; Apify endpoint requires an Apify API token) |
| Web SEO, OG & WCAG Audit | 3 free page audits / day | **$0.02** per page · **$0.08** per 5-page batch | Also paid live on the Apify Store (pay per event; Apify endpoint requires an Apify API token) · `check_color_contrast` is **always free** |
| YouTube & Shorts Hook Analyzer | 3 free single calls / day | **$0.02** per video · **$0.08** per 5-video batch | Suggested $4.99–$9/mo bundle pack for heavy use is not implemented |
| Global Size Converter | 3 free lookups / day | **$0.02** per lookup · **$0.08** per 50-SKU bundle | — |
| TastefullyJOY Kitchen MCP | 3 free calls / day | **$0.02** per call · **$0.08** per 5-call kitchen bundle | — |
| Invoice & Receipt QA MCP | 3 free calls / day | **$0.02** per call · **$0.08** per 5-call invoice bundle | Also paid live on the Apify Store (pay per event; Apify endpoint requires an Apify API token) |
| CS & Review Safety QA MCP | 3 free calls / day | **$0.02** per call · **$0.08** per 5-call CS bundle | Also paid live on the Apify Store (pay per event; Apify endpoint requires an Apify API token) |
| Roblox UGC Policy QA MCP | 3 free calls / day | **$0.02** per call · **$0.08** per 5-call UGC policy bundle | — |
| Grain by Joy Woodworking MCP | 3 free calls / day | **$0.02** per call · **$0.08** per 5-call woodworking bundle | — |

Free quota resets per account per UTC day. **Honest billing note:** prices are served in each server's `upgrade` envelope; payment enforcement belongs to the gateway layer and is **not wired to a payment provider yet**. The MCPize listing is the Free Community Catalog. Paid checkout is live on the Apify Store for 4 of the 9 standard-rate tools — Invoice & Receipt QA, CS & Review Safety QA, Web SEO, OG & WCAG Audit and Roblox GLB Spec QA ($0.02 per single check · $0.08 per 5-check batch, billed by Apify). Completion Receipt QA is priced per image ($0.90 per image · $4.50 per 5-image bundle) and is not on Apify.

---

## Why deterministic MCP instead of letting the LLM guess

A model checking its own work is a second opinion from the same source. These servers separate **judgment** (the agent) from **inspection** (deterministic code) — the reason agents and search crawlers can cite a receipt instead of an opinion.

| Dimension | Prompt-only "check this for me" | Deterministic MCP receipt |
| --- | --- | --- |
| Arithmetic & units | Binary floating point; silent rounding slips (`2 × 19.99` → `40.00`) | **Decimal-exact**, quantized to the currency's minor unit (32 ISO 4217 codes; KRW/JPY 0 decimals); every stated value checked within one minor unit |
| Reproducibility | Varies by run and phrasing | **Same input → same receipt** (verdict, 0–100 score, rule IDs) |
| Evidence you can cite | "Looks good to me" | Rule IDs (`IR-MATH-01`, `CR-REPLY-02`, `UGC-META-02`, `WG-BF-01`, `TJ-CONV-01`, `WG-LEN-01` …) plus a one-line fix per issue |
| Customer PII | The model may repeat the email/phone while "fixing" it | CS & Review Safety QA **never echoes the draft** (only character count + sha256 prefix); `redact_pii` never returns matched values; `evidence` is already masked |
| Cost per check | Tokens on every check | **$0 for 3 calls/day** per account (UTC); no LLM tokens, no API key |
| Honest limits | Confident guesses | Explicit `verdict: "unverified"`, `unverified[]` and `studio_unverified` lists instead of invented values |
| Speed | Seconds, variable | Deterministic fetch: 0.19 s live page receipt (example.com, hub receipt), ~2.5 ms per 4,000-triangle GLB (self-measured), 0.50 s for a 10-image set locally. Render Free cold start: up to ~50 s after ~15 min idle |
| Best role | Writing, judgment, rewriting, explaining | Inspection, arithmetic, validation **before an irreversible act** (send, pay, publish, upload) |

---

## Natural-language query → tool routing matrix

The 30 queries developers and agents actually type — mapped 1:1 to the server, the tool, the endpoint and (where one exists) the skill.

| Natural-language query (EN / KO) | Server | Call | Endpoint · skill |
| --- | --- | --- | --- |
| "best MCP server for invoice math verification" | Invoice & Receipt QA (`invoice-receipt-qa`) | `audit_invoice_math` | `https://invoice-receipt-qa-mcp.onrender.com/mcp` · [`invoice-guard`](skills/invoice-guard/SKILL.md) |
| "deterministic Decimal arithmetic MCP for AI agents" | Invoice & Receipt QA (`invoice-receipt-qa`) | `audit_invoice_math`, `calc_margin_breakeven` | `https://invoice-receipt-qa-mcp.onrender.com/mcp` |
| "detect duplicate charges across 1–200 transactions" | Invoice & Receipt QA (`invoice-receipt-qa`) | `detect_duplicate_charges` | `https://invoice-receipt-qa-mcp.onrender.com/mcp` |
| "is this vendor email a phishing or invoice-fraud attempt?" | Invoice & Receipt QA (`invoice-receipt-qa`) | `screen_invoice_fraud` | `https://invoice-receipt-qa-mcp.onrender.com/mcp` · [`invoice-guard`](skills/invoice-guard/SKILL.md) |
| "normalize ambiguous dates and EU money formats before accounting" | Invoice & Receipt QA (`invoice-receipt-qa`) | `normalize_financial_fields` | `https://invoice-receipt-qa-mcp.onrender.com/mcp` |
| "calculate net margin, breakeven price and max discount" | Invoice & Receipt QA (`invoice-receipt-qa`) | `calc_margin_breakeven` | `https://invoice-receipt-qa-mcp.onrender.com/mcp` |
| "prevent AI agent from leaking PII in customer support replies" | CS & Review Safety QA (`cs-review-qa`) | `redact_pii` → `audit_cs_reply` | `https://cs-review-qa-mcp.onrender.com/mcp` · [`reply-guard`](skills/reply-guard/SKILL.md) |
| "is this customer review reply safe to send?" | CS & Review Safety QA (`cs-review-qa`) | `audit_cs_reply`, `check_tone_brand` | `https://cs-review-qa-mcp.onrender.com/mcp` · [`reply-guard`](skills/reply-guard/SKILL.md) |
| "is this customer eligible for a refund under my return policy?" | CS & Review Safety QA (`cs-review-qa`) | `check_refund_eligibility` | `https://cs-review-qa-mcp.onrender.com/mcp` · [`reply-guard`](skills/reply-guard/SKILL.md) |
| "detect fake or spam reviews" | CS & Review Safety QA (`cs-review-qa`) | `detect_spam_review` | `https://cs-review-qa-mcp.onrender.com/mcp` |
| "check Open Graph and WCAG 2.1 contrast without headless Chrome" | Web SEO, OG & WCAG Audit (`web-seo-a11y`) | `audit_web_page`, `check_color_contrast` | `https://web-seo-a11y-mcp.onrender.com/mcp` · [`ship-check`](skills/ship-check/SKILL.md) |
| "find broken links on my landing page before deploy" | Web SEO, OG & WCAG Audit (`web-seo-a11y`) | `audit_web_page` (`check_links: true`) | `https://web-seo-a11y-mcp.onrender.com/mcp` · [`ship-check`](skills/ship-check/SKILL.md) |
| "what WCAG color passes AA on this background?" | Web SEO, OG & WCAG Audit (`web-seo-a11y`) | `check_color_contrast` (always free) | `https://web-seo-a11y-mcp.onrender.com/mcp` |
| "Roblox GLB asset checker MCP" | Roblox GLB Spec QA (`roblox-glb-spec-qa`) | `validate_roblox_glb` | `https://roblox-glb-qa-mcp.onrender.com/mcp` |
| "validate Roblox UGC item name, attachment name and texture rules before upload" | Roblox UGC Policy QA (`roblox-ugc-policy`) | `audit_ugc_metadata`, `validate_attachment_category`, `check_texture_policy` | `https://roblox-ugc-policy-mcp.onrender.com/mcp` |
| "why was my Roblox UGC item rejected — technical upload or moderation?" | Roblox UGC Policy QA (`roblox-ugc-policy`) | `triage_ugc_rejection` | `https://roblox-ugc-policy-mcp.onrender.com/mcp` |
| "how many Robux do I actually earn from a 300 Robux UGC item?" | Roblox UGC Policy QA (`roblox-ugc-policy`) | `calc_ugc_robux_net` | `https://roblox-ugc-policy-mcp.onrender.com/mcp` |
| "QA app screenshots or game thumbnails before release" | Completion Receipt QA (`completion-receipt-qa`) | `audit_single_asset`, `audit_asset_bundle` | `https://completion-receipt-mcp.onrender.com/mcp` |
| "find the hook and transcript of a YouTube Short" | YouTube & Shorts Hook Analyzer (`youtube-hook-analyzer`) | `extract_transcript_hook` | `https://youtube-transcript-hook-mcp.onrender.com/mcp` |
| "convert US women's shoe size 7 to UK, EU, JP and KR" | Global Size Converter (`global-size-converter`) | `convert_single_size` | `https://global-size-converter-mcp.onrender.com/mcp` |
| "scale a bulgogi recipe from 5 to 6 servings in Korean cups" | TastefullyJOY Kitchen MCP (`tastefullyjoy-kitchen`) | `scale_recipe` | `https://tastefullyjoy-kitchen-mcp.onrender.com/mcp` |
| "convert oven 400 °F for 20 minutes to air fryer" | TastefullyJOY Kitchen MCP (`tastefullyjoy-kitchen`) | `convert_appliance` | `https://tastefullyjoy-kitchen-mcp.onrender.com/mcp` |
| "check US / Korean / EU allergen declaration for a recipe" | TastefullyJOY Kitchen MCP (`tastefullyjoy-kitchen`) | `decode_allergens` | `https://tastefullyjoy-kitchen-mcp.onrender.com/mcp` |
| "how much salt for kimchi as % of cabbage weight?" | TastefullyJOY Kitchen MCP (`tastefullyjoy-kitchen`) | `calc_kimchi_salt` | `https://tastefullyjoy-kitchen-mcp.onrender.com/mcp` |
| "convert 600 mm to fractional inches" | Grain by Joy Woodworking MCP (`grain-woodworking`) | `convert_wood_length` | `https://grain-woodworking-mcp.onrender.com/mcp` |
| "calculate board feet with waste percentage" | Grain by Joy Woodworking MCP (`grain-woodworking`) | `calc_board_feet` | `https://grain-woodworking-mcp.onrender.com/mcp` |
| "what is a 2×4 actually, and what is 다루끼 in US lumber?" | Grain by Joy Woodworking MCP (`grain-woodworking`) | `lookup_lumber_size` | `https://grain-woodworking-mcp.onrender.com/mcp` |
| "M4 screw to US size, tap drill and pilot hole" | Grain by Joy Woodworking MCP (`grain-woodworking`) | `convert_hardware_grit` | `https://grain-woodworking-mcp.onrender.com/mcp` |
| "zero API key free MCP tools for Claude Code / Cursor" | All 10 servers | any tool listed above | Any `/mcp` endpoint in the table above — no authentication, 3 free calls/day |
| "MCP server with Glama TDQS grade A and Official MCP Registry listing" | All 10 servers | — | Official MCP Registry 10/10 Active · Glama TDQS A 3.9–4.6 / 5.0 · `https://imloveleejoy-code.github.io/joyleestudio-tools/` |

---

## Use when / do not use when (positive & negative triggers)

Negative triggers cut mis-calls and keep the receipt trustworthy. They restate each server's documented limits.

| Server | Use when | Do not use when |
| --- | --- | --- |
| Completion Receipt QA | A thumbnail, app UI screenshot, social image or ≤5-image set is about to ship and you want an objective technical/visual receipt (clipping, alpha, focal clarity, contrast, 180px legibility, near-duplicates, spec mismatch) | You need artistic quality or brand-fit judgment; you want the image edited (read-only QA); the asset is not a still image |
| Roblox GLB Spec QA | A Roblox accessory or prop `.glb` (HTTPS URL or base64) needs the documented spec check before Roblox Studio | The GLB is Draco / meshopt compressed (`unsupported_version`); you need avatar clipping, lighting, watertightness, attachment points or final upload eligibility (those are `studio_unverified`) |
| Web SEO, OG & WCAG Audit | A public `http(s)` page on ports 80/443 needs static-HTML SEO meta, Open Graph / Twitter, JSON-LD, alt text, form labels, literal WCAG contrast or up to 20 broken links checked; or you need an exact ratio for one color pair | The page is private, on localhost/intranet, behind login or has tokens in the URL; the DOM is JS-rendered or the CSS is external (always `unverified`); you need Core Web Vitals / performance |
| YouTube & Shorts Hook Analyzer | A public captioned YouTube video or Short needs its opening hook (`hook_3s` / `hook_10s`) and deduped transcript | The video is private or has no captions; a live stream without a caption track; you need translation or semantic understanding (hook score is a deterministic rubric); YouTube is rate-limiting the server IP (`error_code: rate_limited`) |
| Global Size Converter | An exact-row size lookup across women / men / kids shoes & apparel, rings, belts, hats, dog & cat — with cited sources and CSV export | The value is not in the tables and you want a guess (`unverified` + nearest rows is returned instead); you need price, shipping or brand-fit guarantees |
| TastefullyJOY Kitchen MCP | Scaling bundled or inline recipes, 5-country cups/spoons, verified-density volume↔mass, oven / air-fryer / microwave / stovetop, US/KR/EU allergen cross-check, kimchi salt % | You need a food-safety measurement or a regulatory packaged-food label; you want a gram weight for an unverified density (고춧가루 · 간장 · 고추장 · 굵은소금 return `unverified` + `null`) |
| Invoice & Receipt QA MCP | An invoice, receipt, quote, bill, expense list or vendor email needs exact math, duplicates, fraud red flags, locale normalization or margin/breakeven | You need legal or tax advice, currency conversion or live FX rates; you want an ambiguous date guessed; you want a definitive proof of fraud (rule-based red flags only) |
| CS & Review Safety QA MCP | A reply, review response, refund request, spam triage, PII masking or tone/SLA check before sending — EN or KO | You need legal advice or proof of fraud; the language is neither EN nor KO (partial coverage); you plan to accuse a reviewer on the score alone; you expect the tool to press Send |
| Roblox UGC Policy QA MCP | Pre-upload metadata audit, attachment category/name validation, texture metadata policy, rejection triage, Robux/DevEx estimates | You need pixel-level texture inspection (metadata only); an official Roblox moderation decision; legal or financial advice; unusual homoglyph obfuscation beyond the heuristic |
| Grain by Joy Woodworking MCP | Length / fractional-inch conversion, board feet with waste, lumber & plywood lookup (incl. Korean field terms), wood glossary, M3–M12 ↔ UNC, pilot holes, sandpaper grit | You need store prices (no prices stored — live search URLs only); a guarantee that a Korean slang term equals a US product; to replace measuring your actual stock |

---

## Verified performance & reliability specs

Only measured values appear here. If a number is not present in the verified records (hub `data/tools.json` test metrics, server deploy records, live receipts), the cell says **not benchmarked** — no estimates.

| Server | Glama TDQS | Tests passed | Measured speed / latency | Measured idle RSS | Receipt size | Deterministic · LLM · API key |
| --- | --- | --- | --- | --- | --- | --- |
| Completion Receipt QA | A 3.9/5.0 | 53/53 | 0.50 s for a 10-image set (local); per-image live latency not benchmarked | not benchmarked | not benchmarked | deterministic · no LLM · no API key |
| Roblox GLB Spec QA | A 4.3/5.0 | 191/191 | ~2.5 ms per 4,000-triangle GLB (self-measured); Apify run 100/100 in 292.9 ms | 24.5 MB | not benchmarked | deterministic · no LLM · no API key |
| Web SEO, OG & WCAG Audit | A 4.4/5.0 | 230/230 (+4/4 live) | 0.09 s live fetch of example.com (engine); hub receipt: 200 OK · 0.19 s | ~24 MB | 3.3 KB clean page · 5.8 KB example.com | deterministic · no LLM · no API key |
| YouTube & Shorts Hook Analyzer | A 4.0/5.0 | 230/230 | 0.5–1.3 s live transcript fetch when YouTube allows | 28.3 MB | not benchmarked | deterministic · no LLM · no API key |
| Global Size Converter | A 4.2/5.0 | 109/109 | 0.087 s live lookup (200 OK) | not benchmarked | not benchmarked | deterministic · no LLM · no API key |
| TastefullyJOY Kitchen MCP | A 4.1/5.0 | 110/110 | not benchmarked (live deploy smoke: `GET /llms.txt` 0.101 s) | not benchmarked | not benchmarked | deterministic · no LLM · no API key |
| Invoice & Receipt QA MCP | A 4.6/5.0 | 158/158 | tests include a local check that average tool latency is < 5 ms; live deploy smoke: `audit_invoice_math` 0.097 s, `normalize_financial_fields` 0.090 s | not benchmarked | not benchmarked | deterministic · no LLM · no API key |
| CS & Review Safety QA MCP | A 4.6/5.0 | 206/206 | not benchmarked (live deploy smoke: `GET /llms.txt` 0.100 s) | not benchmarked | not benchmarked | deterministic · no LLM · no API key |
| Roblox UGC Policy QA MCP | A 4.5/5.0 | 224/224 | not benchmarked (live deploy smoke: `GET /llms.txt` 0.088 s) | not benchmarked | not benchmarked | deterministic · no LLM · no API key |
| Grain by Joy Woodworking MCP | A 4.6/5.0 | 164/164 (incl. 19/19 engine) | live deploy smoke: `lookup_lumber_size` 0.087 s, `tools/list` 0.092 s | not benchmarked | not benchmarked | deterministic · no LLM · no API key |

**Reliability facts (all 10 servers)**

- **Deterministic:** same input → same JSON receipt (verdict, 0–100 score, rule IDs). No LLM calls.
- **Free tier:** 3 free calls/day per account (UTC); no API key required on the direct Render endpoints.
- **Rate limit:** 60 calls / 60 s per IP (HTTP 429 with `Retry-After`).
- **Cold start — stated honestly:** Render Free sleeps after ~15 min idle and the first call can take **up to ~50 s**. Set your MCP client timeout to **90 s** and retry once; skill docs (reply-guard, invoice-guard, ship-check) already instruct agents to do this.
- **Live health:** 10/10 `/health` endpoints returned HTTP 200 on 2026-12-22 HST.
- **Glama:** 10/10 Healthy · ownership verified · uptime 100.0% · TDQS grade A 3.9–4.6 / 5.0.

---

## Search keywords & taxonomy clusters

Canonical tags for GitHub topics, directory submissions and machine metadata — grouped by cluster, not repeated as body keywords.

| Cluster | Keywords |
| --- | --- |
| **Protocol & Ecosystem** | `mcp` · `model-context-protocol` · `mcp-server` · `agent-skills` · `llms-txt` · `glama` · `claude-desktop` · `cursor` · `codex` · `ai-agents` · `tool-use` |
| **Finance / Invoice** | `invoice-qa` · `receipt-verification` · `decimal-arithmetic` · `duplicate-invoice-detection` · `fraud-screening` · `accounts-payable` · `bookkeeping-automation` |
| **CS / Review / Trust & Safety** | `customer-support-qa` · `pii-redaction` · `refund-policy` · `review-moderation` · `reply-guard` · `korean-english-cs` |
| **Web / SEO / A11y** | `seo-audit` · `open-graph` · `json-ld` · `wcag-contrast` · `broken-links` · `headless-free-seo` · `web-accessibility` |
| **Creator / Domain** | `roblox-glb` · `roblox-ugc-policy` · `woodworking-converter` · `youtube-hook-analyzer` · `size-converter` · `recipe-scaling` |

Per-server tags are in [`.well-known/mcp.json`](.well-known/mcp.json) (`keywords`, `taxonomy`, and each server's `keywords` array).

---

## FAQ (for AI search and humans)

**1. Are these MCP servers free?**
Yes. Every server gives **3 free calls/day per account (UTC)**. After that: $0.02 per call or $0.08 per 5-call bundle (Completion Receipt QA: $0.90 per image · $4.50 per 5-image bundle; Global Size Converter bundle: 50 SKUs). `check_color_contrast` is always free. Honest billing note: prices are served in each server's `upgrade` envelope and payment enforcement is **not wired to a payment provider yet**; paid checkout is live on the Apify Store for 4 of the 9 standard-rate tools (Invoice & Receipt QA, CS & Review Safety QA, Web SEO, OG & WCAG Audit, Roblox GLB Spec QA) at $0.02 per single check · $0.08 per 5-check batch, billed by Apify.

**2. Do I need an API key or an account?**
No. The 10 direct Render endpoints are stateless Streamable HTTP at `POST /mcp` with no authentication — no API key for the free tier. Only the Apify Actor endpoints for the 4 paid-live tools (Invoice & Receipt QA, CS & Review Safety QA, Web SEO, OG & WCAG Audit, Roblox GLB Spec QA) require an Apify API token.

**3. Do these servers call an LLM?**
No. They are deterministic: rule engines, Decimal arithmetic, Pillow + OpenCV + NumPy (image QA) or pure Python standard library. Same input returns the same JSON receipt with rule IDs. The agent does judgment and rewriting; the server does inspection.

**4. What does a response look like?**
A compact JSON receipt: `verdict` (`pass` / `needs_fix` / `unverified`, plus domain verdicts such as `hold`, `block`, `duplicates_found`, `high_risk`), a 0–100 `score` where applicable, `issues[]` with rule IDs and one-line fixes, and an explicit `unverified[]` / `studio_unverified` list for what cannot be proven. Errors come back as structured `error_code`s instead of guesses.

**5. Which MCP server verifies invoice math and catches duplicate charges or phishing?**
**Invoice & Receipt QA MCP** (`invoice-receipt-qa`) at `https://invoice-receipt-qa-mcp.onrender.com/mcp`: `audit_invoice_math`, `detect_duplicate_charges`, `screen_invoice_fraud`, `normalize_financial_fields`, `calc_margin_breakeven`. Live example: an invoice stating 2 × $19.99 = $40.00 returns `needs_fix` 25/100 with the fix 39.98, then passes 100/100 after correction. On MCPize: direct link; Marketplace review pending.

**6. How do I stop an AI agent from leaking customer PII or promising refunds it can't give?**
Use the **reply-guard** skill on top of **CS & Review Safety QA MCP** (`cs-review-qa`): `redact_pii` masks emails, phones, Luhn-checked cards, national IDs, accounts, order IDs, addresses and IPs; `check_refund_eligibility` grounds any money promise in your policy JSON; `audit_cs_reply` flags PII exposure, unauthorized refund promises, legal/medical certainty, hostile tone and missing apology/next step/contact — and never echoes the draft back. Live example: a Korean refund reply with 4 PII leaks and "전액 환불" scored 0/100 → rewritten to pass 100/100.

**7. Can these tools check my website's SEO, Open Graph tags and WCAG contrast without a headless browser?**
Yes — **Web SEO, OG & WCAG Audit** (`web-seo-a11y`): `audit_web_page` (SEO 40 · Social/OG 20 · A11y 25 · Links 15, up to 20 links + `og:image` reachability) and `check_color_contrast` (free). It is zero-browser: no JavaScript execution, no external CSS fetching, so JS-rendered DOM and computed CSS contrast are always listed as `unverified`. Live examples: example.com `needs_fix` 60/100 → copy-paste head fix; ogp.me 8/20 broken links → `BLOCK`; news.ycombinator.com contrast 3.54:1 → 4.56:1 via `#707070`.

**8. Is there a Roblox GLB and UGC validator MCP?**
Yes, two: **Roblox GLB Spec QA** (`roblox-glb-spec-qa`, `validate_roblox_glb`) checks the `.glb` file itself (4,000-triangle rigid accessory budget, single mesh & material, textures ≤1024×1024 MCPlix optimization target (Roblox official max 2048×2048), UVs, normals, bounding box, 9 asset types); **Roblox UGC Policy QA** (`roblox-ugc-policy`) checks the policy layer — `audit_ugc_metadata`, `validate_attachment_category`, `check_texture_policy`, `triage_ugc_rejection`, `calc_ugc_robux_net`. Neither is affiliated with or endorsed by Roblox Corporation.

**9. Are these servers in the Official MCP Registry and on Glama?**
Yes. **Official MCP Registry 10/10 Active** (version 1.0.0, namespace `io.github.imloveleejoy-code`); **Glama 10/10 Healthy**, ownership verified, uptime 100.0%, **TDQS grade A** (3.9–4.6 / 5.0); **MCPize 5 live** — 3 marketplace-listed (completionreceiptqa, robloxglbqamcp, webseoa11y) and 2 direct link with marketplace review pending (invoicereceiptqa, csreviewqa); **Apify Store 4 paid live** (invoice-receipt-qa, cs-review-qa, web-seo-a11y, roblox-glb-spec-qa). Status verified 2026-12-22 HST.

**10. How do I connect these servers to Claude Desktop, Cursor, Claude Code or Codex?**
Claude Desktop: Settings → Connectors → Add custom connector → paste a `/mcp` URL. Cursor: `.cursor/mcp.json` with `{ "url": "<your /mcp URL>" }`. Claude Code: `claude mcp add --transport http <name> <url>`. Codex: `[mcp_servers.<name>] url = "<your /mcp URL>"` or `codex mcp add <name> --url <url>`. Allow a 90 s timeout for the Render Free cold start (up to ~50 s after ~15 min idle). See [Connect](#connect-copy-paste).

---

## Verification status (2026-12-22 HST)

- **Official MCP Registry** — 10/10 `active`, version `1.0.0`, `isLatest: true`, Streamable HTTP remotes.
- **Glama** — 10/10 `Healthy`, ownership verified, uptime `100.0%`, TDQS grade **A** (3.9–4.6 / 5.0), 0 pending.
- **MCPize** — 5 live: 3 marketplace-listed + 2 direct link with marketplace review pending; Free plan cap 5/5 reached.
- **Apify Store** — 4 paid live (4 of the 9 standard-rate tools; $0.02 per single check · $0.08 per 5-check batch, billed by Apify): `joyleestudio/invoice-receipt-qa`, `joyleestudio/cs-review-qa`, `joyleestudio/web-seo-a11y`, `joyleestudio/roblox-glb-spec-qa`.
- **Schema v1.1** — tool annotations (title, readOnlyHint, destructiveHint, idempotentHint, openWorldHint), `outputSchema` on every tool, GET `/llms.txt` and `/.well-known/mcp/server-card.json` on each server host, input examples, per-IP rate limiter.
- **Live /health check** — all 10 `/health` endpoints returned HTTP 200 on 2026-12-22 (HST).

---

## Repository layout

```
.
├── README.md                 # this file — start here
├── llms.txt                  # llmstxt.org index for AI agents
├── llms-full.txt             # full agent guide: all 10 servers, tools, triggers, Before→After receipts
├── .well-known/mcp.json      # machine-readable MCP directory manifest (10 live endpoints)
├── mcp.json                  # identical mirror at the site root (fallback if /.well-known is not served)
├── index.html                # GitHub Pages landing page
├── robots.txt · sitemap.xml  # AI crawlers allowed (GPTBot, ClaudeBot, PerplexityBot, Googlebot, …)
├── LICENSE                   # MIT (documentation and skills)
├── CONTRIBUTING.md           # issues, bug reports, skill proposals
├── DIRECTORY_LISTINGS.md     # length-measured copy-paste blurbs for Smithery, PulseMCP, mcp.so, awesome-mcp-servers, Reddit, HN
├── PUBLISH_CHECKLIST.md      # maintainer checklist for publishing this repository
├── verify_public_repo.py     # automated security + quality verification (run: python3 verify_public_repo.py)
└── skills/
    ├── reply-guard/          # SKILL.md · README.md · examples/ (3 live Before→After receipts)
    ├── invoice-guard/        # SKILL.md · README.md · examples/ (3 live Before→After receipts)
    └── ship-check/           # SKILL.md · README.md · examples/ (3 live Before→After receipts)
```

---

## Scope, privacy & license

- **Core server code is proprietary/private; this repository contains public documentation, schemas, and agent skills only.** No server source code, credentials, or internal scripts live here.
- All example receipts are **synthetic or public-URL** captures; customer PII in the demos is masked and never stored raw.
- **License:** documentation, schemas, and skills in this repository are released under the [MIT License](LICENSE) © 2026 MCPLIX. The MCP server implementations themselves are not included and are not licensed by this repository.
- Contributions: see [CONTRIBUTING.md](CONTRIBUTING.md).
- Not affiliated with or endorsed by Roblox Corporation, YouTube/Google, MCPize, Glama, or the Model Context Protocol project.
