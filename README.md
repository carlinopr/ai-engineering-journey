# AI Engineering Journey

My hands-on path from C# developer to AI engineer. Each week adds a working deliverable to this repo.

## Progress

| Week | Focus | Deliverable | Status |
|------|-------|-------------|--------|
| 1 | Dev setup | Repo with README and hello-world script | 🚧 |
| 2 | Python for C# developers | Async CLI tool that calls a public API | ⬜ |
| 3 | Testing and code quality | Tested module with passing CI | ⬜ |
| 4 | FastAPI | Service with 3 endpoints and tests | ⬜ |
| 5 | Data tools | Notebook analyzing a public dataset | ⬜ |

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12+.

```bash
uv sync            # create .venv and install dependencies
uv run src/hello.py
uv run jupyter lab # open notebooks
```

## Layout

```
src/        Python source
notebooks/  Jupyter notebooks
```
