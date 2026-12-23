# DIRECTORY_LISTINGS.md — copy-paste canonical blurbs (verified 2026-12-22 HST)

Canonical listing copy for MCP directories, awesome-lists, launch posts and AI-answer surfaces. Every number and URL here comes from the verified records (MCPLIX Tool Hub `data/tools.json`, server deploy records, live receipts). Nothing is published yet — copy from here when Joy approves a listing.

- **Repository / GitHub Pages:** https://imloveleejoy-code.github.io/joyleestudio-agent-skills/
- **Tool Hub:** https://imloveleejoy-code.github.io/joyleestudio-tools/
- **Agent files:** https://imloveleejoy-code.github.io/joyleestudio-agent-skills/llms.txt · https://imloveleejoy-code.github.io/joyleestudio-agent-skills/llms-full.txt · https://imloveleejoy-code.github.io/joyleestudio-agent-skills/.well-known/mcp.json
- **Core statement:** Core server code is proprietary/private; this repository contains public documentation, schemas, and agent skills only.
- **Honest status line:** Official MCP Registry 10/10 Active (v1.0.0) · Glama 10/10 Healthy, ownership verified, uptime 100.0%, TDQS grade A (3.9–4.6 / 5.0) · MCPize 5 live (3 marketplace-listed · 2 direct link, Marketplace review pending) · Apify Store 4 paid live (Invoice & Receipt QA, CS & Review Safety QA, Web SEO, OG & WCAG Audit, Roblox GLB Spec QA) · 3 free calls/day per account (UTC), no LLM, no API key on the direct Render endpoints.

---

## 1. Blurbs by length (measured with Python `len()`)

### One-liner — 96 chars

```text
Agent Skills + 10 deterministic MCP servers for AI agents. 3 free calls/day, no LLM, no API key.
```

### Meta description — 147 chars (target 150–160; use as-is or extend to 160)

```text
Drop-in Agent Skills and 10 deterministic MCP servers for AI agents: invoice QA, CS reply safety, web SEO/a11y audits, Roblox QA. 3 free calls/day.
```

### 300-character catalog blurb — 298 chars

```text
10 live deterministic MCP servers + 3 drop-in Agent Skills: invoice QA, CS reply safety & PII redaction, web SEO/OG/WCAG audit, Roblox GLB & UGC policy QA, image QA, YouTube hook, size, kitchen, woodworking. JSON receipts, no LLM, no API key, 3 free calls/day. Registry 10/10 Active · Glama TDQS A.
```

### English full description (about 1,100 chars)

```text
MCPLIX Agent Skills & MCP Directory is the public home of 10 live, deterministic MCP servers and 3 drop-in Agent Skills for Claude, Cursor, Codex, ChatGPT and any Streamable HTTP agent.

Every server is stateless Streamable HTTP (JSON-RPC 2.0), makes no LLM calls, needs no API key on the direct Render endpoints, and gives 3 free calls/day per account (UTC): $0.02 per call or $0.08 per 5-call bundle after that (Completion Receipt QA: $0.90 per image, $4.50 per 5-image bundle; check_color_contrast is always free). Each call returns a compact JSON receipt with a verdict, a 0–100 score where applicable, rule IDs, one-line fixes and an explicit unverified list for what cannot be proven.

The three free skills are reply-guard (pre-send QA for customer replies and review responses), invoice-guard (pre-pay QA for invoices, receipts, quotes and vendor payment emails) and ship-check (pre-ship QA for SEO, Open Graph, WCAG contrast and broken links).

Verified 2026-12-22 HST: Official MCP Registry 10/10 Active (v1.0.0); Glama 10/10 Healthy, ownership verified, uptime 100.0%, TDQS grade A (3.9–4.6 / 5.0); MCPize 5 live (3 marketplace-listed; 2 direct link, Marketplace review pending); Apify Store 4 paid live (Invoice & Receipt QA, CS & Review Safety QA, Web SEO, OG & WCAG Audit, Roblox GLB Spec QA). Render Free cold start: the first call after ~15 min idle can take up to ~50 s — use a 90 s timeout. Core server code is proprietary/private; the repository contains public documentation, schemas and agent skills only.
```

### Korean one-liner / 설명

```text
MCPLIX 에이전트 스킬·MCP 디렉터리 — 결정론적 MCP 서버 10종과 무료 드롭인 스킬 3종(고객 답장 reply-guard · 인보이스 검산 invoice-guard · 배포 전 SEO 점검 ship-check). 하루 3회 무료, LLM 호출 없음, API 키 불필요, 컴팩트 JSON 영수증.
```

