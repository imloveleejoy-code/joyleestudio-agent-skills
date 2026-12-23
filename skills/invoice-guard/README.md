# invoice-guard 🧾 — the pre-pay gate for invoices, receipts, quotes & vendor payment requests

A portable **Agent Skill** (`SKILL.md`) that sits on top of the **Invoice & Receipt QA MCP** server
(`invoice-receipt-qa`). Before any invoice, receipt, quote or vendor e-mail is approved, paid, entered
or filed, invoice-guard **stops, runs deterministic QA over MCP, blocks risky documents, fixes the
numbers, and hands back a decision + a one-line QA receipt.**

- **MCP endpoint:** `https://invoice-receipt-qa-mcp.onrender.com/mcp` (Streamable HTTP, no auth)
- **Health:** `https://invoice-receipt-qa-mcp.onrender.com/health`
- **Official Registry ID:** `io.github.imloveleejoy-code/invoice-receipt-qa` (v1.0.0)
- **Pricing:** 3 free calls/day (UTC) per account → then **$0.02** per call or **$0.08** per 5-call QA bundle
- **Languages:** English & Korean (EN/KO trigger phrases in the skill description)
- **This folder is self-contained:** `SKILL.md` + live receipts in `examples/` (repo-wide checks: `verify_public_repo.py` at the repository root)

---

## Why not just a prompt?

A "check this invoice" prompt is the same model that read the numbers doing the arithmetic in its
head — it can slip on `2 × 19.99`, miss a repeated charge, and trust a look-alike sender domain.
invoice-guard separates **judgment** (the agent) from **inspection** (deterministic MCP rules):

| | Prompt-only "check this invoice" | **invoice-guard + `invoice-receipt-qa` MCP** |
| --- | --- | --- |
| Arithmetic | binary floating point, silent rounding slips | **Decimal-exact**, quantized to the currency's minor unit (32 ISO 4217 codes; KRW/JPY 0 decimals) with a one-line fix per discrepancy |
| Duplicate charges | easy to miss across rows | exact / same-reference / near-date / low-confidence pairs, clusters, **refundable savings** in currency |
| Phishing / fraud | vibes | `IR-FRAUD-*` rules, 0–100 risk score, per-signal evidence: bank-account change, urgency/threat, secrecy, look-alike/free-mail domain, Reply-To mismatch, risky links … |
| Locale dates & money | guesses `03/04/2026` | **never guesses** — returns both readings as candidates; parses `1.234,56 €`, `₩12,500`, `2026년 3월 4일` |
| Margin / quote | rough guess | waste-adjusted cost, card/platform/delivery fees, net profit, breakeven price, target price, **discount floor** |
| Fail-closed switch | none | `strict: true` turns risky/unverified outcomes into an `isError: true` receipt your payment workflow can halt on |
| Repeatable? | varies by run and phrasing | same input → same receipt (verdict, score, rule ids) |
| Proof | "looks fine to me" | machine-readable receipt + one-line QA receipt; no receipt = `unverified`, **never a fabricated pass** |

---

## Before → After — 3 real cases (live receipts, captured 2026-12-22 HST / 2026-12-23 UTC)

Every number below comes from an actual HTTP call to `https://invoice-receipt-qa-mcp.onrender.com/mcp`
(stored in `examples/`, server `service_version 1.0.0`, `engine_version 1.0.0`).

| Demo | Document risk | Gate result (before) | Result (after) |
| --- | --- | --- | --- |
| **01** `demo_01_math_error_fix_en.json` | English invoice: 2 × 19.99 written as **40.00**; subtotal 40.00; tax 8% 3.20; total 43.20 | `audit_invoice_math` **needs_fix 25/100** — `line_total_mismatch` (stated 40.00, expected **39.98**), `subtotal_mismatch`, `total_mismatch` (expected **43.18**). Fraud **low_risk 0/100** (0 signals), duplicates **clean 0/100** | Fix line total → 39.98, subtotal → 39.98, total → 43.18 → re-audit **pass 100/100** (4/4 checks) · 4 calls |
| **02** `demo_02_phishing_dup_strict_en.json` | "URGENT… our bank account has changed… wire immediately… do not call" from `acme-invoice.net` (expected `acmeprinting.com`, Reply-To `acme-payments.com`) + duplicate charges + ambiguous date `03/04/2026` | `screen_invoice_fraud` **high_risk 90/100** — 6 signals (`bank_account_change`, `threat_language`, `secrecy_bypass`, `reply_to_mismatch`, `domain_mismatch`, `urgency_language`). `strict: true` → **`isError` `fraud_risk_blocked_in_strict_mode`**. `detect_duplicate_charges` **duplicates_found 100/100** — 2 clusters, **$16.50** recoverable. Low-confidence duplicates + `strict: true` → **`unverified_duplicate_blocked_in_strict_mode`**. Normalize **unverified 67/100** — `03/04/2026` ambiguous | **HOLD** — do not pay; reason list + human next steps (call vendor on a number already on file, dispute duplicates, confirm date order) · 0 rewrites · 5 calls (one bundle) |
| **03** `demo_03_clean_pass_ko.json` | Clean Korean sales quote (KRW): A5 노트북 100 × ₩15,000 = ₩1,500,000; VAT 10% ₩150,000; total ₩1,650,000; unit cost ₩4,000 | `normalize_financial_fields` **ok 100/100** (2026년 3월 4일 → `2026-03-04`, ₩15,000 → `15000`) · `audit_invoice_math` **pass 100/100** · `calc_margin_breakeven` **healthy 100/100** (net ₩5,189 · **34.59%** vs target 25% · breakeven ₩8,966) | No rewrite needed → **pass** · 3 calls (fits the free 3/day) |

