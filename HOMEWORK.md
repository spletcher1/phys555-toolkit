# Class 2 Homework — Claude Code Basics

**The goal: learn the basics of coding with Claude — how to
specify what you want, let Claude write the code, and verify what it
gives you.**

**Start in class (Jan 20) if you finish the follow-along early.
Problems 1 and 2 are required homework for everyone — pushed to your repo
before class on Monday, February 1.** Questions → Ask (email/Slack).

In the follow-along, Claude Code was read-only (one approved summary
aside). Now we will let it **edit files inside this project**. 

## The process — every problem, every prompt

1. **SPECIFY** — write what the code must do before you ask for it:
   inputs → outputs → *what should fail, and how*.
2. **GENERATE** — give Claude Code the specification. One module per prompt.
3. **VERIFY** — Read the code . Run it. Then convince
   yourself the output is actually correct — how you do that is up
   to you.
4. **COMMIT** — your revisions to Github.  Include a comment that describes what you did and why. 
  (Terminal or a GUI client — GitHub Desktop,
   GitKraken — the history Git records is identical.)

**The standing rule (for now): never commit code you cannot explain.**

---

## Problem 1 — Modules

**Goal:** when you finish, your project has a `src/` folder holding
three small Python files. Each file contains one *function* — a named
group of code that takes something in and hands something back — and each
does exactly one job: load the data, summarize it, or compute survival
curves. Claude will write them; **you need to verify each one before asking for
the next.**

> **Why this problem:** small, single-purpose modules are the unit of
> trustworthy software. Each can be specified, run, and verified alone.
> Writing the specification is a real skill: a precise behavior contract is vital to
> AI coding. Lazy prompt -> bad module.

**Background:** A *module* is just a `.py` file holding code
meant to be reused. A *function* is the core inside of it. Values go
in (they are called **arguments**), a result comes out (called the **return value**).
A good specification for Claude often answers four questions:

1. What is the function called, and what file does it live in?
2. What goes in? (how many arguments, and what kind of thing each is)
3. What comes out? (what kind of thing, in what form (e.g. columns/shape)).
4. What should happen when the input or output is bad?

### File 1 of 3 — `src/loader.py`

*The goal:* read the data file off disk and hand back a clean table.

- **In:** the path to a CSV file, as text — e.g. `"data/lifespans.csv"`
- **Out:** a pandas DataFrame (a table in memory) containing the six
  columns described in `data/README.md`
- **On bad input:** if any required column (`fly_id, diet, sex, vial,
  lifespan_days, status`) is missing, raise a `ValueError` that *names
  the missing columns*. Rows with `lifespan_days <= 0` are removed,
  and the function reports how many it removed.
- **Demo:** the file ends with a small demo so that
  `uv run python src/loader.py` shows it working on the class data.

Here is an example of the kind of prompt that works — adapt it, don't
just copy it:

> Create src/loader.py containing a function load_lifespans(path)
> that reads a CSV with pandas and returns a DataFrame. It must check
> that the columns fly_id, diet, sex, vial, lifespan_days, status are
> all present and raise ValueError naming any that are missing. It
> should drop rows where lifespan_days <= 0 and print how many it
> dropped. Add a demo that will run from the command line that reads
> data/lifespans.csv and prints the first five rows and the row count.

Notice what makes it work: it names the file, the function, the
input, the output, the failure behavior, and the demo. 

### File 2 of 3 — `src/summaries.py`

*The goal:* turn the big table into a small one — one row per group.

- **In:** a DataFrame (the one your loader returns), plus a second
  argument naming the column to group by — `"diet"` by default, but
  `"sex"` must work too
- **Out:** a small DataFrame with one row per group and columns for
  n (how many flies), median, mean, and max lifespan
- **On bad input:** a grouping column that doesn't exist in the table
  should produce a clear error naming it

**You write this prompt yourself** — answer the four questions.
Hints — before you send it, check that your prompt:

- names the file (`src/summaries.py`) and the function
  (`lifespan_summary`)
- says what the two arguments are — and that the second one has
  `"diet"` as its default value
- describes the returned table column by column, so Claude doesn't
  have to guess what "summary" means to you
- says what should happen when the grouping column doesn't exist
- asks for the demo, so
  `uv run python src/summaries.py` shows it working

### File 3 of 3 — `src/survival.py`

*The goal:* compute, for each group, the fraction of flies still alive
at each age — the numbers behind a survival curve using the code already produced.

- **In:** a DataFrame plus the grouping column name (default `"diet"`)
- **Out:** a tidy DataFrame with three columns — `group`, `day`,
  `fraction_alive` — where every group starts at 1.0 on day 0
- **Detail that matters:** only flies whose death was observed
  (`status == 1`) are counted; the code should carry a comment saying
  why censored flies are excluded
- **Demo:** same pattern — `uv run python src/survival.py` shows a few
  rows

**Your prompt again.** Four questions.

**Verify each module's output before moving on** — how is up to you;
the only requirement is independent evidence that the numbers are
right. **Commit each module separately.**

---

## Problem 2 — The script

**Goal:** Create one command that runs your whole analysis start to finish —
reads the data, writes a summary table and a survival plot into a
results folder, and prints a three-line summary — so that anyone
(including you, months from now) can reproduce everything without
opening a notebook.

> **Why this problem:** Build a complex task from a series of testable smaller ones.

**Background: ** Here is a command
that the finished script must support:

```bash
uv run python report.py data/lifespans.csv --by diet --out results/
```

Everything after `report.py` is an **argument** — information handed
to the program at launch, like setting the dials on an instrument
before pressing start:

- `data/lifespans.csv` is a *positional* argument: the data file to
  analyze. Point it at a different CSV and the same script analyzes
  different data — no code edits.
- `--by diet` is a *named option*: which column to group by. `--by
  sex` must work too.
- `--out results/` is another named option: where to put the outputs.

Python programs read these with a standard library module called
`argparse` — tell Claude to use it, and to give `--by` and `--out`
sensible defaults (`diet` and `results/`) so the command also works
with no options at all.

**What the script must do** (this is your spec — turn it into a
prompt):

- **In:** the three arguments above
- **Out:** `results/summary.csv` (the Problem 1 summary table) and
  `results/survival.png` (survival curves with labeled axes, a title,
  and a legend), plus three printed lines — e.g. flies analyzed,
  groups compared, and the median lifespan of each
- **Uses your Problem 1 modules via `import`** — no copied code. If a
  fix is ever needed, it happens in one place.
- **On bad input:** a wrong column name (`--by diett`) must produce
  one clear, honest sentence — not a traceback

**Verify:** run it; open both outputs; then break it on purpose.
`results/` is already in `.gitignore` — confirm `git status` stays
clean after a run. Commit.

---

## Optional problems

- Create survival curves stratified by sex within each diet
- Bootstrap 95% CI for the AL-vs-DR difference in median lifespan
- A `--style` flag that changes the look of the plot

---

## Assignment Details

- Repo with your code files pushed to Github before the Feb 1 class. We will also look at the commit history
  and associated messages that say what was done.

Why this all matters: in the Feb 1–5 classes you will build a working
neural network exactly this way — module by module, into this same
project structure, with you as the reviewer.