---

## 2. Suggested tags & search keyword clusters

**GitHub Topics (15):**

```text
mcp, mcp-server, model-context-protocol, ai-agents, agent-skills, claude-code, cursor, llms-txt, agent-seo, generative-engine-optimization, ai-search, customer-support, invoice-automation, seo-audit, accessibility
```

**Taxonomy clusters** (use as directory categories / tags, not as repeated body keywords):

| Cluster | Keywords |
| --- | --- |
| **Protocol & Ecosystem** | `mcp` · `model-context-protocol` · `mcp-server` · `agent-skills` · `llms-txt` · `glama` · `claude-desktop` · `cursor` · `codex` · `ai-agents` · `tool-use` |
| **Finance / Invoice** | `invoice-qa` · `receipt-verification` · `decimal-arithmetic` · `duplicate-invoice-detection` · `fraud-screening` · `accounts-payable` · `bookkeeping-automation` |
| **CS / Review / Trust & Safety** | `customer-support-qa` · `pii-redaction` · `refund-policy` · `review-moderation` · `reply-guard` · `korean-english-cs` |
| **Web / SEO / A11y** | `seo-audit` · `open-graph` · `json-ld` · `wcag-contrast` · `broken-links` · `headless-free-seo` · `web-accessibility` |
| **Creator / Domain** | `roblox-glb` · `roblox-ugc-policy` · `woodworking-converter` · `youtube-hook-analyzer` · `size-converter` · `recipe-scaling` |

---

## 3. Verified performance & reliability specs (canonical, shared with README / llms-full.txt)

Only measured values. **not benchmarked** = no verified measurement in the records; never replace it with an estimate.

| Server | Glama TDQS | Tests passed | Measured speed / latency | Measured idle RSS | Receipt size |
| --- | --- | --- | --- | --- | --- |
| Completion Receipt QA | A 3.9/5.0 | 53/53 | 0.50 s for a 10-image set (local); per-image live latency not benchmarked | not benchmarked | not benchmarked |
| Roblox GLB Spec QA | A 4.3/5.0 | 191/191 | ~2.5 ms per 4,000-triangle GLB; Apify run 100/100 in 292.9 ms | 24.5 MB | not benchmarked |
| Web SEO, OG & WCAG Audit | A 4.4/5.0 | 230/230 (+4/4 live) | 0.09 s live fetch (engine); hub receipt 200 OK · 0.19 s | ~24 MB | 3.3 KB clean page · 5.8 KB example.com |
| YouTube & Shorts Hook Analyzer | A 4.0/5.0 | 230/230 | 0.5–1.3 s live transcript fetch when YouTube allows | 28.3 MB | not benchmarked |
| Global Size Converter | A 4.2/5.0 | 109/109 | 0.087 s live lookup (200 OK) | not benchmarked | not benchmarked |
| TastefullyJOY Kitchen MCP | A 4.1/5.0 | 110/110 | not benchmarked (live deploy smoke: `GET /llms.txt` 0.101 s) | not benchmarked | not benchmarked |
| Invoice & Receipt QA MCP | A 4.6/5.0 | 158/158 | tests include a local check that average tool latency is < 5 ms; live deploy smoke: `audit_invoice_math` 0.097 s, `normalize_financial_fields` 0.090 s | not benchmarked | not benchmarked |
| CS & Review Safety QA MCP | A 4.6/5.0 | 206/206 | not benchmarked (live deploy smoke: `GET /llms.txt` 0.100 s) | not benchmarked | not benchmarked |
| Roblox UGC Policy QA MCP | A 4.5/5.0 | 224/224 | not benchmarked (live deploy smoke: `GET /llms.txt` 0.088 s) | not benchmarked | not benchmarked |
| Grain by Joy Woodworking MCP | A 4.6/5.0 | 164/164 (incl. 19/19 engine) | live deploy smoke: `lookup_lumber_size` 0.087 s, `tools/list` 0.092 s | not benchmarked | not benchmarked |

**Reliability (all 10):** deterministic (same input → same JSON receipt) · no LLM calls · free tier 3 calls/day per account (UTC), no API key on direct Render endpoints · rate limit 60 calls / 60 s per IP (HTTP 429 + `Retry-After`) · **Render Free cold start: first call after ~15 min idle up to ~50 s → set client timeout 90 s, retry once** · all 10 `/health` returned HTTP 200 on 2026-12-22 HST.

---

