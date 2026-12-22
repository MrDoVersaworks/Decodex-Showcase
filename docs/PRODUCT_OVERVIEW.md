# Decodex Product Overview

## Understand code beyond its syntax

Decodex is a code interpretation and transformation product designed to make software logic easier to understand. It analyses source-code structure and turns that structure into readable explanations in natural languages.

Its central idea is simple: people should have another way to understand what a program does, without needing to become fluent in every programming language or depend entirely on a generative AI service.

## The problem

Source code is precise, but its meaning is not always immediately accessible. Beginners encounter unfamiliar syntax. Students need to connect language constructs with their underlying logic. Developers entering an unfamiliar codebase must work through structures and conventions before they can understand how its parts behave.

Generative AI can provide useful explanations, but it introduces a dependency on an external model and can produce answers that are difficult to trace back to the program's actual structure.

Decodex approaches the problem through parser-based semantic interpretation. It works from the structure of the source itself and applies explicit interpretation rules to produce human-readable explanations.

## The Decodex approach

The engine parses source code into a Tree-sitter syntax tree, maps language-specific structures into a Unified Semantic AST (USAST), and interprets that representation through semantic visitor rules and locale dictionaries.

This gives Decodex a structured interpretation pipeline rather than relying on a model to infer the program's meaning from raw text.

The product also includes code transformation workflows. The core repository currently registers 30 normalizer configurations and 30 code emitters. These are configured language and format pathways, not a guarantee of equal semantic coverage for every possible source/target pair.

## The product experience

The primary experience is a Visual Studio Code extension. It brings semantic interpretation and code transformation into the developer's editor.

The current batch-transpilation command discovers JavaScript, TypeScript and Python source files and offers 30 configured target languages/formats. The editor's semantic viewport maps a broader set of VS Code language IDs to normalizers and attempts to load the corresponding Tree-sitter grammar dynamically.

The wider product ecosystem includes a hosted platform backend, account and subscription services, a SaaS application and an administrative dashboard.

An optional Gemini-powered support feature adds AI assistance without making generative AI a dependency of the core semantic interpreter.

## Language coverage

Decodex keeps two separate language dimensions:

- **23 human-language locales** are bundled as translation dictionaries for semantic explanations.
- **30 code-generation targets** are registered in the core engine through normalizer configurations and emitter modules.

See the [Technical Overview](TECHNICAL_OVERVIEW.md) for the complete lists and the current batch-input boundary.

## Who Decodex serves

Decodex is designed for a broad range of people who work with or are learning software:

- People learning to program and self-taught developers.
- Computer science and software engineering students.
- Developers exploring unfamiliar codebases or programming languages.
- Educators and technical mentors explaining software concepts.

## Product stage

Decodex is a functioning product progressing toward public beta. The core interpretation experience and supporting platform components are implemented. Product development continues to expand semantic coverage, improve interpretation quality, strengthen platform reliability and prepare the wider platform for release.
