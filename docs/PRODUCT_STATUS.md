# Decodex Product Status

_Last reviewed: 18 December 2026. This is a source and project record review, not a live production test._

## How to read this status

| Label | Meaning |
|---|---|
| Implemented in code | Relevant implementation is present in the reviewed private project branch |
| Test coverage present | Test files or assertions exist for the behaviour |
| Verification outstanding | A successful current test run or runtime proof has not been established |
| Founder identified | The founder has confirmed that work remains or needs refinement |
| Not confirmed | The reviewed records do not establish completion |

## Product and engineering status

| Area | What the project records show | Current status |
|---|---|---|
| Core semantic engine | Web Tree sitter parsing, language normalisation, a unified syntax representation, semantic visitor rules and locale dictionaries are implemented | Implemented in code |
| Semantic translation | The core test suite contains examples for declarations, conditions and loops in multiple locales | Test coverage present, full semantic corpus verification outstanding |
| Semantic accuracy | The founder has identified cases where interpretation makes assumptions that should not be invented when source meaning is unavailable. The internal remediation record also keeps semantic authority work open | Founder identified, refinement and regression proof outstanding |
| Human language output | The engine currently declares 23 locale dictionaries. The project tests assert 23, not 24 | Implemented in code |
| Code transformation | The core engine contains normalizer and emitter modules for a broad set of languages and structured formats | Implemented in code, supported end to end combinations require verification |
| VS Code extension | The extension contains single file or selection translation, code transformation, batch transformation, dashboard, privacy and support commands | Implemented in code |
| Feature access | Single file code to human and code to code capabilities have separate backend entitlements. Batch translation is a distinct capability with per file usage accounting | Implemented in code, lifecycle verification outstanding |
| Batch processing | The extension scans JavaScript, TypeScript and Python files and writes transformed output into a dedicated output folder | Implemented in code, runtime verification outstanding |
| Parser grammar selection | A shared grammar registry and TypeScript grammar assertion are present in the current remediation record | Test coverage present, packaged extension verification outstanding |
| Export | Markdown, plain text, JSON and AST style manifest exporters are present, with corresponding core test cases | Implemented in code, test execution evidence outstanding |
| AI Support | An optional Gemini support feature uses a user supplied API key and is separate from the core semantic interpreter | Implemented in code, provider and privacy behaviour should be rechecked before release |
| SaaS platform | Account entry, pricing, privacy and terms surfaces are present and connected to backend settings and pricing data | Implemented in code, deployed journey verification outstanding |
| Admin dashboard | Owner operations include users, pricing, payment gateway configuration, security, settings, support and audit related screens | Implemented in code, production access verification outstanding |
| Backend platform | Account, licensing, usage, billing, support, administrative and internal service modules are present | Implemented in code, endpoint by endpoint verification outstanding |
| Subscription management | The extension account surface owns current subscription display, renewal control and cancellation. Plan changes route through SaaS pricing and require payment confirmation | Implemented in code, live provider verification outstanding |
| Payment providers | Stripe, Paystack and Flutterwave adapters contain checkout, webhook verification and subscription operations | Implemented in code, live merchant configuration and end to end transaction proof outstanding |
| Subscription lifecycle | The backend includes renewal and status synchronisation, tier projection, expiry and grace handling, and configurable notifications | Implemented in code, scheduled execution and real lifecycle verification outstanding |
| SaaS configuration and media | Admin managed branding and download settings are connected to the public SaaS. The project record also describes an authenticated media upload path and optional public media rendering | Implemented in code, full upload and deployed behaviour verification outstanding |
| Security and release integrity | Authentication, entitlement enforcement, encrypted gateway key handling, rate limiting, webhook verification, owner controls and security focused test files are present | Hardening is underway; independent and packaged release verification outstanding |
| Parser and package lifecycle | Parser schema lifecycle and packaged grammar/resource behaviour remain part of the release verification work | Verification outstanding |
| Transcription | The founder has identified transcription as work to complete. No completed transcription implementation was established in the inspected project records | Founder identified, not yet confirmed complete |
| Public beta | The project is being prepared for a controlled public beta. No completed public release or open reviewer access was established by this review | Not confirmed |

## Important accuracy notes

The private README on the current remediation branch correctly states 23 localisations. An older main branch README still stated 24. The public showcase uses 23 because that matches the core engine imports and its test assertion.

The engine contains a broad range of normalizer and emitter modules, but the extension's current source file and batch workflows are narrower. Do not advertise every mapped language as a fully tested extension workflow until each claimed source and target combination has been exercised.

The project records show that subscription and payment infrastructure is implemented. They do not establish that all payment providers are configured for live use or that real checkout, webhook, renewal, cancellation and expiry flows have passed end to end testing.

Security controls and security test files are present. They must not be described as a security certification. The internal remediation record explicitly requires independent verification, regression checks and packaged artifact testing before release claims are made.

## Evidence required before a public beta claim

1. Run the current core, backend, admin and SaaS test suites and preserve the actual results.
2. Build the extension and test it from a clean VS Code installation.
3. Exercise representative source files and compare semantic output against expected meaning.
4. Add regression fixtures for cases where the engine must report unsupported semantics rather than invent missing meaning.
5. Verify the supported locale outputs and review translations with fluent speakers where appropriate.
6. Verify each source and target language combination that will be advertised.
7. Test single file and batch entitlements, usage limits and output handling.
8. Verify account creation, authentication, current subscription, plan change, checkout, renewal, cancellation and expiry.
9. Run sandbox transactions and webhook replay, duplicate event and signature failure tests for every provider enabled at launch.
10. Verify admin permissions, API authorisation, secret handling, rate limits, data retention and error responses.
11. Verify the parser schema and grammar resources in the packaged extension, including offline behaviour.
12. Confirm the remaining scope and release priority of transcription.
13. Confirm production deployment configuration, marketplace packaging, monitoring and rollback.
14. Test the controlled reviewer access method without weakening normal subscription enforcement.
15. Review all public screenshots and recordings to ensure they show genuine current product behaviour.