## 4. Directory-specific submissions

### 4.1 Smithery

- **What to submit:** the 10 servers individually (Server URL = the `/mcp` endpoint), or the GitHub repository as a listing pointing at the hub.
- **Name:** `MCPLIX MCP QA Suite` (or each server's name from the README table).
- **Description:** use the 147-char meta description (§1).
- **Homepage / repo:** https://imloveleejoy-code.github.io/joyleestudio-agent-skills/ · Hub: https://imloveleejoy-code.github.io/joyleestudio-tools/
- **Tags:** §2 (Protocol & Ecosystem + the server's cluster).
- **Endpoints (copy):** `https://completion-receipt-mcp.onrender.com/mcp` · `https://roblox-glb-qa-mcp.onrender.com/mcp` · `https://web-seo-a11y-mcp.onrender.com/mcp` · `https://youtube-transcript-hook-mcp.onrender.com/mcp` · `https://global-size-converter-mcp.onrender.com/mcp` · `https://tastefullyjoy-kitchen-mcp.onrender.com/mcp` · `https://invoice-receipt-qa-mcp.onrender.com/mcp` · `https://cs-review-qa-mcp.onrender.com/mcp` · `https://roblox-ugc-policy-mcp.onrender.com/mcp` · `https://grain-woodworking-mcp.onrender.com/mcp`
- **Note:** no auth. If the directory pings a cold endpoint, retry after ~50 s. Do not claim a hosted deployment or source code.

### 4.2 PulseMCP

- **Server name:** `MCPLIX Agent Skills & MCP Directory` (one listing) or each server.
- **Short description (one-liner):** §1 96-char line.
- **Long description:** §1 English full description.
- **Website / docs:** https://imloveleejoy-code.github.io/joyleestudio-agent-skills/ · https://imloveleejoy-code.github.io/joyleestudio-agent-skills/llms-full.txt
- **Category:** Developer Tools · QA · (server-specific: Finance, Customer Support, SEO, Creator, Kitchen, Woodworking).
- **Tags:** §2.

### 4.3 mcp.so

- **Name:** `MCPLIX MCP QA Suite` — 10 deterministic Streamable HTTP MCP servers.
- **Description:** §1 298-char catalog blurb.
- **Link:** https://imloveleejoy-code.github.io/joyleestudio-tools/
- **Server endpoints:** see §4.1 list. **Tags:** §2.
- **Note:** link only to endpoints that are live; keep the MCPize wording honest (see §6).

### 4.4 `punkpeye/awesome-mcp-servers` PR — single table row

Add one row under the fitting section (Developer Tools / QA, or per-server rows under the relevant categories). One entry per PR is the common rule — check the current CONTRIBUTING.md first.

```markdown
| [MCPLIX MCP suite](https://imloveleejoy-code.github.io/joyleestudio-tools/) | 10 deterministic MCP servers for AI agents — invoice math/fraud QA, CS reply safety & PII redaction, web SEO/OG/WCAG audit, Roblox GLB & UGC policy QA, image receipt QA, YouTube hook analysis, size converter, kitchen calculator, woodworking calculator (Streamable HTTP, no LLM, 3 free calls/day) | ✅ |
```

PR title: `Add MCPLIX MCP suite (10 deterministic QA & domain MCP servers)`

PR body (copy):

```text
Adds one entry for the MCPLIX MCP suite — 10 live Streamable HTTP MCP servers, all Active in the Official MCP Registry (v1.0.0) and Healthy on Glama (ownership verified, TDQS grade A 3.9–4.6 / 5.0).

- Hub: https://imloveleejoy-code.github.io/joyleestudio-tools/
- Agent index: https://imloveleejoy-code.github.io/joyleestudio-agent-skills/llms.txt
- Machine-readable manifest (10 endpoints): https://imloveleejoy-code.github.io/joyleestudio-agent-skills/.well-known/mcp.json

Servers: completion-receipt-qa, roblox-glb-spec-qa, web-seo-a11y, youtube-hook-analyzer, global-size-converter, tastefullyjoy-kitchen, invoice-receipt-qa, cs-review-qa, roblox-ugc-policy, grain-woodworking.
Each server is Streamable HTTP (JSON-RPC 2.0), makes no LLM calls, needs no API key on the direct Render endpoints, and gives 3 free calls/day per account (UTC).
```

### 4.5 Reddit `r/mcp` — Showcase post (disclosure first)

**Title:** `Showcase: 10 deterministic MCP servers + 3 free Agent Skills (invoice QA, CS reply safety, web SEO/a11y, Roblox QA)`

```text
Disclosure: I built these. They're live now — no waitlist. 3 free calls/day per account (UTC); after that $0.02/call or $0.08 per 5-call bundle (billing isn't wired to a payment provider yet).

10 Streamable HTTP MCP servers, all Active in the Official MCP Registry and Healthy on Glama (ownership verified, TDQS grade A 3.9–4.6 / 5.0). No LLM in the loop — deterministic rules, Decimal math, compact JSON receipts with verdict, score, rule IDs, fixes and an explicit `unverified` list.

Examples:
- Invoice QA: 2 × $19.99 written as $40.00 → needs_fix 25/100 → fix 39.98 → pass 100/100.
- CS & Review QA: Korean refund reply leaking email/phone/card/order id + "전액 환불" → needs_fix 0/100 → rewritten to pass 100/100.
- Web SEO & a11y: example.com → needs_fix 60/100 with copy-paste OG/JSON-LD/h1 fixes; ogp.me → 8/20 broken links → BLOCK.

Three free Agent Skills on top: reply-guard, invoice-guard, ship-check.
Hub: https://imloveleejoy-code.github.io/joyleestudio-tools/
Docs + endpoints: https://imloveleejoy-code.github.io/joyleestudio-agent-skills/
Known limits: Render Free cold start up to ~50 s after ~15 min idle; MCPize has 3 marketplace-listed and 2 direct-link servers with Marketplace review pending; rule-based flags are not legal advice or proof of fraud.
```

### 4.6 Hacker News — Show HN

**Title (76 chars):** `Show HN: Deterministic MCP servers for invoice math, CS replies, and web SEO`

**First comment opener:**

```text
Hi HN — solo builder. I shipped 10 small deterministic MCP servers on a $0 budget (Render free tier, GitHub Pages). All 10 are Active in the Official MCP Registry and Healthy on Glama (ownership verified, TDQS grade A 3.9–4.6 / 5.0). No LLM in the loop: same input → same JSON receipt with rule IDs, and an explicit `unverified` list when something can't be verified.

Hub: https://imloveleejoy-code.github.io/joyleestudio-tools/
Docs + llms-full.txt: https://imloveleejoy-code.github.io/joyleestudio-agent-skills/
```

### 4.7 llms.txt / AI directory submission line

```text
MCPLIX Agent Skills & MCP Directory — https://imloveleejoy-code.github.io/joyleestudio-agent-skills/llms.txt
```

---

## 5. Claims guardrails (do / don't)

**Always true (safe to repeat):**

- 10 live Streamable HTTP MCP servers · Official MCP Registry 10/10 Active (v1.0.0) · Glama 10/10 Healthy, ownership verified, uptime 100.0%, TDQS grade A (3.9–4.6 / 5.0) · Apify Store 4 paid live (`joyleestudio/invoice-receipt-qa`, `joyleestudio/cs-review-qa`, `joyleestudio/web-seo-a11y`, `joyleestudio/roblox-glb-spec-qa`).
- MCPize: **5 live — 3 marketplace-listed** (`completionreceiptqa`, `robloxglbqamcp`, `webseoa11y`) and **2 direct link; Marketplace review pending** (`invoicereceiptqa`, `csreviewqa`). MCPize Free plan cap is 5 servers (5/5 reached) — the other 5 are direct Render endpoints only.
- 3 free calls/day per account (UTC); $0.02/call · $0.08 per 5-call bundle; Completion Receipt QA $0.90/image · $4.50 per 5-image bundle; `check_color_contrast` always free.
- No LLM calls · no API key on direct Render endpoints · deterministic receipts · explicit `unverified` lists.
- Render Free cold start: up to ~50 s after ~15 min idle (use a 90 s timeout).

**Never say:**

- ❌ "Invoice QA and CS & Review QA are listed on MCPize" — they are **direct link; Marketplace review pending**.
- ❌ "Paid plans / checkout live" — billing is **not wired to a payment provider yet** (only the 4 Apify Store actors are paid live; MCPize stays on the Free Community Catalog).
- ❌ Superlative or absolute accuracy claims (for example “100 percent accurate”, “top-ranked”, promises of a certain outcome) or invented latency/RSS numbers — use §3 only, and keep **not benchmarked** where noted.
- ❌ "Open source server" — core server code is proprietary/private; only docs, schemas and skills are MIT.
- ❌ "Official Roblox / YouTube / Google tool" — not affiliated with or endorsed by them.
