# ship-check 🚢 — the pre-ship gate for SEO, Open Graph, accessibility & broken links

A portable **Agent Skill** (`SKILL.md`) that sits on top of the **Web SEO & A11y MCP** server
(`web-seo-a11y-mcp`). Before any page, landing page, blog post or docs URL is shipped, deployed,
published or shared, ship-check **stops, runs a deterministic zero-browser audit of the live public
URL over MCP, blocks high-severity failures, hands back copy-paste HTML/CSS fixes, and prints a
one-line QA receipt with an honest `unverified` list.**

- **MCP endpoint:** `https://web-seo-a11y-mcp.onrender.com/mcp` (Streamable HTTP, no auth)
- **Health:** `https://web-seo-a11y-mcp.onrender.com/health`
- **Public listing (MCPize):** `https://mcpize.com/mcp/webseoa11y`
- **Official Registry ID:** `io.github.imloveleejoy-code/web-seo-a11y` (v1.0.0)
- **Pricing:** first **3 page audits/day** (UTC) free → then **$0.02** per page or **$0.08** per 5-page batch · `check_color_contrast` is a free utility
- **Languages:** English & Korean (EN/KO trigger phrases in the skill description)
- **This folder is self-contained:** `SKILL.md` + live receipts in `examples/` (repo-wide checks: `verify_public_repo.py` at the repository root)

---

## Why not just a prompt?

A "check my SEO" prompt writes HTML and then grades its own homework — it will happily invent an
`og:image` that 404s, miss a `noindex`, and call low-contrast gray text "fine". ship-check separates
**judgment** (the agent) from **inspection** (deterministic MCP rules on the live URL):

| | Prompt-only "check my page" | **ship-check + `web-seo-a11y-mcp`** |
| --- | --- | --- |
| Evidence | guesses from the snippet you pasted | **fetches the live public URL** and returns a compact JSON receipt (verdict, 0–100 score, issues, fixes) |
| SEO / meta | spotty | title length 30–60, description 70–160, canonical, `lang`, viewport, `robots noindex`, h1 count, heading skips, JSON-LD validity |
| Open Graph / Twitter | "add og tags" | og:title / description / image / url + twitter:card, and **og:image HTTP 200 verified** |
| Accessibility | vibes | img alt, form labels, accessible link/button names, **literal WCAG 2.1 contrast** (`check_color_contrast` for exact ratios + nearest compliant hex) |
| Broken links | doesn't check | up to 20 unique links (HEAD→GET fallback) + exact HTTP status codes |
| Honesty | pretends static HTML = rendered page | JS-rendered DOM, external stylesheets and **computed CSS contrast are always `unverified`** — and the gate refuses to call that a pass |
| Proof | "looks good to me" | machine-readable receipt + one-line QA receipt; no receipt = `unverified`, **never a fabricated pass** |

---

## Before → After — 3 real cases (live receipts, captured 2026-12-22 HST / 2026-12-23 UTC)

Every number below comes from an actual HTTP call to `https://web-seo-a11y-mcp.onrender.com/mcp`
(stored in `examples/`, server `service_version 1.0.0`).

| Demo | Page | Gate result (before) | Result (after) |
| --- | --- | --- | --- |
| **01** `demo_01_example_com_head_en.json` | `https://example.com/` | **needs_fix 60/100** (SEO 20/40 · Social 0/20 · A11y 25/25 · Links 15/15) — 10 issues (8 medium, 2 low): `title_length` (14 chars), `description_missing`, `h1_count` (0), `og_title_missing`, `og_description_missing`, `og_url_missing`, `og_image_missing`, `twitter_card_missing`, `canonical_missing`, `jsonld_missing` | Copy-paste `<head>` + `<h1>`: title **43 chars**, description **138 chars**, OG/Twitter, canonical, JSON-LD · body pair `#333333` on `#f0f0f2` = **11.1:1 (AAA)** via `check_color_contrast` · 2 calls |
| **02** `demo_02_ogpme_broken_links_en.json` | `https://ogp.me/` | **block** — `needs_fix` 75/100 (SEO 25/40 · Social 16/20 · A11y 25/25 · Links 9/15) — 7 issues (1 high, 4 medium, 2 low): **`broken_links` high — 8/20 links return 404** (7 namespace URIs + `en.wikipedia.org/wiki/CURIE`), `title_length` (23), `lang_missing`, `viewport_missing`, `twitter_card_missing`, `canonical_missing`, `jsonld_missing` | 7 namespace links → in-page anchors (`#type_music` …), CURIE → `en.wikipedia.org/wiki/QName` (HTTP 200) · `<html lang="en">` · title/description/viewport/twitter:card/JSON-LD · 1 call |
| **03** `demo_03_hn_a11y_contrast_en.json` | `https://news.ycombinator.com/` | **needs_fix 36/100** (A11y 11/25) — 13 issues (shown 12: 11 medium, 1 low): `img_missing_alt` 2/2 (`y18.svg`, `s.gif`), `input_missing_label` 1/1, `empty_link_or_button_text` 31/197, plus meta gaps · `computed_css_contrast` **unverified** → `check_color_contrast` on the real news.css pair `#828282` on `#f6f6ef` = **3.54:1 (fails AA, `AA_large_only`)** | `alt` + `<label>` + `aria-label` patch · CSS `#828282 → #707070` → **4.56:1 (passes AA)** via `check_color_contrast` · 3 calls |