### Demo 01 — Before → After (representative)

**Before — gate `needs_fix` (audit 25/100; 3 high findings):**

> Line 1 'Notebook (A5)' total is 40.00 but 2 x 19.99 = 39.98 (off by 0.02).
> Subtotal is 40.00 but the line totals add up to 39.98 (off by 0.02).
> Total is 43.20 but subtotal - discount + tax + shipping + tip = 43.18 (off by 0.02).

**Fix (from `fix_summary`):** `line_items[0].line_total → 39.98; subtotal → 39.98; total → 43.18`

**After — re-audited `audit_invoice_math` pass 100/100 (4/4 checks):**

> 39.98 - 0.00 + 3.20 + 0.00 + 0.00 = 43.18 · checks 4/4 passed · tax 8% of 39.98 = 3.20 ✓

**One-line QA receipt:**

```
QA: invoice-guard ✎ needs_fix → fixed (rev 1) · audit_invoice_math 100/100 (pass) · duplicates clean (0/100) · fraud low_risk (0/100) · normalize n/a · margin n/a · 4 calls · invoice-receipt-qa 1.0.0 · 2026-12-23 UTC
```

### Demo 02 — HOLD with `strict` blocks (representative)

```
⛔ invoice-guard: HOLD — do not pay (human verification required)
Reason: fraud high_risk 90/100 (6 signals: bank_account_change, threat_language, secrecy_bypass,
reply_to_mismatch, domain_mismatch, urgency_language) · strict block: fraud_risk_blocked_in_strict_mode ·
duplicates_found: 2 clusters, $16.50 recoverable · date 03/04/2026 ambiguous (not guessed)
Do: call the vendor on a number already on file · do not reply to the Reply-To · dispute the duplicate charges
QA: invoice-guard ⛔ hold · audit_invoice_math n/a · duplicates duplicates_found (100/100) · fraud high_risk (90/100) · normalize unverified (67/100) · margin n/a · 5 calls · invoice-receipt-qa 1.0.0 · 2026-12-23 UTC
```

### What the skill enforces

1. **4-step Pre-pay Gate** — ① classify risk (math · duplicates · fraud · locale · margin) → ② call
   the real `invoice-receipt-qa` tools (`audit_invoice_math`, `detect_duplicate_charges`,
   `screen_invoice_fraud`, `normalize_financial_fields`, `calc_margin_breakeven`) → ③ strict verdict
   (`pass` / `needs_fix` / `hold` / `unverified`) → ④ output the decision + one-line QA receipt.
2. **Strict pass rule** — `pass` only when the math audit is `pass` (every stated value matches within
   one minor unit), fraud is `low_risk`, duplicates are `clean`, normalization is `ok`, and a quote's
   margin is not below the floor. One discrepancy is `needs_fix` even at score 75.
3. **Fail-closed `strict`** — `strict: true` mints an `isError: true` block receipt
   (`fraud_risk_blocked_in_strict_mode`, `unverified_duplicate_blocked_in_strict_mode`,
   `unverified_blocked_in_strict_mode`, `unverified_fields_blocked_in_strict_mode`,
   `margin_floor_blocked_in_strict_mode`) so a payment workflow can halt.
4. **Never fabricates a pass** — cold start (~50 s on Render free), free-quota exhaustion
   (3/day UTC), HTTP 429, 5xx or timeout → the document is labeled **`unverified`** with an 8-point
   manual checklist; the user is told to re-run `audit_invoice_math` before paying.
