# PUBLISH_CHECKLIST — publishing this repository (maintainers only)

> **Status: local draft, not published.** Nothing in this step touches GitHub until Joy approves.
> Target repo: `imloveleejoy-code/joyleestudio-agent-skills` (public) · GitHub Pages: `https://imloveleejoy-code.github.io/joyleestudio-agent-skills/`
> Goal: publish in about 1–2 minutes, $0 cost, no server code, no secrets.

---

## 0. Pre-flight (30 seconds, offline)

- [ ] From the repository root run `python3 verify_public_repo.py` → must end with **`ALL PASS (0 issues)`** (checks security scan, JSON/XML syntax, JSON-LD syntax in `index.html` and `mcp.json`, URL allow-list, MCPize honesty wording, skill frontmatter, blurb lengths in `DIRECTORY_LISTINGS.md`, verified-performance-number guard).
- [ ] Confirm the folder has no server `.py` files, no `.env`, no keys/tokens and no internal notes (the verify script checks this).
- [ ] Keep `DIRECTORY_LISTINGS.md` in the repo — it holds the length-measured copy-paste blurbs for Smithery, PulseMCP, mcp.so, `awesome-mcp-servers`, Reddit and HN.
- [ ] Confirm the repository name you will create: **`joyleestudio-agent-skills`** (alternative: `joyleestudio-mcp-skills` — if you pick the alternative, update the `https://imloveleejoy-code.github.io/joyleestudio-agent-skills/` base URL in `robots.txt`, `sitemap.xml`, `llms.txt`, `llms-full.txt`, `README.md`, `mcp.json`, `.well-known/mcp.json`, `index.html` and `verify_public_repo.py` first — or simply keep the recommended name).
- [ ] Optional sanity check: all 10 `/health` endpoints return HTTP 200 (see §5).

## 1. One-line summary (for the GitHub "About" box)

> Drop-in Agent Skills + 10 live deterministic MCP servers for AI agents: invoice QA, CS reply safety, web SEO/a11y audits, Roblox GLB/UGC QA, image QA, YouTube hook analysis, size/kitchen/woodworking calculators. 3 free calls/day, no LLM, no API key.

## 2. Topics (15) & search keyword clusters

**GitHub Topics (15):**

```
mcp
mcp-server
model-context-protocol
ai-agents
agent-skills
claude-code
cursor
llms-txt
agent-seo
generative-engine-optimization
ai-search
customer-support
invoice-automation
seo-audit
accessibility
```

**Taxonomy clusters** (directory categories / tags — not repeated body keywords; full copy in [DIRECTORY_LISTINGS.md](DIRECTORY_LISTINGS.md) §2 and in `mcp.json` → `taxonomy`):

| Cluster | Keywords |
| --- | --- |
| Protocol & Ecosystem | `mcp` · `model-context-protocol` · `mcp-server` · `agent-skills` · `llms-txt` · `glama` · `claude-desktop` · `cursor` · `codex` · `ai-agents` · `tool-use` |
| Finance / Invoice | `invoice-qa` · `receipt-verification` · `decimal-arithmetic` · `duplicate-invoice-detection` · `fraud-screening` · `accounts-payable` · `bookkeeping-automation` |
| CS / Review / Trust & Safety | `customer-support-qa` · `pii-redaction` · `refund-policy` · `review-moderation` · `reply-guard` · `korean-english-cs` |
| Web / SEO / A11y | `seo-audit` · `open-graph` · `json-ld` · `wcag-contrast` · `broken-links` · `headless-free-seo` · `web-accessibility` |
| Creator / Domain | `roblox-glb` · `roblox-ugc-policy` · `woodworking-converter` · `youtube-hook-analyzer` · `size-converter` · `recipe-scaling` |

## 3. Create the public repository and push (CLI, ~1 minute)

```bash
cd joyleestudio-skills-public   # this folder (after downloading or cloning the repo)

git init -b main
git add -A
git commit -m "Initial public release: Joyleestudio Agent Skills & MCP directory"

# Create the public repo and push in one step (requires an authenticated gh CLI)
gh repo create imloveleejoy-code/joyleestudio-agent-skills \
  --public --source=. --remote=origin --push

# Description + topics
gh repo edit imloveleejoy-code/joyleestudio-agent-skills \
  --description "Drop-in Agent Skills + 10 live deterministic MCP servers for AI agents: invoice QA, CS reply safety, web SEO/a11y audits, Roblox GLB/UGC QA, image QA, YouTube hook analysis, size/kitchen/woodworking calculators. 3 free calls/day, no LLM, no API key." \
  --add-topic mcp --add-topic mcp-server --add-topic model-context-protocol \
  --add-topic ai-agents --add-topic agent-skills --add-topic claude-code \
  --add-topic cursor --add-topic llms-txt --add-topic agent-seo \
  --add-topic generative-engine-optimization --add-topic ai-search \
  --add-topic customer-support --add-topic invoice-automation \
  --add-topic seo-audit --add-topic accessibility
```

