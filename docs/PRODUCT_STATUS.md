# Decodex Product Status

_Last repository review: 18 December 2026. This is a source inspection summary, not a live production test._

## Status definitions

| Label | Meaning |
|---|---|
| Implemented in code | Relevant code is present in the private repository |
| Test evidence present | Automated test files or assertions exist |
| Needs runtime verification | Must be exercised in a real environment before claiming it works reliably |
| In progress or founder confirmed | The founder has identified continuing work or refinement |
| Not confirmed | Repository inspection has not established completion |

## Feature and infrastructure review

| Area | Current evidence | Status |
|---|---|---|
| Core semantic engine | Parser initialisation, unified syntax representation, normalizers, visitor rules and locale dictionaries are present | Implemented in code |
| Semantic translation | Translation functions and tests for variable declarations, conditionals and loops across several locales are present | Test evidence present |
| Human language locales | 23 locale dictionaries are imported by the core engine and the core test asserts 23 declared locales | Implemented in code |
| Programming language mappings | Normalizer mappings and emitter modules exist for multiple languages and formats | Implemented in code, end to end scope needs verification |
| VS Code extension | Extension manifest and commands for dashboard, transpilation, batch transformation, privacy and support are present | Implemented in code |
| Single file or selection workflow | Command supports a file or selected text, but current parser initialisation path explicitly handles JavaScript, TypeScript and Python | Needs runtime verification and scope clarification |
| Batch transformation | Command scans JavaScript, TypeScript and Python files and writes results into a .decodex-out directory | Implemented in code, needs runtime verification |
| Export formats | Markdown, plain text, JSON and AST manifest export engines are present with tests | Test evidence present |
| AI Support | Optional Gemini support command and BYOK request flow are present | Implemented in code, provider configuration and runtime verification required |
| SaaS application | Account, pricing, privacy and terms pages are present | Implemented in code, deployment and user journey verification required |
| Admin dashboard | Admin pages for users, pricing, gateways, security, settings, support and audit related operations are present | Implemented in code, access control and runtime verification required |
| Backend APIs | Authentication, billing, licensing, usage, user, ticket, contact and administrative route modules are present | Implemented in code, endpoint by endpoint verification required |
| Payment integrations | Stripe, Paystack and Flutterwave adapters include checkout and webhook handling logic | Implemented in code, live gateway configuration and transaction testing not established |
| Subscription lifecycle | Subscription expiry and trial expiry cron logic is present | Implemented in code, scheduler and real data lifecycle testing required |
| Security controls | Auth middleware, admin auth, rate limiting, crypto helpers and security tests are present | Implemented in code, independent review and deployment verification required |
| Transcription capability | No transcription implementation was identified in the inspected repository tree | Not confirmed; founder has previously identified transcription work as outstanding |
| Public beta release | Marketplace and hosted service deployment status was not established by this repository inspection | Not confirmed |

## Important accuracy notes

The private README describes 24 supported localisations, but the current core engine imports 23 locale dictionaries and its test asserts 23. Public copy should use 23 until the discrepancy is resolved.

The core engine contains a broad set of normalizer mappings and emitters. The current VS Code command path is narrower than that list. Public copy should distinguish engine modules from complete, tested extension workflows.

Payment adapters and subscription infrastructure exist in code. This review does not establish that live provider accounts are configured, that real payments have been completed, or that every webhook and cancellation path has passed end to end testing.

The founder has identified semantic accuracy refinements, API hardening and additional product work as ongoing. The founder has also indicated that a transcription feature remains to be completed. These should remain visible in the internal release checklist until verified.

## Evidence still needed before a public beta claim

1. Run the current automated test suites and retain the results.
2. Exercise the extension from a clean VS Code installation.
3. Verify semantic output using representative real code samples.
4. Test supported locale outputs with fluent review where appropriate.
5. Test each claimed code transformation pair.
6. Verify account creation, sign in, subscription, renewal, cancellation and expiry.
7. Run sandbox transactions and webhook signature failure tests for each configured payment provider.
8. Verify entitlement enforcement and the intended reviewer demo access path.
9. Review authentication, authorisation, rate limiting, secret management, privacy and data retention.
10. Confirm deployment configuration and marketplace packaging.
11. Confirm the status and scope of transcription.
12. Review public screenshots and videos to ensure they show genuine current product behaviour.
