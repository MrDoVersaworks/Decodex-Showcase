# Decodex Technical Overview

Decodex combines a local parser-based semantic engine with an editor extension and a hosted platform.

![Decodex architecture overview](../assets/architecture-overview.svg)

## System architecture

Decodex is organised as a PNPM workspace monorepo with shared packages and distinct application surfaces.

| Component | Role |
|---|---|
| Visual Studio Code extension | Editor integration, user commands, local engine invocation and access to platform features |
| Core semantic engine | Parsing, syntax normalisation, semantic interpretation, code emitters, locale dictionaries and export formats |
| Shared types | Common TypeScript contracts across workspace components |
| Platform backend | Account services, licensing, usage controls, billing integrations, support and administrative APIs |
| SaaS application | Account, pricing, privacy and terms experiences |
| Admin dashboard | Administrative interfaces for users, pricing, payment gateways, security, settings and support |

## Semantic interpretation pipeline

The core engine uses Web Tree-sitter to analyse source code.

1. A parser loads the grammar associated with the source language.
2. Source text is parsed into a syntax tree.
3. Language-specific syntax nodes are normalised into a unified internal representation.
4. Semantic visitor rules traverse that representation.
5. Locale dictionaries render the resulting semantic blocks as human-readable explanations.
6. Results can be exported in formats including Markdown, plain text, JSON and an AST-style manifest.

The engine also contains code emitters for supported transformation workflows. Code-to-code transformation and code-to-human-language interpretation are distinct operations within the wider engine.

## Human language support

The core engine declares 23 human-language locales:

Arabic, German, English, Spanish, French, Hausa, Hindi, Indonesian, Igbo, Italian, Japanese, Korean, Dutch, Polish, Portuguese, Russian, Swedish, Swahili, Thai, Turkish, Vietnamese, Yoruba and Chinese.

## Programming language workflows

The core engine contains language normalisation and emitter modules across a broader range of programming languages and structured formats. The current VS Code source and batch transformation workflows initialise JavaScript, TypeScript and Python parser paths.

## Hosted platform

The platform backend uses Fastify and Drizzle ORM. Its service areas include authentication, users, billing, licensing, usage, support and administration.

Payment integration modules are provided for Stripe, Paystack and Flutterwave. The SaaS application supplies account and pricing experiences, while the administrative dashboard provides platform management interfaces.

## Optional AI support

The extension includes an optional Gemini support experience configured with a user-provided API key. This is a separate capability from the local semantic interpretation pipeline. Core code interpretation does not require a generative AI model.
