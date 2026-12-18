<div align="center">

<img src="assets/decodex-hero.svg" alt="Decodex. Code, made understandable." width="100%">

### Understand the structure. See the meaning.

Decodex is a semantic code interpretation tool that transforms parsed program structures into clear human language, with a core engine that does not depend on a generative AI model.

[Product Overview](docs/PRODUCT_OVERVIEW.md) · [Technical Overview](docs/TECHNICAL_OVERVIEW.md) · [Architecture Diagram](assets/architecture-overview.svg) · [Product Status](docs/PRODUCT_STATUS.md) · [Roadmap](docs/ROADMAP.md)

</div>

---

## What is Decodex?

Code is how software is built. Understanding what code is doing should not require every reader to already be fluent in its syntax.

Decodex takes a parser based approach to code understanding. It analyses the structure of source code, maps that structure into a unified representation, and renders semantic explanations in human languages.

The core interpretation process is independent of generative AI. An optional Gemini based support feature is available separately.

## See Decodex in action

This section is refreshed automatically when product demonstration videos are uploaded or linked.

<!-- AUTO-GENERATED: DEMONSTRATIONS START -->
<table>
<tr><td><p><a href="https://drive.google.com/file/d/FILE_ID/view">Product walkthrough</a><br><sub>Product demonstration. Add a thumbnail at media/images/video-thumbnails/product-walkthrough.jpg.</sub></p></td></tr>
</table>
<!-- AUTO-GENERATED: DEMONSTRATIONS END -->

## Product screenshots

Genuine product screenshots will appear here as they are added to the media folders.

<!-- AUTO-GENERATED: IMAGES START -->
_Product screenshots will appear here as they are uploaded._
<!-- AUTO-GENERATED: IMAGES END -->

## What the technology does

**Parse.** Source code is analysed with Web Tree sitter grammars.

**Normalise.** Language specific syntax is mapped into a unified internal representation.

**Interpret.** Semantic visitor rules convert the representation into meaningful blocks.

**Localise.** Locale dictionaries render explanations in 23 human languages currently declared by the core engine.

**Transform and export.** The engine also contains code emitters and export formats for supported workflows.

These capabilities are described in more detail in the [Technical Overview](docs/TECHNICAL_OVERVIEW.md). The exact combinations exposed through the extension are narrower than the full set of engine modules, so we publish only verified end to end capabilities.

## Built as a product, not just an idea

The private Decodex codebase contains the VS Code extension, a dedicated semantic engine, a hosted platform backend, a SaaS web application and an administrative dashboard. The backend includes account, licensing, usage and billing services, as well as payment adapter implementations for Stripe, Paystack and Flutterwave.

Decodex is being prepared for a public beta. The current focus is semantic accuracy, API reliability, security hardening, end to end validation and final release preparation. The presence of implementation code is not presented as proof of live production readiness.

See the [verified product status](docs/PRODUCT_STATUS.md) for the distinction between implemented code, test evidence and work that still needs runtime verification.

## Explore the project

| Resource | What it covers |
|---|---|
| [Product Overview](docs/PRODUCT_OVERVIEW.md) | The problem, product proposition and potential early users |
| [Technical Overview](docs/TECHNICAL_OVERVIEW.md) | Architecture and semantic interpretation pipeline |
| [Product Status](docs/PRODUCT_STATUS.md) | What exists, what has test evidence and what remains to verify |
| [Roadmap](docs/ROADMAP.md) | The next product and release milestones |
| [Media Guide](media/README.md) | How to add screenshots, recordings and external demonstrations |

## About this repository

This is the public product presentation and evidence repository for Decodex. The application source code remains in a separate private repository. This showcase contains selected product information and approved media, not proprietary implementation code, credentials or private operational details.

**Founder and maintainer:** Oyewole Favour  
**Product:** Decodex  
**Primary experience:** Visual Studio Code extension with supporting web platform

<div align="center">

*Making code easier to understand, one structure at a time.*

</div>
