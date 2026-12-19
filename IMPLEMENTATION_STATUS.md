# Implementation status

## Current milestone: 2 and student tools

**Status: PARTIALLY IMPLEMENTED.** The repository contains a browser-local learning workspace: searchable catalog of 21 subjects, 5 original starter lessons, local lesson completion/bookmarks, planner tasks, assignment tracking with status and deadlines, attendance percentage calculation, user-created flashcards with review counts, notes, a six-question knowledge check, career sequences, and local data export/deletion. This is not a production platform and has no accounts, server authorization, cloud persistence, AI provider, sourced opportunities, or community services.

### Verified in this change

- `python3 -m unittest discover -s tests -v` — passed (3 tests).
- `node --check app.js` and `node --check subjects.js` — passed.
- Headless Chromium workflow — passed: dashboard render, 21 catalog entries, subject search, Python lesson opening and completion persistence, planner task creation, note persistence, and quiz feedback.
- Headless Chromium student-tools workflow — passed: assignment creation/status persistence, attendance rejects present > held and calculates 6/8 as 75%, flashcard creation/reveal/remembered count persistence.
- Assignment and flashcard refinement workflow — passed: assignment status filter updates immediately, edit persists, and a two-card review session records “review”/“remembered” responses and completes.
- `python3 -m unittest discover -s tests -v` — passed (4 tests).
- `git diff --check` — passed.

### Known limitations and risks

- All study data uses browser local storage and is accessible to anyone using the same browser profile. It is not suitable for sensitive data or shared devices.
- Planner, assignments, attendance, flashcards, quiz/history, and notes are local-only; no multi-device persistence, account backup, or server validation exists. Flashcards use simple user-reported review counts, not a spaced-repetition schedule.
- AI, community, projects, and sourced opportunities are explicitly unavailable. Additional subject entries have outlines only.
- No server, authentication, authorization, database, or deployment configuration exists.
- Subject localization selector stores a preference; interface translations are not implemented in this build.
- Responsive and semantic accessibility received a source-level pass; assistive technology testing remains outstanding.

### Next

Author additional lessons and assessments. Before supporting accounts or student records, define the backend and data model, server-side authorization, consent, export/deletion, migrations, and multi-user tests.
