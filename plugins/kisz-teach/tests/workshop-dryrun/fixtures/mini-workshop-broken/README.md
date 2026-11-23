# Mini workshop: chunking a text

A two-notebook workshop that shows how a text is cut into chunks.

## Prerequisites

You do not need Python on your machine; everything runs in the browser. Follow [workshop-getting-started](https://github.com/aihpi/workshop-getting-started) for `git`.

## Quick start

1. Clone this repository and change into it: `git clone __REPO_URL__ mini-workshop-broken && cd mini-workshop-broken`
2. Copy `.env.example` to `.env` and add your `MODEL_API_KEY`; the notebooks need it.
3. Install the dependencies: `uv sync`
4. Open the first notebook: `uv run marimo run notebooks/chunking.py`
5. Open the second notebook: `uv run marimo run notebooks/chunk_check.py`

Both notebooks show "expected output reached: 3 chunks" at the end.
