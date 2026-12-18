# Decodex Technical Overview

This is a high level description of the architecture visible in the private repository. It intentionally excludes proprietary source code, secrets, internal hostnames and security sensitive configuration.

## System structure\n\n![Decodex architecture overview](../assets/architecture-overview.svg)\n\nThe diagram is conceptual. It separates the local semantic engine from the hosted account and subscription services.

Decodex is organised as a PNPM workspace monorepo with shared packages and separate application surfaces.

| Component | Responsibility |
|---|---|
| VS Code extension | Editor integration, user commands, local engine invocation and authenticated access to gated platform features |
| Core engine | Parsing, syntax normalisation, semantic rendering, code emitters, locale dictionaries and export formats |
| Shared types | Shared TypeScript contracts across workspace components |
| Platform backend | Account services, licensing, usage controls, billing, payment adapters, support and administrative APIs |
| SaaS platform | Public web application surfaces including account entry, pricing, privacy and terms |
| Admin dashboard | Administrative controls, gateway configuration, pricing, users, support, audit and security views |

## Semantic interpretation pipeline

The core engine uses Web Tree sitter. The main pipeline is:

1. Load a parser and the grammar required for the source language.
2. Parse source text into a syntax tree.
3. Normalise language specific syntax nodes into a unified internal representation.
4. Traverse the unified representation using semantic visitor rules.
5. Render semantic blocks using the selected locale dictionary.
6. Optionally export results as Markdown, plain text, JSON or an AST style manifest.

The engine also exposes code emitters for supported target languages. Code to code transformation and code to human language explanation are related capabilities, but they are not the same operation.

## Language and locale scope

The core engine currently declares 23 human language locales: Arabic, German, English, Spanish, French, Hausa, Hindi, Indonesian, Igbo, Italian, Japanese, Korean, Dutch, Polish, Portuguese, Russian, Swedish, Swahili, Thai, Turkish, Vietnamese, Yoruba and Chinese.

The core engine contains normalizer mappings and emitter modules for a wider set of programming language and structured data formats. However, the current VS Code transpile command explicitly initialises its parser path for JavaScript, TypeScript and Python source files. The current batch transformation command also discovers JavaScript, TypeScript and Python files. Public materials must distinguish engine modules from complete, tested extension workflows.

## Supporting platform

The backend package uses Fastify and Drizzle ORM, with database migrations and routes for authentication, users, billing, licensing, usage, tickets, contact and administration.

The repository contains payment adapters for Stripe, Paystack and Flutterwave. The adapters include checkout creation and webhook verification logic, with additional subscription operations. Their presence establishes implementation in code, not successful live merchant configuration or end to end production validation.

The SaaS application contains account, pricing, privacy and terms pages. The admin dashboard contains operational areas for users, pricing, payment gateways, security, settings, support and audit related operations.

## Optional AI support

The extension includes an optional Gemini support experience using a user supplied API key. This feature is separate from the core local semantic interpretation engine.

## Security and privacy posture

The codebase includes authentication and licensing modules, rate limiting middleware, encrypted gateway key handling, webhook signature verification, security focused database migrations and end to end security test files.

These are implementation signals, not a security certification. Before public beta, the authentication and entitlement lifecycle, payment webhooks, secret handling, rate limits, API authorisation boundaries, data retention and error handling should be reviewed and tested in the intended deployment environment.

The public showcase does not expose private API routes, environment variables, internal network details or implementation code.
