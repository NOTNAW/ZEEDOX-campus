# Security and privacy baseline

## Current data handling

The static shell has no accounts or network calls. It stores only the chosen display theme and language in the current browser's local storage. Clearing site data removes those preferences. Do not enter sensitive student information into this prototype.

## Required before handling user data

- Enforce authorization on the server for each record and action; UI visibility is not authorization.
- Default profiles to private and require an explicit choice before sharing.
- Collect the minimum data needed. Define consent, inspection/correction, export, and deletion flows before building the Life Engine.
- Separate self-declared skills from verified evidence and preserve evidence provenance.
- Audit privileged administrative actions and isolate institution tenants.
- Use only authorized opportunity sources and licensed/original marketplace content; show source and verification/update dates.
- Keep secrets on the server. Never put credentials in frontend bundles or repository files.
- Do not execute untrusted student code in the application server.

This document is a development baseline, not a claim of legal compliance, security certification, payment escrow, or production readiness. Conduct threat modeling, dependency review, and professional privacy/legal review before launch.
