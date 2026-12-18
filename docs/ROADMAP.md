# Decodex Roadmap

This roadmap is a working sequence based on repository inspection and the founder's stated priorities. It does not imply that work is complete or assign unconfirmed delivery dates.

## 1. Finish core product accuracy

Refine semantic rules where the engine currently makes assumptions that are not supported by the parsed structure. Add representative fixtures and regression tests for each corrected case.

## 2. Confirm feature scope

Reconcile the core engine's language mappings with the source languages and target languages exposed by the VS Code commands. Publish only combinations that have been tested end to end.

Confirm the remaining scope of the transcription capability and decide whether it belongs in the first public beta.

## 3. Strengthen platform reliability

Review the specific API endpoints identified by the founder. Verify authentication, authorisation, entitlement checks, validation, rate limiting, error handling and logging.

## 4. Validate billing and subscriptions

Run sandbox and controlled end to end tests for each payment provider that will be enabled. Verify checkout, webhook authenticity, duplicate event handling, subscription state changes, cancellation, renewal, expiry and user entitlement synchronisation.

## 5. Prepare controlled evaluation access

Define a time limited reviewer access method that does not weaken normal subscription enforcement or expose administrative capabilities. Revoke or expire the access after evaluation.

## 6. Complete release preparation

Build and package the extension from a clean environment. Verify marketplace metadata, privacy and support information, hosted application configuration and rollback procedures.

## 7. Public beta and learning

Release to a controlled audience, observe actual usage, interview early users and prioritise improvements based on evidence rather than assumptions.

## 8. Commercial validation

Test initial user segments, pricing assumptions, onboarding and retention. Track activation and repeat use, not only downloads or sign ups.
