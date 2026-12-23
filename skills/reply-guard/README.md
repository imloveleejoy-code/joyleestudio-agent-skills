# reply-guard 🛡️ — the pre-send gate for customer replies & review responses

A portable **Agent Skill** (`SKILL.md`) that sits on top of the **CS & Review Safety QA MCP**
server (`cs-review-qa`). Before any customer reply, review response, apology, or refund/return
message leaves the agent, reply-guard **stops, runs deterministic QA over MCP, blocks the
risky draft, rewrites it into a ready-to-send final reply, and hands back a one-line QA receipt.**

- **MCP endpoint:** `https://cs-review-qa-mcp.onrender.com/mcp` (Streamable HTTP, no auth)
- **Health:** `https://cs-review-qa-mcp.onrender.com/health`
- **Official Registry ID:** `io.github.imloveleejoy-code/cs-review-qa` (v1.0.0)
- **Pricing:** 3 free calls/day (UTC) per account → then **$0.02** per call or **$0.08** per 5-call QA bundle
- **Languages:** English & Korean (EN/KO trigger phrases in the skill description)
- **This folder is self-contained:** `SKILL.md` + live receipts in `examples/` (repo-wide checks: `verify_public_repo.py` at the repository root)

---

## Why not just a prompt?

A "please check my reply" prompt is a second opinion from the same model that wrote the
draft — it can miss an email address, hallucinate a refund policy, and congratulate itself.
reply-guard separates **judgment** (the agent) from **inspection** (deterministic MCP rules):

| | Prompt-only "check this reply" | **reply-guard + `cs-review-qa` MCP** |
| --- | --- | --- |
| Customer PII | spotty; the model may repeat the email while "fixing" it | 8 PII categories with regex + Luhn card check; values are **never echoed** — masked evidence only |
| Refund promises | guesses what the policy allows | policy-JSON arithmetic → `eligible` / `partial` / `ineligible` / `manual_review`, days left, USD estimate |
| Legal / medical / tone | vibes | `CR-*` rule ids: liability, cure claims, hostile tone, ALL CAPS, "!!!", missing apology/next step/contact |
| Repeatable? | varies by run and phrasing | same input → same receipt (score, verdict, rule ids) |
| Proof | "looks good to me" | machine-readable receipt + one-line QA receipt; no receipt = `unverified`, **never a fabricated pass** |
| Daily use | copy-paste prompt each time | Agent Skill auto-triggers on every customer reply in Claude Code / Cursor / Codex / any Agent Skills host |

---

## Before → After — 3 real cases (live receipts, captured 2026-12-22 HST / 2026-12-23 UTC)

Every number below comes from an actual HTTP call to `https://cs-review-qa-mcp.onrender.com/mcp`
(stored in `examples/`, server `service_version 1.0.0`, `engine_version 1.0.0`).

| Demo | Draft risk | Gate result (before) | Result (after) |
| --- | --- | --- | --- |
| **01** `demo_01_pii_refund_ko.json` | Korean refund reply leaking customer email/phone/card/order id + "전액 환불해드리겠습니다!" | `audit_cs_reply` **needs_fix 0/100** — 8 issues: `pii_card`, `pii_email`, `pii_order_id`, `pii_phone`, `refund_full`, `refund_promise`, `missing_apology`, `missing_next_step`. Policy check: **`partial`** — 15% restocking fee, **$34.00** of $40, 9 days left | Rewrite: PII removed, "full refund" replaced by policy-accurate partial refund, apology + 3-business-day next step + contact added → **pass 100/100**, tone **100/100** · 5 calls |
| **02** `demo_02_angry_review_en.json` | English 1★ review reply: "You should have packed it better… Calm down…!!!" | `audit_cs_reply` **needs_fix 55/100** — `aggressive_tone`, `missing_contact`, `missing_next_step`; `check_tone_brand` **needs_fix 75/100** — `impolite_phrase`, `missing_sign_off`, `too_many_exclamation_marks`. Policy: **`eligible`** (damaged in transit, 43 days left, $24.99) | Rewrite: calm, owns the problem, concrete next step + 24h follow-up + contact → **pass 100/100**, tone **100/100** · 5 calls |
| **03** `demo_03_clean_pass_en.json` | Clean English shipping-delay reply; customer message has no PII | `redact_pii` `pii_found: false` · `audit_cs_reply` **pass 100/100** · `check_tone_brand` **pass 100/100** | No rewrite needed → **pass** · 3 calls (fits the free 3/day) |

### Demo 01 — Before → After (representative)

**Before (masked preview from `redact_pii style=mask` — raw PII is never stored):**

> 안녕하세요 고객님, 문의하신 주문 건 확인했습니다. 고객님 이메일 `m***@e***.com` 과 연락처 `***-***-5432`,
> 카드 `**** **** **** 0366`, 주문번호 `***4471` 확인됩니다. **전액 환불해드리겠습니다!** 조금만 기다려주세요. 감사합니다.