No CLI? On github.com: **New repository** → name `joyleestudio-agent-skills` → Public → Create → "uploading an existing file" → drag the contents of the `joyleestudio-skills-public` folder (including `.well-known`, `.nojekyll` — GitHub's web uploader may skip dot-files, so the CLI or a normal `git push` is safer) → Commit. Then edit **About** (description + topics from §1–§2).

## 4. Turn on GitHub Pages (about 30 seconds)

- **Web UI:** repository **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / `/ (root)` → Save**.
- **CLI:**

```bash
gh api -X POST repos/imloveleejoy-code/joyleestudio-agent-skills/pages \
  -f 'source[branch]=main' -f 'source[path]=/'
```

Why `.nojekyll` matters: GitHub Pages runs Jekyll by default, which hides dot-folders such as `.well-known`. The empty `.nojekyll` file at the root turns Jekyll off so `/.well-known/mcp.json`, `.md` and `.txt` files are served as-is. `index.html` is the human landing page. If `/.well-known/mcp.json` still returns 404 on your account, the identical mirror `https://imloveleejoy-code.github.io/joyleestudio-agent-skills/mcp.json` is the documented fallback (already linked in `llms.txt` and `README.md`).

## 5. Post-publish checks (run 1–2 minutes after enabling Pages)

```bash
BASE=https://imloveleejoy-code.github.io/joyleestudio-agent-skills

curl -s -o /dev/null -w "%{http_code}  %{url_effective}\n" $BASE/
curl -s -o /dev/null -w "%{http_code}  %{url_effective}\n" $BASE/llms.txt
curl -s -o /dev/null -w "%{http_code}  %{url_effective}\n" $BASE/llms-full.txt
curl -s -o /dev/null -w "%{http_code}  %{url_effective}\n" $BASE/.well-known/mcp.json
curl -s -o /dev/null -w "%{http_code}  %{url_effective}\n" $BASE/mcp.json
curl -s -o /dev/null -w "%{http_code}  %{url_effective}\n" $BASE/skills/reply-guard/SKILL.md
curl -s -o /dev/null -w "%{http_code}  %{url_effective}\n" $BASE/skills/invoice-guard/SKILL.md
curl -s -o /dev/null -w "%{http_code}  %{url_effective}\n" $BASE/skills/ship-check/SKILL.md
curl -s -o /dev/null -w "%{http_code}  %{url_effective}\n" $BASE/robots.txt
curl -s -o /dev/null -w "%{http_code}  %{url_effective}\n" $BASE/sitemap.xml

# Manifest parses and lists 10 live endpoints
curl -s $BASE/mcp.json | python3 -c "import sys,json; d=json.load(sys.stdin); print(len(d['servers']), 'servers ·', ', '.join(s['glama']['tdqs_grade'] for s in d['servers']))"

# Optional: the 10 MCP /health endpoints (Render Free may take up to ~50 s on a cold start)
for h in completion-receipt-mcp roblox-glb-qa-mcp web-seo-a11y-mcp youtube-transcript-hook-mcp global-size-converter-mcp tastefullyjoy-kitchen-mcp invoice-receipt-qa-mcp cs-review-qa-mcp roblox-ugc-policy-mcp grain-woodworking-mcp; do
  curl -s -o /dev/null -m 60 -w "%{http_code}  %{url_effective}\n" "https://$h.onrender.com/health"
done
```

- [ ] Every URL above returns `200`.
- [ ] `mcp.json` prints `10 servers · A, A, A, A, A, A, A, A, A, A`.
- [ ] On github.com the repo **About** shows the description and the 15 topics.
- [ ] Optional: Settings → Social preview → upload a 1280×640 image (none is included in this repo yet).

## 6. One-line blurbs for external listings / PRs

> Canonical, length-measured copy for every directory lives in [DIRECTORY_LISTINGS.md](DIRECTORY_LISTINGS.md) (96-char one-liner, 147-char meta, 298-char catalog blurb, full English description, per-directory submissions, Korean blurb, claims guardrails).

**Smithery / generic MCP directory submission — short line:**

> Joyleestudio MCP QA suite — 10 deterministic Streamable-HTTP MCP servers (invoice math & fraud QA, CS reply safety & PII redaction, web SEO/OG/WCAG audit, Roblox GLB & UGC policy QA, image receipt QA, YouTube hook analyzer, size converter, kitchen calculator, woodworking calculator). 3 free calls/day, no LLM, no API key. Official MCP Registry 10/10 Active · Glama TDQS grade A.

**`awesome-mcp-servers` PR — single table row (pick the QA / Developer tools section):**

```markdown
| [Joyleestudio MCP suite](https://imloveleejoy-code.github.io/joyleestudio-tools/) | 10 deterministic MCP servers for AI agents — invoice math/fraud QA, CS reply safety & PII redaction, web SEO/OG/WCAG audit, Roblox GLB & UGC policy QA, image receipt QA, YouTube hook analysis, size converter, kitchen calculator, woodworking calculator (Streamable HTTP, no LLM, 3 free calls/day) | ✅ |
```

**`llms.txt` / AI directory submission — line:**

> Joyleestudio Agent Skills & MCP Directory — https://imloveleejoy-code.github.io/joyleestudio-agent-skills/llms.txt

Before any external PR or submission: re-read the target list's contribution rules (one entry per PR, alphabetical order, no inflated claims) and keep the MCPize wording honest — **completionreceiptqa, robloxglbqamcp, webseoa11y = marketplace listed; invoicereceiptqa, csreviewqa = direct link; Marketplace review pending**.

## 7. Re-verifying later

- When any tool status, price or Registry/Glama record changes: update `llms.txt`, `llms-full.txt`, `README.md`, `.well-known/mcp.json` and `mcp.json` together, then run `python3 verify_public_repo.py` again before pushing.
- Do **not** add server source code, internal scripts, credentials or real customer data to this public repository. Server code stays private.