### Demo 01 — Before → After (representative)

**Before — gate `needs_fix` (audit 60/100; 10 issues):**

> `<title>` is 14 chars (ideal 30–60): "Example Domain" · No `<meta name="description">` · Found 0
> `<h1>` · No `og:title` / `og:description` / `og:url` / `og:image` · No `twitter:card` · No canonical ·
> No `<script type="application/ld+json">`

**After — copy-paste fix (verified pieces):**

```html
<title>Example Domain — Documentation Example Page</title>            <!-- 43 chars -->
<meta name="description" content="Example Domain is a reserved web page used in documentation examples. No signup, no service, no tracking — safe to link in docs and tests.">  <!-- 138 chars -->
<link rel="canonical" href="https://example.com/">
<meta property="og:title" content="Example Domain — Documentation Example Page">
<meta property="og:description" content="A reserved web page used in documentation examples. No signup, no service, no tracking.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://example.com/">
<meta property="og:image" content="https://example.com/og-image.png">   <!-- 1200×630, absolute https -->
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{"@context": "https://schema.org", "@type": "WebSite", "name": "Example Domain", "url": "https://example.com/"}</script>
<h1>Example Domain</h1>
<!-- body { color: #333333; background-color: #f0f0f2; } → 11.1:1 (AAA) -->
```

**One-line QA receipt:**

```
QA: ship-check ✎ needs_fix → fix ready · audit_web_page 60/100 (needs_fix) · issues 10 (0 high, 8 medium, 2 low) · links n/a (0 checked) · contrast #333333 on #f0f0f2 = 11.1:1 (AA pass) · 2 calls · web-seo-a11y-mcp 1.0.0 · 2026-12-23 UTC
```

### Demo 03 — the honest `unverified` path

`audit_web_page` never fetches external stylesheets: news.css is not loaded, so `computed_css_contrast`
is returned as **unverified**. ship-check does not pretend the page passed contrast — it follows up
with `check_color_contrast` on the exact pair from the stylesheet and reports the real ratio:

```
#828282 on #f6f6ef → 3.54:1 → fails AA normal text (AA_large_only)
adjustment_hint → "Darken foreground from #828282 to #707070 to reach AA (4.5:1) — new ratio 4.56:1."
#707070 on #f6f6ef → 4.56:1 → passes AA
```

Live spot-check of the honest limit: `https://www.w3.org/WAI/` returns **score 100/100, 0 issues, but
verdict `unverified`** (zero literal contrast pairs in static HTML) — ship-check reports it as
`UNVERIFIED`, never `PASS`.

### What the skill enforces

1. **4-step Pre-ship Gate** — ① classify risk (meta · social · a11y/contrast · links · render) → ②
   call the real `web-seo-a11y-mcp` tools (`audit_web_page`, `check_color_contrast`) → ③ strict verdict
   (`pass` / `block` / `needs_fix` / `unverified`) → ④ output the verdict + copy-paste fixes +
   one-line QA receipt.
2. **Strict pass rule** — `pass` only when `audit_web_page.verdict == "pass"` (no high/medium issue,
   score ≥ 70, links checked, a literal contrast pair verified). One medium issue is `needs_fix`
   even at score 93.
3. **Block on high severity** — `robots_noindex`, `title_missing`, `broken_links`,
   `og_image_unreachable`, contrast `< 3.0:1`, or a fetch error receipt (`http_error`, `timeout`,
   `blocked_private_ip`, …) → **BLOCK**.
4. **Never fabricates a pass** — 100/100 with `verdict: "unverified"` is reported as `UNVERIFIED`
   with the exact unverified items; cold start (~50 s), free-quota exhaustion (3/day UTC), HTTP 429,
   5xx or timeout → `unverified` + 8-point manual checklist.