5. **Never guesses or leaks** — ambiguous dates come back with both readings; raw bank account,
   card, phone or personal e-mail values are never echoed (masked only; the receipt keeps just the
   first 200 chars of the fraud text).
6. **Escalate, don't guess** — bank-detail changes, overpayment refunds, crypto/gift-card requests,
   duplicate clusters, or two failed rewrites go to a human with the reasons and next steps.

---

## 1-minute install

### Step 1 — Add the `invoice-receipt-qa` MCP server

**Claude Code** (CLI):

```bash
claude mcp add --transport http invoice-receipt-qa https://invoice-receipt-qa-mcp.onrender.com/mcp
```

or project `.mcp.json` (Claude Code requires `"type": "http"` for remote servers):

```json
{
  "mcpServers": {
    "invoice-receipt-qa": {
      "type": "http",
      "url": "https://invoice-receipt-qa-mcp.onrender.com/mcp"
    }
  }
}
```

**Cursor** — `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global; a bare `url`, no `type`):

```json
{
  "mcpServers": {
    "invoice-receipt-qa": {
      "url": "https://invoice-receipt-qa-mcp.onrender.com/mcp"
    }
  }
}
```

**Codex** — `~/.codex/config.toml` (or `.codex/config.toml` in a trusted project):

```toml
[mcp_servers.invoice-receipt-qa]
url = "https://invoice-receipt-qa-mcp.onrender.com/mcp"
```

or: `codex mcp add invoice-receipt-qa --url https://invoice-receipt-qa-mcp.onrender.com/mcp`

**Generic MCP agent** (any client that speaks Streamable HTTP, `mcpServers` wrapper):

```json
{
  "mcpServers": {
    "invoice-receipt-qa": {
      "type": "http",
      "url": "https://invoice-receipt-qa-mcp.onrender.com/mcp"
    }
  }
}
```

No API key or auth is required. The server is stateless JSON-RPC 2.0 at `POST /mcp`
(`initialize`, `tools/list`, `tools/call`). First call after idle may take up to ~50 s
(Render Free cold start) — allow a 90 s timeout in the client.

### Step 2 — Install the skill folder

Copy this folder so its path is `<skills-dir>/invoice-guard/SKILL.md`:

| Agent | Personal | Project |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/invoice-guard/` | `.claude/skills/invoice-guard/` |
| Cursor | `~/.cursor/skills/invoice-guard/` or `~/.agents/skills/invoice-guard/` | `.cursor/skills/invoice-guard/` or `.agents/skills/invoice-guard/` |
| Codex | `~/.agents/skills/invoice-guard/` (or `~/.codex/skills/`) | `.agents/skills/invoice-guard/` |
| Generic Agent Skills host | whatever directory loads `SKILL.md` skills | same |

```bash
# example: Claude Code, personal
mkdir -p ~/.claude/skills/invoice-guard && cp SKILL.md ~/.claude/skills/invoice-guard/
```

The skill's `description` carries EN + KO trigger phrases ("does this invoice add up?", "is this
vendor email legit?", "이 인보이스 검산해줘", "입금 전에 확인해줘", "중복 청구 확인해줘",
"이 이메일 사기인가?" …), so it activates automatically right before a document is paid or quoted.

### Step 3 — Verify

```bash
curl -s https://invoice-receipt-qa-mcp.onrender.com/health   # {"status":"ok","service":"invoice-receipt-qa",...}
python3 verify_public_repo.py                                # run from the repo root: frontmatter · JSON · URL allow-list · PII leak 0
```

---

## Pricing & call budget

| | Calls | Price |
| --- | --- | --- |
| Free taste | 3 per account per UTC day | $0 |
| Single call | 1 QA tool call | $0.02 |
| QA bundle | up to 5 calls (math + duplicates + fraud + normalize + margin for one document) | $0.08 |

A typical invoice uses 3–4 calls (`screen_invoice_fraud` + `detect_duplicate_charges` +
`audit_invoice_math` + re-audit); a quote uses 3 (`normalize_financial_fields` +
`audit_invoice_math` + `calc_margin_breakeven`) — one bundle at most. invoice-guard tells the user
before spending past the free quota.

---

## What's in the box

```
skills/invoice-guard/
├── SKILL.md                              # Agent Skill: 4-step Pre-pay Gate, verdict rules, output format, fallbacks
├── README.md                             # this file (EN + 한국어 요약)
└── examples/
    ├── demo_01_math_error_fix_en.json    # live Before→After: 2 × 19.99 = 40.00 error → fix → pass (EN)
    ├── demo_02_phishing_dup_strict_en.json  # live Before→After: phishing + duplicates → strict blocks → HOLD (EN)
    └── demo_03_clean_pass_ko.json        # live pass: clean Korean quote (KRW), 3 calls, 0 rewrites