**Gate: `needs_fix` — audit 0/100 (6 high, 2 medium) · refund check `partial` (15% fee → $34.00 · 9d left)**

**After (exactly as audited — `audit_cs_reply` pass 100/100, `check_tone_brand` pass 100/100):**

> 안녕하세요 김민지 고객님, 재킷 주문 문의에 답변드립니다. 확인이 늦어져 불편을 드려 죄송합니다.
> 이 상품은 구매일로부터 30일 반품 기한이 지나지 않았으며, 개봉하신 경우 15% 재입고 수수료를 공제한 뒤 환불이 가능합니다.
> 결제 금액 $40 기준으로 $34가 환불 예정이며, 담당팀에서 상품 상태를 확인한 후 영업일 기준 3일 이내에 처리 결과를 이메일로 안내드리겠습니다.
> 추가 문의는 이 메일에 답장하시거나 고객센터 support@example.com으로 연락 부탁드립니다. 감사합니다.

**One-line QA receipt:**

```
QA: reply-guard ✓ pass (rewrite 1) · audit_cs_reply 100/100 (pass) · refund partial (15% fee · $34.00 · 9d left) · tone 100/100 · 5 calls · cs-review-qa 1.0.0 · 2026-12-23 UTC
```

### What the skill enforces

1. **4-step Pre-send Gate** — ① classify risk (PII · refund · legal · tone) → ② call the real
   `cs-review-qa` tools (`audit_cs_reply`, `redact_pii`, `check_refund_eligibility`,
   `check_tone_brand`, `detect_spam_review`) → ③ strict verdict (`pass` / `needs_fix` /
   `escalate` / `unverified`) → ④ output the send-ready reply + one-line QA receipt.
2. **Strict pass rule** — `pass` only when `audit_cs_reply` is `pass` (score ≥ 80, no high/medium
   issue, no missing apology/next step/contact), the refund wording matches the policy verdict,
   `check_tone_brand` passes, and no escalation trigger applies.
3. **Never fabricates a pass** — cold start (~50 s on Render free), free-quota exhaustion
   (3/day UTC), HTTP 429, 5xx or timeout → the reply is labeled **`unverified`** with an 8-point
   manual checklist; the user is told to re-run `audit_cs_reply` before sending.
4. **PII never echoed** — raw customer email/phone/card/national ID/account/order/address/IP is
   never repeated in output, notes, or logs; only masked evidence and `redact_pii` previews.
5. **Escalate, don't guess** — legal/medical/safety, chargebacks, `manual_review`/`ineligible`
   refund demands, `likely_spam` reviews, or two failed rewrites go to a human with the issues.

---

## 1-minute install

### Step 1 — Add the `cs-review-qa` MCP server

**Claude Code** (CLI):

```bash
claude mcp add --transport http cs-review-qa https://cs-review-qa-mcp.onrender.com/mcp
```

or project `.mcp.json` (Claude Code requires `"type": "http"` for remote servers):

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

**Cursor** — `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global; a bare `url`, no `type`):

```json
{
  "mcpServers": {
    "cs-review-qa": {
      "url": "https://cs-review-qa-mcp.onrender.com/mcp"
    }
  }
}
```

**Codex** — `~/.codex/config.toml` (or `.codex/config.toml` in a trusted project):

```toml
[mcp_servers.cs-review-qa]
url = "https://cs-review-qa-mcp.onrender.com/mcp"
```

or: `codex mcp add cs-review-qa --url https://cs-review-qa-mcp.onrender.com/mcp`

**Generic MCP agent** (any client that speaks Streamable HTTP, `mcpServers` wrapper):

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

No API key or auth is required. The server is stateless JSON-RPC 2.0 at `POST /mcp`
(`initialize`, `tools/list`, `tools/call`). First call after idle may take up to ~50 s
(Render Free cold start) — allow a 90 s timeout in the client.

### Step 2 — Install the skill folder

Copy this folder so its path is `<skills-dir>/reply-guard/SKILL.md`:

