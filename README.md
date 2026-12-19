# ZEEDOX Campus

**Learn. Build. Grow. Succeed.**

ZEEDOX Campus is an early-stage, local-first learning workspace. It includes a subject library, authored starter lessons, chapter outlines, a study planner, personal notes, a short practice quiz, learning progress, saved subjects, and career learning sequences. It does not provide accounts, cloud sync, AI, verified opportunities, or server persistence.

## Run locally

Requirements: Python 3.10+ (no third-party packages). From this directory:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open <http://127.0.0.1:8000>. Stop with Ctrl+C. Study notes, tasks, quiz attempts, saved subjects, lesson completion, and display preferences are stored in this browser only. Use Settings to export or delete local study data. Clearing browser data also removes it. Do not store sensitive information here. No data is sent to a server.

Five original starter lessons are currently available: Python, HTML & CSS, SQL, professional communication, and financial literacy. Other catalog entries are syllabus outlines and are clearly identified as planned content.

## Checks

```sh
python3 -m unittest discover -s tests -v
```

See [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md), [ROADMAP.md](ROADMAP.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), and [docs/SECURITY.md](docs/SECURITY.md) for scope and limitations.
