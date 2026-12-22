# Decodex Technical Overview

Decodex combines a local parser-based semantic engine with a Visual Studio Code extension and a hosted platform.

![Decodex architecture overview](../assets/architecture-overview.svg)

## System architecture

Decodex is organised as a PNPM workspace monorepo with shared packages and distinct application surfaces.

| Component | Role |
|---|---|
| Visual Studio Code extension | Editor integration, commands, local engine invocation, authentication and platform features |
| Core semantic engine | Tree-sitter parsing, syntax normalisation, semantic interpretation, code emitters, locale dictionaries and export formats |
| Shared types | Common TypeScript contracts across workspace components |
| Platform backend | Fastify API for account services, licensing, usage controls, billing, support and administration |
| SaaS application | Account, pricing, privacy and terms experiences |
| Admin dashboard | Administrative interfaces for users, pricing, payment gateways, security, settings and support |

## Semantic interpretation pipeline

The core engine uses Web Tree-sitter to analyse source code.

1. A parser loads the grammar associated with the source language.
2. Source text is parsed into a syntax tree.
3. Language-specific syntax nodes are normalised into a Unified Semantic AST (USAST).
4. Semantic visitor rules traverse the USAST.
5. Locale dictionaries render the resulting semantic blocks as human-readable explanations.
6. Results can be exported in Markdown, plain text, JSON and AST formats.

The engine also contains code emitters for code-to-code transformation. Code-to-code transformation and code-to-human-language interpretation are distinct operations within the engine.

## Human-language locales

The core engine declares and bundles **23 human-language locales**:

Arabic, Chinese, Dutch, English, French, German, Hausa, Hindi, Igbo, Indonesian, Italian, Japanese, Korean, Polish, Portuguese, Russian, Spanish, Swahili, Swedish, Thai, Turkish, Vietnamese and Yoruba.

The locale codes are maintained centrally in `packages/core-engine/src/constants/index.ts`, with corresponding JSON dictionaries under `packages/core-engine/src/locales/`.

## Programming-language and format pathways

The core engine registers **30 normalizer configurations** and **30 code emitters**:

C, C++, C#, Clojure, CSS, Dart, Elixir, Erlang, F#, Go, Haskell, HTML, Java, JavaScript, JSON, Kotlin, Lua, Objective-C, Perl, PHP, Python, R, Ruby, Rust, Scala, Shell, SQL, Swift, TypeScript, XML and YAML.

These are configured parser-normalisation and target-emission pathways. They should not be interpreted as a claim that every source/target combination has identical semantic fidelity or has completed end-to-end validation.

### Current VS Code workflow boundary

- The semantic viewport maps a broad set of VS Code document language IDs to the core normalizer map and loads the corresponding Tree-sitter WASM grammar dynamically.
- The current batch-transpilation command scans `.js`, `.ts` and `.py` files as source inputs.
- The batch target picker exposes the 30 configured code emitters.
- The core language-matrix fixture constructs a USAST program and exercises the emitters/locales. This validates the shared AST-to-output layer, not the correctness of every real-language parser grammar.

## Export formats

The core engine includes Markdown, plain-text, JSON and AST export engines.

## Hosted platform

The platform backend uses Fastify and Drizzle ORM. Its service areas include authentication, users, billing, licensing, usage, support and administration.

The codebase includes payment integration modules for Stripe, Paystack and Flutterwave. The SaaS application supplies account and pricing experiences, while the administrative dashboard provides platform-management interfaces.

## Optional AI support

The extension includes an optional Gemini support experience configured with a user-provided API key. This is separate from the local semantic interpretation pipeline. Core code interpretation does not require a generative AI model.