| Agent | Personal | Project |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/reply-guard/` | `.claude/skills/reply-guard/` |
| Cursor | `~/.cursor/skills/reply-guard/` or `~/.agents/skills/reply-guard/` | `.cursor/skills/reply-guard/` or `.agents/skills/reply-guard/` |
| Codex | `~/.agents/skills/reply-guard/` (or `~/.codex/skills/`) | `.agents/skills/reply-guard/` |
| Generic Agent Skills host | whatever directory loads `SKILL.md` skills | same |

```bash
# example: Claude Code, personal
mkdir -p ~/.claude/skills/reply-guard && cp SKILL.md ~/.claude/skills/reply-guard/
```

The skill's `description` carries EN + KO trigger phrases ("review reply", "is this safe to
send?", "고객 답장", "리뷰 답글 발송해도 돼?", "환불 답장" …), so it activates automatically when
a customer reply is about to be written or sent.

### Step 3 — Verify

```bash
curl -s https://cs-review-qa-mcp.onrender.com/health      # {"status":"ok","service":"cs-review-qa",...}
python3 verify_public_repo.py                              # run from the repo root: frontmatter · JSON · URL allow-list · PII leak 0
```

---

## Pricing & call budget

| | Calls | Price |
| --- | --- | --- |
| Free taste | 3 per account per UTC day | $0 |
| Single call | 1 QA tool call | $0.02 |
| QA bundle | up to 5 calls (audit + spam + refund + redact + tone for one reply/review) | $0.08 |

A typical reply uses 1–2 calls (`audit_cs_reply` + `check_refund_eligibility` when money is
involved); a full gate with tone check uses 4–5 — still one bundle. reply-guard tells the user
before spending past the free quota.

---

## What's in the box

```
skills/reply-guard/
├── SKILL.md                          # Agent Skill: 4-step Pre-send Gate, verdict rules, output format, fallbacks
├── README.md                         # this file (EN + 한국어 요약)
└── examples/
    ├── demo_01_pii_refund_ko.json    # live Before→After: PII leak + full-refund promise (KO)
    ├── demo_02_angry_review_en.json  # live Before→After: angry 1★ review reply (EN)
    └── demo_03_clean_pass_en.json    # live pass: clean reply, 3 calls, 0 rewrites (EN)
```

The receipts in `examples/` were captured live from `https://cs-review-qa-mcp.onrender.com/mcp`
on 2026-12-23 UTC (server `service_version 1.0.0`). Raw customer PII is not stored in any file.

---

## Honest limits

- `cs-review-qa` is deterministic **rule-based** QA: not legal advice, not proof of fraud.
  `detect_spam_review` returns risk signals — never accuse a reviewer on the score alone.
- PII detection is pattern-based (cards are Luhn-checked); unusual formats can be missed and
  dense text can be over-masked. Review `redacted_text`.
- Refund decisions use calendar-day arithmetic on the policy JSON you pass; apply local
  consumer-protection law too.
- The skill produces a ready-to-send draft. The user decides and presses Send.

---

## 한국어 요약

**reply-guard**는 고객 답장·리뷰 답글을 **보내기 직전에 자동으로 멈추고** `cs-review-qa` MCP로
결정론적 검수를 돌린 뒤, 문제를 모두 고친 **바로 보낼 수 있는 최종 답장 + 1줄 검수 영수증**을
내놓는 에이전트 스킬입니다. 단순 프롬프트와 달리 실제 MCP 영수증 없이는 절대 "통과"라고
말하지 않습니다.

- **검수 항목:** 고객 개인정보(PII) 유출 · 조건 없는 환불/보상 약속 · 법적/의료적 단정 ·
  공격적 톤/대문자/과도한 `!`·이모지 · 사과/다음 단계/연락처 누락 · 브랜드 톤·SLA 약속.
- **실서버:** `https://cs-review-qa-mcp.onrender.com/mcp` (Streamable HTTP, 인증 없음) ·
  공식 Registry `io.github.imloveleejoy-code/cs-review-qa`.
- **요금:** 계정당 하루 **3회 무료(UTC)**, 이후 **$0.02/회** 또는 5회 번들 **$0.08**.
  무료 한도를 넘기기 전에 사용자에게 먼저 알리고 동의를 구합니다.
- **실패 시:** 콜드 스타트(~50초)·무료 한도 소진·429·네트워크 오류에는
  `unverified`로 표시하고 8항목 수동 체크리스트를 제시합니다. **지어낸 pass 금지.**
- **설치 3단계:**
  1. MCP 등록 — Claude Code: `claude mcp add --transport http cs-review-qa https://cs-review-qa-mcp.onrender.com/mcp`
     (Cursor는 `.cursor/mcp.json`에 `"url"`, Codex는 `~/.codex/config.toml`의 `[mcp_servers.cs-review-qa]`)
  2. `reply-guard/` 폴더를 스킬 폴더로 복사 — Claude Code `.claude/skills/reply-guard/`,
     Cursor `.cursor/skills/reply-guard/`, Codex `~/.agents/skills/reply-guard/`
  3. 확인 — `curl -s https://cs-review-qa-mcp.onrender.com/health`, `python3 verify_public_repo.py` (저장소 루트에서 실행)
- **실제 데모 3종:** ① 한국어 환불 답장 — PII 4종 유출 + "전액 환불" 약속 → `needs_fix` 0점 →
  정책상 `partial`(15% 수수료·$34.00·9일 남음)로 고쳐 `pass` 100점 ② 영어 1점 리뷰 답글 —
  비난조·`calm down`·`!!!` → `needs_fix` 55점 → `pass` 100점 ③ 정상 답글 — 수정 없이
  `pass` 100점(무료 3회 안에 끝).
