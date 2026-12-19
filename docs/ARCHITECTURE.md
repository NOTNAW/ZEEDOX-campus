# Architecture foundation

## Current implementation

The first milestone is a dependency-free static app: semantic HTML, CSS design tokens, and a small JavaScript controller. Python's standard-library HTTP server serves it locally. There is no API, database, external service, analytics, or account system. Theme/language preferences are stored in browser local storage only.

## Direction

Keep a modular monolith as the default when backend work begins. Separate identity/access, learning tools, career, community, and institution modules behind clear internal boundaries. Define ownership and role checks on every server operation. Add migrations and integration tests with persisted data. Provider integrations should sit behind optional adapters with timeouts, quotas, provenance, and safe fallback behavior.

Do not execute learner-submitted code in the application process. Any future execution service requires a separately reviewed isolation boundary and resource limits. Do not adopt microservices, Kubernetes, paid infrastructure, or external providers without a concrete need and explicit cost approval.

## Localization and time

User-visible shell strings are keyed in locale dictionaries for English (`en`), Hindi (`hi`), and Gujarati (`gu`). Future modules should use the same message-key pattern instead of scattering copy. Use locale-aware date, time-zone, and currency formatting when those features are implemented. Plan for right-to-left layout before adding RTL languages.