5. **Copy-paste fixes, not vague advice** — real `title`/`description` lengths, absolute
   `og:image`, `lang`, `alt`, `aria-label`, and a **WCAG-verified hex color** from
   `check_color_contrast`'s `adjustment_hint`.
6. **Escalate, don't guess** — `noindex`, broken links, unreachable `og:image`, contrast below 3:1,
   or two failed fix rounds go to a human with the evidence.

---

## 1-minute install

### Step 1 — Add the `web-seo-a11y` MCP server

**Claude Code** (CLI):

```bash
claude mcp add --transport http web-seo-a11y https://web-seo-a11y-mcp.onrender.com/mcp
```

or project `.mcp.json` (Claude Code requires `"type": "http"` for remote servers):

```json
{
  "mcpServers": {
    "web-seo-a11y": {
      "type": "http",
      "url": "https://web-seo-a11y-mcp.onrender.com/mcp"
    }
  }
}
```

**Cursor** — `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global; a bare `url`, no `type`):

```json
{
  "mcpServers": {
    "web-seo-a11y": {
      "url": "https://web-seo-a11y-mcp.onrender.com/mcp"
    }
  }
}
```

**Codex** — `~/.codex/config.toml` (or `.codex/config.toml` in a trusted project):

```toml
[mcp_servers.web-seo-a11y]
url = "https://web-seo-a11y-mcp.onrender.com/mcp"
```

or: `codex mcp add web-seo-a11y --url https://web-seo-a11y-mcp.onrender.com/mcp`

**Generic MCP agent** (any client that speaks Streamable HTTP, `mcpServers` wrapper):

```json
{
  "mcpServers": {
    "web-seo-a11y": {
      "type": "http",
      "url": "https://web-seo-a11y-mcp.onrender.com/mcp"
    }
  }
}
```

No API key or auth is required. Also listed on MCPize: `https://mcpize.com/mcp/webseoa11y`.
The server is stateless JSON-RPC 2.0 at `POST /mcp` (`initialize`, `tools/list`, `tools/call`).
First call after idle may take up to ~50 s (Render Free cold start) — allow a 90 s timeout.

### Step 2 — Install the skill folder

Copy this folder so its path is `<skills-dir>/ship-check/SKILL.md`:

| Agent | Personal | Project |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/ship-check/` | `.claude/skills/ship-check/` |
| Cursor | `~/.cursor/skills/ship-check/` or `~/.agents/skills/ship-check/` | `.cursor/skills/ship-check/` or `.agents/skills/ship-check/` |
| Codex | `~/.agents/skills/ship-check/` (or `~/.codex/skills/`) | `.agents/skills/ship-check/` |
| Generic Agent Skills host | whatever directory loads `SKILL.md` skills | same |

```bash
# example: Claude Code, personal
mkdir -p ~/.claude/skills/ship-check && cp SKILL.md ~/.claude/skills/ship-check/
```

The skill's `description` carries EN + KO trigger phrases ("is my SEO meta ok?", "check Open Graph
tags", "find broken links", "배포 전에 확인해줘", "SEO 점검해줘", "깨진 링크 확인해줘", "접근성
검사해줘", "색 대비 ok야?" …), so it activates automatically right before a page ships.

### Step 3 — Verify

```bash
curl -s https://web-seo-a11y-mcp.onrender.com/health   # {"status":"ok","service":"web-seo-a11y-mcp",...}
python3 verify_public_repo.py                          # run from the repo root: frontmatter · JSON · URL allow-list · leak 0
```

---

## Pricing & call budget

| | Calls | Price |
| --- | --- | --- |
| Free taste | 3 page audits per account per UTC day | $0 |
| Single page audit | 1 `audit_web_page` call (up to 20 links + og:image) | $0.02 |
| 5-page batch | 5 `audit_web_page` calls (call once per URL) | $0.08 |
| Contrast utility | `check_color_contrast` | free |

A typical pre-ship gate uses 1–3 calls: one `audit_web_page` + one or two `check_color_contrast`
(free). ship-check tells the user before spending past the free quota.

---

## What's in the box

```
skills/ship-check/
├── SKILL.md                                # Agent Skill: 4-step Pre-ship Gate, verdict rules, output format, fallbacks
├── README.md                               # this file (EN + 한국어 요약)
└── examples/
    ├── demo_01_example_com_head_en.json    # live Before→After: example.com missing meta/OG/JSON-LD → head fix (EN)
    ├── demo_02_ogpme_broken_links_en.json  # live Before→After: ogp.me 8/20 broken links → BLOCK → link + head fixes
    └── demo_03_hn_a11y_contrast_en.json    # live Before→After: news.ycombinator.com a11y + contrast 3.54:1 → 4.56:1
