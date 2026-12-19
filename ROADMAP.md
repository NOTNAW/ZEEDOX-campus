# Product roadmap

Statuses describe repository evidence, not aspirations. Scope is intentionally delivered in small milestones.

| Milestone | Status | Scope |
| --- | --- | --- |
| 0. Engineering foundation | PARTIALLY IMPLEMENTED | Product boundaries, architecture/security notes, status tracker, static setup, and baseline checks. |
| 1. Platform shell | PARTIALLY IMPLEMENTED | Responsive learning dashboard, full navigation, search, local theme/language preferences. No account or server-backed profile. |
| 2. Student tools | PARTIALLY IMPLEMENTED | Local planner, notes, lesson completion, assignment tracker, attendance calculator, user-created flashcards, and a short quiz. Timetable, attendance history by term, and richer assessment history remain planned. |
| 3. Optional AI | PLANNED | Server gateway, provider adapters, quotas, privacy controls, no-AI fallback. |
| 4. Career tools | PLANNED | Career roadmaps, resume/portfolio, sourced opportunities, interviews, skill evidence. |
| 5. Projects and community | PLANNED | Team projects, community, messaging, notifications, moderation. |
| 6. Marketplace | PLANNED | Original/licensed content and test-only payment adapter. |
| 7. Institution workflows | PLANNED | Teacher and institution workflows with tenant isolation. |
| 8. Employer and plugin APIs | PLANNED | Permissioned employer workflows and plugin/API foundations. |
| 9. Readiness | PLANNED | Security, accessibility, performance, backup/restore, deployment review. |
| 10. Release | PLANNED | Release docs and consent-respecting feedback/analytics. |

## Next steps

Choose and document the server/data architecture before adding accounts or storing student records. Then deliver authenticated profiles and privacy controls with server-enforced authorization. Add persistence only alongside ownership checks, export/deletion design, migrations, and tests. Keep integrations optional, sourced, and verified; do not add paid services without approval.
