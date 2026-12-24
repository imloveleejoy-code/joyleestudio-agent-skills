# Live Invoice Guard smoke test — 2026-12-24 (UTC)

**Maintainer-run synthetic test**, not a customer invoice or paid usage. This is a reproducible direct-MCP example showing why an agent should verify a final total rather than assume it matches the line items.

- Tool: [Invoice & Receipt QA](https://imloveleejoy-code.github.io/joyleestudio-tools/#tool=invoice-receipt-qa)
- Agent instruction: [invoice-guard](../skills/invoice-guard/SKILL.md)
- Direct endpoint: `https://invoice-receipt-qa-mcp.onrender.com/mcp` (Streamable HTTP; no authentication required for connection).
- `initialize` returned server version 1.0.0; `tools/list` returned the five documented tools.

## Call once with synthetic data

```json
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"audit_invoice_math","arguments":{"currency":"USD","line_items":[{"description":"Demo widget","qty":2,"unit_price":"45.00","line_total":"90.00"}],"subtotal":"90.00","discount":{"type":"amount","value":"0","stated_amount":"0"},"tax_rate":"0","tax_amount":"0","tax_base":"after_discount","shipping":"0","tip":"0","total":"100.00","lang":"en","strict":false}}}
```

## Observed output (excerpt from the actual structured receipt)

```json
{"request_id":"87b344d32a714519","verdict":"needs_fix","score":75,"result":{"computed_total":"90.00","stated_total":"100.00","total_difference":"10.00","total_status":"mismatch","checks":{"performed":4,"passed":3,"failed":1,"unverified":0}},"issues":[{"code":"total_mismatch","rule_id":"IR-MATH-05","field":"total","expected":"90.00","difference":"10.00"}],"fix_summary":"Correct 1 value(s): total → 90.00."}
```

The agent's next step is to flag the $10 mismatch, get the invoice corrected, and recheck the exact corrected figures before any payment approval. Do not represent this sample as fraud detection, a customer transaction, or proof of savings or paid demand.

The hub currently documents 3 free direct calls per account per UTC day; see the [tool catalog](https://imloveleejoy-code.github.io/joyleestudio-tools/data/tools.json) for current terms. No payment or paid Apify actor was used for this test.
