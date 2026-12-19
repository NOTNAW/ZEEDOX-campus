# ZEEDOX Campus

**Learn. Build. Grow. Succeed.**

ZEEDOX Campus is an early-stage learning and professional-growth platform. This repository currently delivers a static, responsive product shell and a documented foundation. It does not yet provide accounts, cloud data, AI, verified opportunities, or the broader product modules in the roadmap.

## Run locally

Requirements: Python 3.10+ (no third-party packages). From this directory:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open <http://127.0.0.1:8000>. Stop with Ctrl+C. The UI stores only theme and language preferences in this browser's local storage. No data is sent to a server.

## Checks

```sh
python3 -m unittest discover -s tests -v
```

See [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md), [ROADMAP.md](ROADMAP.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), and [docs/SECURITY.md](docs/SECURITY.md) for scope and limitations.
