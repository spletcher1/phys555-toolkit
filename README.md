# Phys 555 Toolkit — Your First Working Project

This is the starter project for the hands-on session on **January 20**.
By the end of class, you will have this project running on your own
machine, with every tool in the course toolchain touched once:

**Cursor → uv → Python → Jupyter → Git → GitHub → Claude Code**

## Quick start (we will do this together in class)

```bash
# 1. Open this folder in Cursor, then open the built-in terminal
#    (View -> Terminal). Make sure the terminal prompt shows this
#    project's folder name.

# 2. Build the project environment from the dependency list
uv sync

# 3. Run the environment check
uv run python scripts/check_environment.py

# 4. The check will report missing packages ON PURPOSE.
#    Add them (the script prints the exact command):
uv add pandas matplotlib

# 5. Run the check again — everything should be green
uv run python scripts/check_environment.py
```

Then work through `notebooks/01_notebook_basics.ipynb`, followed by `notebooks/02_first_plot.ipynb`, select the kernel from this
project's `.venv`, and run the cells.

## Project structure

```
phys555-toolkit/
├── README.md                      <- you are here
├── pyproject.toml                 <- the project's "reagent list"
├── .gitignore                     <- what Git should never track
├── HOMEWORK.md                    <- the homework: Claude Code basics
├── scripts/
│   └── check_environment.py       <- verifies Python + packages
├── notebooks/
│   └── 01_notebook_basics.ipynb   <- guided tour of Jupyter
│   └── 02_first_plot.ipynb        <- the plot you will push
├── data/
    └── lifespans.csv              <- fly lifespans, AL vs DR (see data/README.md)
```

A few things are created on your machine and are *not* part of this
repository:

- `.venv/` — the installed environment (the "stocked freezer").
  Rebuilt anytime with `uv sync`. Never committed.
- `uv.lock` — the exact resolved package versions ("lot numbers").
  This one *is* committed: it is what makes the project reproducible.

## The rules of the road

1. **You** run the code. An AI agent may write it, but execution,
   inspection, and interpretation stay with the scientist.
2. **Commit after every working state.** A commit is a named
   checkpoint you can always return to.
3. **Never commit** data you can't share, credentials, `.venv/`, or
   anything you haven't looked at.

## What you will submit

The URL of your pushed copy of this repository on GitHub (Canvas,
by end of day January 20).

## Finished early?

Open **`HOMEWORK.md`** — the challenge notebook and the
Claude-builds-it homework (required, due before the February 1 class)
start right where the follow-along ends.
