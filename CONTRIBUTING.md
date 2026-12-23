# Contributing to Joyleestudio Agent Skills & MCP Directory

Thanks for taking a look. This repository is the **public** home of Joyleestudio's drop-in Agent Skills (`skills/reply-guard`, `skills/invoice-guard`, `skills/ship-check`) and the directory of 10 live MCP servers. **Core server code is proprietary/private; this repository contains public documentation, schemas, and agent skills only.**

## What is welcome

- **Bug reports about the documentation** — a wrong URL, a stale status, a broken link, a typo in a receipt, a JSON or XML syntax error.
- **Skill feedback and proposals** — a missed trigger phrase, a false trigger, a better verdict rule, a new worked example, or a new skill built on one of the public MCP servers.
- **MCP server bug reports** — a wrong verdict, a crash, a bad error code, an unclear instruction. If you can, include:
  - the server id (for example `invoice-receipt-qa`), the tool name, and the timestamp (UTC),
  - the exact arguments you sent (remove any personal or confidential data first),
  - the full JSON receipt you got back (the `request_id` field helps a lot).
- **Pull requests to docs and skills** — small, focused changes are easiest to review. Run `python3 verify_public_repo.py` from the repository root before opening the PR; it must print `ALL PASS (0 issues)`.

## What is not in this repository

- **Server source code.** The MCP server implementations are private. Please don't open issues asking for the source code; issues about a server's behaviour are still welcome.
- **Secrets or personal data.** Never paste API keys, tokens, passwords, real customer emails, phone numbers, card numbers or addresses into an issue, PR or example. Use synthetic values (for example `support@example.com`) and masked evidence only.

## How to report

1. Search existing issues first to avoid duplicates.
2. Open an issue in this repository's Issues tab: <https://github.com/imloveleejoy-code/joyleestudio-agent-skills/issues> with a clear title (`[docs]`, `[skill: reply-guard]`, `[server: cs-review-qa]`, …).
3. For a security or privacy problem (for example an accidentally exposed secret or PII in this repository), **do not open a public issue** — use GitHub's private "Report a vulnerability" form on the repository's Security tab.

## Pull request checklist

- [ ] One topic per PR; describe the problem and the change in a sentence or two.
- [ ] `python3 verify_public_repo.py` prints `ALL PASS (0 issues)`.
- [ ] No server code, no credentials, no real personal data, no internal paths.
- [ ] Any number, URL or status you add comes from a live, verifiable source (and says when it was verified).
- [ ] Skills keep valid `name` / `description` frontmatter — the `description` must keep EN + KO trigger phrases, or at least clear English triggers.
- [ ] You agree that your contribution to documentation and skills is licensed under the repository's MIT License.

## Honest claims policy

This project's credibility rests on saying only what is true:

- Status claims must match the verified sources (Official MCP Registry, Glama, MCPize, Apify). A tool that is live by direct link on MCPize must be described as **direct link; Marketplace review pending** — never as marketplace listed.
- Prices are what the servers return in their `upgrade` envelope. Billing is not wired to a payment provider yet; don't describe it as an active checkout.
- If a tool cannot verify something, say `unverified` — never invent a number or a `pass`.

## Code of conduct

Be kind, be specific, assume good intent. Harassment or spam is not welcome.