```

The receipts in `examples/` were captured live from `https://web-seo-a11y-mcp.onrender.com/mcp`
on 2026-12-23 UTC (server `service_version 1.0.0`). They only audit public URLs.

---

## Honest limits

- **Zero-browser**: JavaScript is not executed and external stylesheets are not fetched — the
  receipt always lists `js_rendered_dom`, `external_stylesheets`, `computed_css_contrast` as
  `unverified`. Follow up with `check_color_contrast` on real pairs or a browser audit.
- The score is a transparent rubric (SEO 40 · Social 20 · A11y 25 · Links 15), not a ranking
  guarantee — search engines and browsers decide final rendering/ranking.
- Link checks cover up to 20 unique links per page (HEAD→GET fallback, 5 s timeout, 20 s budget);
  a transient 5xx can appear as broken — re-run before reporting.
- `check_color_contrast` needs literal colors and an opaque background; `var(...)`, gradients and
  translucent backgrounds are not resolved.
- The skill produces a verdict and a patch. The user deploys.

---

## 한국어 요약

**ship-check**는 사이트·랜딩페이지·블로그·문서를 **공개·배포하기 직전에 자동으로 멈추고**
`web-seo-a11y-mcp` MCP로 실제 공개 URL을 검사한 뒤, **복붙 가능한 HTML/CSS 수정안**과
**1줄 검수 영수증**을 내놓는 에이전트 스킬입니다. 실제 MCP 영수증 없이는 절대 "통과"라고
말하지 않습니다.

- **검수 항목:** SEO 메타(타이틀 30–60자·설명 70–160자·canonical·lang·viewport·robots noindex·
  h1·헤딩 단계·JSON-LD) · Open Graph/Twitter 카드(+`og:image` HTTP 200 확인) · HTML 접근성
  (img alt·폼 라벨·빈 링크/버튼 텍스트) · 리터럴 WCAG 2.1 색 대비 · 깨진 링크 최대 20개(정확한
  HTTP 상태 코드).
- **실서버:** `https://web-seo-a11y-mcp.onrender.com/mcp` (Streamable HTTP, 인증 없음) ·
  MCPize `https://mcpize.com/mcp/webseoa11y` · 공식 Registry `io.github.imloveleejoy-code/web-seo-a11y`.
- **요금:** 하루 페이지 감사 **3회 무료(UTC)**, 이후 **$0.02/페이지** 또는 5페이지 배치 **$0.08**.
  `check_color_contrast`는 무료 유틸리티. 무료 한도를 넘기기 전에 사용자에게 먼저 알리고 동의를 구합니다.
- **정직한 `unverified`:** JS 렌더링 DOM · 외부 스타일시트 · 계산된 CSS 대비(`computed_css_contrast`)는
  항상 `unverified`로 표기합니다. 100/100점이라도 verdict가 `unverified`면 절대 `pass`라고 하지 않고
  수동 체크리스트를 제시합니다. 외부 CSS의 색 쌍은 `check_color_contrast`로 직접 실측합니다
  (예: `#828282` on `#f6f6ef` = 3.54:1 → `#707070` = 4.56:1 AA 통과).
- **실패 시:** 콜드 스타트(~50초)·무료 한도 소진·429·네트워크 오류에는 `unverified` + 8항목 수동
  체크리스트. **지어낸 pass 금지.**
- **설치 3단계:**
  1. MCP 등록 — Claude Code: `claude mcp add --transport http web-seo-a11y https://web-seo-a11y-mcp.onrender.com/mcp`
     (Cursor는 `.cursor/mcp.json`에 `"url"`, Codex는 `~/.codex/config.toml`의 `[mcp_servers.web-seo-a11y]`)
  2. `ship-check/` 폴더를 스킬 폴더로 복사 — Claude Code `.claude/skills/ship-check/`,
     Cursor `.cursor/skills/ship-check/`, Codex `~/.agents/skills/ship-check/`
  3. 확인 — `curl -s https://web-seo-a11y-mcp.onrender.com/health`, `python3 verify_public_repo.py` (저장소 루트에서 실행)
- **실제 데모 3종:** ① `example.com` — 메타·OG·JSON-LD·h1 누락 `needs_fix` 60점 → 복붙용 `<head>`
  수정안 + 대비 11.1:1 ② `ogp.me` — 깨진 링크 8/20 (404) `block` 75점 → 인페이지 앵커·QName
  링크로 수정 ③ `news.ycombinator.com` — alt·라벨·링크 텍스트 누락 + 외부 CSS 대비 3.54:1 →
  `#707070`로 4.56:1 AA 통과.
