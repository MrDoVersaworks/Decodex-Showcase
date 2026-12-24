<div align="center">

<img src="assets/decodex-hero.svg" alt="Decodex. Code, made understandable." width="100%">

### Understand the structure. See the meaning.

**Decodex turns the structure of source code into clear, human-readable explanations.**

[Product Overview](docs/PRODUCT_OVERVIEW.md) · [Technical Overview](docs/TECHNICAL_OVERVIEW.md) · [Architecture](assets/architecture-overview.svg) · [Product Capabilities](docs/PRODUCT_STATUS.md) · [Product Direction](docs/ROADMAP.md)

</div>

---

## Code should be easier to understand

Programming languages are designed to express instructions to machines. Decodex helps people understand those instructions by interpreting source-code structure and presenting its meaning in natural language.

The core interpretation engine is parser-based: it uses Tree-sitter syntax trees, a unified internal representation and explicit semantic rules. Generative AI is not required for core code interpretation.

## See Decodex in action

<video src="https://raw.githubusercontent.com/MrDoVersaworks/Decodex-Showcase/main/media/videos/product-demo/Decodex-demo-HQ.mp4" controls playsinline preload="metadata" width="100%">
  Your browser does not support embedded video. <a href="https://github.com/MrDoVersaworks/Decodex-Showcase/blob/main/media/videos/product-demo/Decodex-demo-HQ.mp4">Open the Decodex product demo</a>.
</video>

## Product interface

<!-- AUTO-GENERATED: IMAGES START -->
_Product screenshots will appear here as they are uploaded._
<!-- AUTO-GENERATED: IMAGES END -->

## How it works

| Stage | What happens |
|---|---|
| Parse | Tree-sitter grammars analyse source code and produce syntax trees. |
| Normalise | Language-specific syntax is mapped into a unified internal representation (USAST). |
| Interpret | Semantic visitor rules turn that representation into human-readable explanations. |
| Localise | Bundled locale dictionaries render explanations in 23 human languages. |
| Transform | Code emitters generate target code for 30 configured programming-language and data-format targets. |

## Two different language counts

These numbers describe different parts of the product:

- **23 human-language locales** are bundled in the semantic engine: Arabic, Chinese, Dutch, English, French, German, Hausa, Hindi, Igbo, Indonesian, Italian, Japanese, Korean, Polish, Portuguese, Russian, Spanish, Swahili, Swedish, Thai, Turkish, Vietnamese and Yoruba.
- **30 code-generation targets** are registered in the core engine: C++, C#, Clojure, CSS, Dart, Elixir, Erlang, F#, Go, Haskell, HTML, Java, JavaScript, JSON, Kotlin, Lua, Objective-C, Perl, PHP, Python, R, Ruby, Rust, Scala, Shell, SQL, Swift, TypeScript, XML and YAML.

The core repository contains matching normalizer configurations and emitter modules for these 30 targets. The current VS Code batch-transpilation command scans JavaScript, TypeScript and Python source files, then offers the configured target languages/formats. The broader editor parser path maps additional VS Code language IDs to normalizers and loads their Tree-sitter grammars dynamically. These configured mappings should not be read as a claim that every possible source/target pair has identical semantic coverage.

## Product architecture

Decodex is centred on a Visual Studio Code extension and a local semantic engine, supported by a Fastify platform backend, a SaaS application and an administrative dashboard.

The platform includes account and subscription services, licensing and usage controls, billing integrations, support and administration. An optional Gemini-powered support experience is separate from the core interpreter and uses a user-provided API key.

## Product stage

Decodex is a functioning product progressing toward public beta. Its core interpretation experience and supporting platform components are implemented, while development continues on semantic coverage, interpretation quality, platform reliability and release preparation.

## Explore Decodex

| Resource | Description |
|---|---|
| [Product Overview](docs/PRODUCT_OVERVIEW.md) | The problem Decodex addresses and the experience it offers |
| [Technical Overview](docs/TECHNICAL_OVERVIEW.md) | The architecture, language coverage and semantic pipeline |
| [Product Capabilities](docs/PRODUCT_STATUS.md) | Current capabilities and implementation boundaries |
| [Product Direction](docs/ROADMAP.md) | Areas shaping the next stages of Decodex |

## Founder

**Oyewole Favour**  
Founder and independent software engineer

<div align="center">

*Making code easier to understand, one structure at a time.*

</div>