```

The receipts in `examples/` were captured live from `https://invoice-receipt-qa-mcp.onrender.com/mcp`
on 2026-12-23 UTC (server `service_version 1.0.0`). All company names, emails and documents in the
demos are synthetic.

---

## Honest limits

- `invoice-receipt-qa` is deterministic **rule-based** QA: not legal or tax advice.
  `screen_invoice_fraud` is a red-flag screen — a `low_risk` verdict does **not** prove a message is
  legitimate.
- `audit_invoice_math` checks the numbers you pass in; a transcription error only reflects your
  transcription. Show the transcription you audited.
- Ambiguous numeric dates are never guessed; supply `date_order` only when the context confirms it.
- The receipt echoes only the first 200 characters of the fraud text (`input.text_preview`) — keep
  confidential identifiers out of that preview.
- The skill produces a decision and a fix. The user (or the payment workflow) presses Pay.

---

## 한국어 요약

**invoice-guard**는 송장·영수증·견적서·입금 요청 메일을 **승인·결제·입력하기 직전에 자동으로
멈추고** `invoice-receipt-qa` MCP로 결정론적 검수를 돌린 뒤, 고친 숫자와 보류 사유, 그리고
**1줄 검수 영수증**을 내놓는 에이전트 스킬입니다. 실제 MCP 영수증 없이는 절대 "통과"라고
말하지 않습니다.

- **검수 항목:** Decimal 정밀 검산(라인·소계·할인·세금·배송·팁·총액) · 중복 청구(정확/같은 참조/근접
  날짜/저신뢰) · 피싱·사기 위험 점수(계좌 변경, 급박·협박, 비밀 요구, 유사 도메인, Reply-To 불일치) ·
  로케일 정규화(애매한 날짜는 절대 추측하지 않음) · 마진·손익분기·할인 하한.
- **실서버:** `https://invoice-receipt-qa-mcp.onrender.com/mcp` (Streamable HTTP, 인증 없음) ·
  공식 Registry `io.github.imloveleejoy-code/invoice-receipt-qa`.
- **요금:** 계정당 하루 **3회 무료(UTC)**, 이후 **$0.02/회** 또는 5회 번들 **$0.08**.
  무료 한도를 넘기기 전에 사용자에게 먼저 알리고 동의를 구합니다.
- **strict 차단:** `strict: true`를 주면 위험·미검증 결과가 `isError: true` 영수증으로 돌아옵니다
  (`fraud_risk_blocked_in_strict_mode`, `unverified_duplicate_blocked_in_strict_mode`,
  `unverified_blocked_in_strict_mode`, `unverified_fields_blocked_in_strict_mode`,
  `margin_floor_blocked_in_strict_mode`). 결제 워크플로가 이 영수증에서 멈출 수 있습니다.
- **실패 시:** 콜드 스타트(~50초)·무료 한도 소진·429·네트워크 오류에는 `unverified`로 표시하고
  8항목 수동 체크리스트를 제시합니다. **지어낸 pass 금지.**
- **설치 3단계:**
  1. MCP 등록 — Claude Code: `claude mcp add --transport http invoice-receipt-qa https://invoice-receipt-qa-mcp.onrender.com/mcp`
     (Cursor는 `.cursor/mcp.json`에 `"url"`, Codex는 `~/.codex/config.toml`의 `[mcp_servers.invoice-receipt-qa]`)
  2. `invoice-guard/` 폴더를 스킬 폴더로 복사 — Claude Code `.claude/skills/invoice-guard/`,
     Cursor `.cursor/skills/invoice-guard/`, Codex `~/.agents/skills/invoice-guard/`
  3. 확인 — `curl -s https://invoice-receipt-qa-mcp.onrender.com/health`, `python3 verify_public_repo.py` (저장소 루트에서 실행)
- **실제 데모 3종:** ① 영어 송장 — `2 × 19.99`를 `40.00`으로 적은 검산 오류 → `needs_fix` 25점 →
  `39.98 / 43.18`로 고쳐 `pass` 100점 ② 영어 피싱 메일+중복 청구 — `high_risk` 90점, strict 차단,
  `duplicates_found` $16.50, 애매한 날짜 → `HOLD` ③ 한국어 판매 견적서(KRW) — 정규화 100·검산 100·
  마진 healthy 100 → 수정 없이 `pass` (3콜 = 무료 3회 안에 끝).
