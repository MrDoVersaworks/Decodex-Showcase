# Decodex Product Overview

## The idea

Decodex is a developer tool designed to make the structure and meaning of source code easier to understand. It converts parsed programming language structures into readable explanations in natural languages. It also includes a code to code transformation path for language combinations supported by its local emitters.

The product is built around a simple distinction: understanding program structure should not depend entirely on a generative AI service being available.

## The problem

Source code is precise for machines and experienced developers, but can be difficult to interpret for beginners, students, people learning an unfamiliar language, and developers entering an unfamiliar codebase. Generative AI can help explain code, but its availability and output depend on an external model and service.

Decodex explores a complementary approach. It uses parser derived program structure and explicit semantic translation rules to produce explanations. Its core interpretation pipeline does not require a generative AI model.

## How it works

At a high level, the engine parses source code into a syntax tree, maps language specific syntax nodes into a unified internal representation, and renders semantic blocks using locale dictionaries and translation rules.

This creates a structured path from source code to a human readable explanation. The rendering is rule based, although accuracy and completeness still depend on parser coverage, normalizer mappings, semantic rules and the source input. Decodex should not be described as perfect understanding of every possible program.

## Product experience

The private repository contains a Visual Studio Code extension with commands for semantic translation and code transformation, an editor dashboard, batch transformation, privacy information, support tickets and an optional AI support experience.

The extension's core engine is separate from its hosted account and subscription services. Supporting web applications provide account, pricing and administrative experiences.

## AI is optional, not the core interpreter

The optional AI Support feature uses a Bring Your Own Key approach for Gemini assistance. The source describes the user's key being used in a direct request to Google's Gemini API. This feature is separate from the local parser based semantic translation pipeline.

Decodex is best described as a semantic code interpretation tool that can complement AI coding tools, rather than an AI code assistant or a replacement for generative AI.

## Potential early users

1. People learning programming and self taught developers.
2. Computer science and software engineering students.
3. Developers reading unfamiliar code or learning an unfamiliar language.
4. Educators and technical mentors who need another way to explain code structure.

These are customer hypotheses, not verified customer segments. The first commercial segment should be selected through interviews, observed usage and willingness to pay testing.

## Product stage

Decodex is a functioning product under active preparation for a public beta. The core engine, extension commands and substantial supporting platform code are present in the private repository. Remaining work includes validating end to end behaviour, refining semantic assumptions, completing outstanding product work and strengthening the hosted platform before a wider release.

The exact release status is tracked in [Product Status](PRODUCT_STATUS.md). Code being present is not, by itself, proof that a feature has passed release testing.
