# Class 2 Homework — Claude Code Basics

**The goal is simple: learn the basics of coding with Claude — how to
specify what you want, let Claude write the code, and verify what it
gives you.**

**Start in class (Jan 20) if you finish the follow-along early.
Problems 1–3 are required homework for everyone — pushed to your repo
before class on Monday, February 1.** The Challenge Notebook is the
in-class starting point. Questions → the course Slack.

In the follow-along, Claude Code was read-only (one approved summary
aside). Here it graduates: let it **edit files inside this project**. That changes your job, not
just Claude's — *you are no longer the typist; you are the reviewer.*

## The loop — every problem, every prompt

1. **SPECIFY** — write what the code must do before you ask for it:
   inputs → outputs → *what should fail, and how*.
2. **GENERATE** — give Claude Code the spec. One module per prompt.
3. **VERIFY** — read the diff before accepting. Run it. Then convince
   yourself the output is actually correct — how you do that is up
   to you.
4. **COMMIT** — the message says what you asked for and how you
   checked the result. (Terminal or a GUI client — GitHub Desktop,
   GitKraken — the history Git records is identical.)

**The standing rule: never commit code you cannot explain.**
In class, you may be asked to explain any line in your repo.

---

## In class — The Challenge Notebook *(Claude stays read-only)*

> **Why start here:** before you supervise an AI that writes code, write
> some yourself. You can only review well what you have felt yourself do
> at small scale — and this is your "before" picture for the problems
> that follow.

Build `notebooks/03_my_analysis.ipynb` from scratch — **you type the
code**; you may ask Claude Code questions, but it writes nothing.

- A markdown cell stating the question you're asking of `data/lifespans.csv`
- A summary table computed with pandas (n and median lifespan per group)
- One labeled figure (axes, units, title, legend)
- A markdown conclusion **plus one limitation or alternative
  explanation** of what you see
- *Restart & Run All* passes top to bottom → commit

## Problem 1 — The modules *(required)*

> **Why this problem:** small, single-purpose modules are the unit of
> trustworthy software — each can be specified, run, and verified alone.
> Writing the spec is the real skill: a precise behavior contract is to
> code what a well-designed experiment is to a hypothesis. Vague prompt,
> vague module.

Claude writes three single-purpose modules in `src/` — one prompt per
module, and **you verify each one before asking for the next**.
Specify each as a behavior contract; the specs below are the minimum —
tighten them as you see fit.

- **`src/loader.py`** — `load_lifespans(path)` returns a DataFrame.
  Raises `ValueError` *naming the missing columns* if any of
  `fly_id, diet, sex, vial, lifespan_days, status` are absent.
  Removes rows with `lifespan_days <= 0` and reports how many.
- **`src/summaries.py`** — `lifespan_summary(df, by="diet")` returns a
  DataFrame with n, median, mean, and max lifespan per group. Must
  also work with `by="sex"`.
- **`src/survival.py`** — `survival_curve(df, by="diet")` returns a
  tidy DataFrame with columns `group, day, fraction_alive`, starting
  at 1.0 on day 0. Uses deaths only (`status == 1`) — the code should
  carry a comment saying why.

Each module ends with a small demo under `if __name__ == "__main__":`
so that `uv run python src/loader.py` shows it working.

**Verify each module's output before moving on** — how is up to you;
the only requirement is independent evidence that the numbers are
right. **Commit each module separately.**

## Problem 2 — The script *(required)*

> **Why this problem:** an analysis you can rerun with one command is one
> anyone can reproduce — including you, six months from now. Importing
> your modules instead of copying code means a fix made once lands
> everywhere.

Have Claude compose your modules into a script at the project root:

```bash
uv run python report.py data/lifespans.csv --by diet --out results/
```

- Imports your Problem 1 modules — no copied code
- Writes `results/summary.csv` and `results/survival.png`
  (labeled axes, title, legend)
- Prints a three-line summary to the terminal
- A wrong column name (`--by diett`) must produce **one clear,
  honest sentence** — not a traceback

**Verify:** run it; open both outputs; then break it on purpose.
`results/` is already in `.gitignore` — confirm `git status` stays
clean after a run. Commit.

## Problem 3 — The project *(required)*

> **Why this problem:** tests are your positive and negative controls, run
> automatically every time anything changes. And the report draws the
> line that matters all term: the computation can be delegated; the
> interpretation — the Conclusions — cannot.

- `uv add pytest`, then have Claude write `tests/` to your spec —
  three tests minimum:
  1. `load_lifespans` raises `ValueError` on a CSV with a missing
     column (the test builds a bad CSV in a temp directory)
  2. `lifespan_summary` returns group counts you have verified
     independently
  3. every group's survival curve starts at `fraction_alive == 1.0`
- `uv run pytest` is green **before** you commit
- A report generator (extend `report.py` or add `make_report.py`)
  that writes `results/report.md`: title, date, the summary table, the
  figure, and a **Conclusions** section — *written by you, not
  Claude*: what the data show, and one limitation or alternative
  explanation
- A "How to use" section added to `README.md`

## Stretch menu *(optional — any number, in any order)*

- Survival curves stratified by sex within each diet
- Bootstrap 95% CI for the AL-vs-DR difference in median lifespan
- A `--style` flag that changes the look of the plot
- A data validator driven by the data dictionary in `data/README.md`
- Your own idea — pitch it on the course Slack first

---

## What "done" looks like

- Repo pushed before the Feb 1 class; the commit history shows the
  problems in order, with messages that say what was asked and how it
  was checked
- `uv run pytest` is green; `results/report.md` opens with the figure,
  the table, and *your* conclusions
- You can explain every line

Why this matters: in the Feb 1–5 classes you will build a working
neural network exactly this way — module by module, into this same
project structure, with you as the reviewer.
