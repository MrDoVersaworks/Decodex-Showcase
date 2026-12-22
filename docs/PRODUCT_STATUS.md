# Decodex Product Capabilities

Decodex brings parser-based code interpretation, code transformation and developer-platform services together in one product ecosystem.

## Core capabilities

| Capability | Implementation detail |
|---|---|
| Parser-based interpretation | Uses Web Tree-sitter to parse source code into syntax trees. |
| Semantic explanations | Maps syntax into a Unified Semantic AST (USAST) and applies explicit visitor rules to generate human-readable explanations. |
| Human-language output | Bundles 23 locale dictionaries in the core engine. |
| Language normalisation | Registers 30 language/format normalizer configurations. |
| Code generation | Registers 30 target emitters for code-transformation workflows. |
| Editor integration | Provides a Visual Studio Code extension with a semantic viewport and commands. |
| Batch workflows | Current batch file discovery is limited to JavaScript, TypeScript and Python source files; the target picker exposes the 30 configured emitters. |
| Export formats | Includes Markdown, plain text, JSON and AST export engines. |
| Optional AI support | Provides a separate Gemini-powered support experience configured with a user-supplied API key. Core semantic interpretation does not require Gemini. |

## Language coverage: read the counts correctly

The **23 locales** are human languages used to render explanations: Arabic, Chinese, Dutch, English, French, German, Hausa, Hindi, Igbo, Indonesian, Italian, Japanese, Korean, Polish, Portuguese, Russian, Spanish, Swahili, Swedish, Thai, Turkish, Vietnamese and Yoruba.

The **30 targets** are programming languages and structured formats registered for code generation: C, C++, C#, Clojure, CSS, Dart, Elixir, Erlang, F#, Go, Haskell, HTML, Java, JavaScript, JSON, Kotlin, Lua, Objective-C, Perl, PHP, Python, R, Ruby, Rust, Scala, Shell, SQL, Swift, TypeScript, XML and YAML.

These are not interchangeable counts. The existence of a normalizer/emitter mapping does not imply that every source-to-target combination has equal semantic fidelity or has been validated end-to-end.

## Platform capabilities

The wider Decodex ecosystem includes a Fastify backend, SaaS application and administrative dashboard.

Platform services cover account management, authentication, licensing, usage controls, subscription management, billing integrations, support and administration. The codebase includes payment integration modules for Stripe, Paystack and Flutterwave.

## Validation and current boundaries

The core repository includes a language-matrix test fixture that exercises a constructed USAST program against the registered emitters and locale dictionaries. That checks the shared representation and output pathways; it is distinct from parsing real-world source files through every Tree-sitter grammar.

The current VS Code batch-transpilation command discovers JavaScript, TypeScript and Python source files. The editor's semantic viewport maps a broader set of language IDs to normalizers and loads grammars dynamically. Language-by-language parser coverage and source/target semantic fidelity remain areas for continued validation and improvement.

## Product stage

**Functioning product, progressing toward public beta.**

Decodex has moved beyond the concept stage into a working product with an established editor experience and supporting platform architecture. Development continues on semantic coverage, interpretation quality, reliability and release preparation.
