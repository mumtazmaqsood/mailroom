# AGENTS.md: Mail Room Project

This file tells any AI coding agent (Claude Code, OpenCode, Codex, and others) what it
needs to know before it touches this project. Read all of it first.

---

## 1. What this project is

A **learning project**. The learner is working through **Programming Fundamentals**
(The AI Agent Factory, Chapter 13):
<https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals>

The program itself is a **mail room tracker**: a small Python program that keeps a
record of mail items (letters and parcels) that arrive for people, and answers simple
questions about them (who has mail waiting, how many parcels, what is heaviest, and so on).

The goal is **learning, not shipping**. Readable, simple code that the learner fully
understands is always better than clever or "professional" code.

---

## 2. Where the learner is right now

**Completed: Chapter 13, up to and including Lesson 13.7 (Lists and dictionaries).**

> Update this line whenever the learner finishes a new lesson. Then move the matching
> concepts from section 4 into section 3.

---

## 3. Concepts the learner already knows (allowed freely)

Use **only** these unless section 5 says otherwise.

| Lesson | Concepts |
|---|---|
| 13.1 You read, the agent writes | strings, lists with `[]`, indexing from 0, variables with `=`, `print()`, comments with `#`, predicting output |
| 13.2 The workbench | `uv run`, type checker (Pyright, strict), linter (ruff), git: `status`, `diff`, `log`, `add`, `commit`, `switch -c`, `tag` |
| 13.3 Values, types, variables | `str`, `int`, `float` (never for money), `bool` (`True`/`False`), `None`; type labels (`count: int = 0`); text vs number with `+`; `int()` on text; `ValueError`, `TypeError`; money stored as whole cents (`int`) |
| 13.4 Decisions and repetition | `if` / `else`, indentation blocks, `==`, `>`, `>=`, `<`, `<=`; `for` loops over a list; filtering with `if` inside a loop; list comprehension `[x for x in xs if cond]` |
| 13.5 Two conditions, empty values, while | `and`, `or`, `not`; empty values (`""`, `None`, `0`) and the `or` default idiom; `while` loops with a line that changes the condition (`page += 1`) |
| 13.6 Functions | `def` with parameter and return type hints (`def f(x: int) -> int:`); parameters vs arguments; `return`; pure, deterministic functions; `assert` (`AssertionError`) |
| 13.7 Lists and dictionaries | `len()`, list indexing; dict literals, `d["key"]`, `d.get(key, default)`; `KeyError`, `IndexError`; records as dicts (a list of dicts); `sorted()` with `key=` (a `lambda`) and `reverse=True`; how text sorts differently from numbers |

---

## 4. Concepts NOT yet taught (do not use without the rule in section 5)

Coming next in the course: reading text from a file (13.8), dates (13.9), reading errors
(13.10), tests first with the TDG loop (13.11).

Not yet taught at all, so avoid:

- `try` / `except` / `raise`
- `import` of any module (`datetime`, `json`, `pathlib`, `random`, and so on)
- `with open(...)` and any file reading or writing
- classes, `@dataclass`, `TypedDict`, `Enum`
- f-strings (`f"..."`): use `+` with `str()` for now
- `if __name__ == "__main__":`
- `elif`, `match`, `break`, `continue`
- dict methods beyond `.get()` (`.items()`, `.keys()`, `.values()`, `.update()`, `.pop()`)
- list methods beyond what 13.7 shows (`.append()`, `.sort()`, `.pop()`): ask first
- `*args`, `**kwargs`, decorators, generators, `yield`, `async`
- union types in hints (`int | None`), `Optional`, `Any`
- pytest and test files (wait for 13.11)

---

## 5. The new-concept rule (important)

Sometimes a new concept is genuinely needed. When it is:

1. **Stop and explain it first**, before or alongside the code: what it is, one tiny
   example, and why the simpler known concepts are not enough here.
2. Keep the explanation beginner-level: short sentences, one idea at a time.
3. Mark it in the code with a comment: `# NEW CONCEPT: <name>, see AGENTS.md section 8`.
4. Add a row to the **Concepts introduced early** log in section 8.

Prefer a slightly longer solution using known concepts over a shorter one that needs a
new concept.

---

## 6. How we work: PRIMM-AI+

The course teaches with **PRIMM-AI+**. Agents must support it, not skip it.

1. **Predict**: before running any code, the learner says what it will do.
2. **Run**: run it and see the real output.
3. **Investigate**: compare the prediction with the output and ask *why*.
4. **Modify**: change one thing, predict again, run again.
5. **Make**: the learner writes a specification of their own version, the agent builds
   it, and the learner verifies it.

Rules for the agent:

- **Predict before you run, every time.** When you show new code, ask the learner to
  predict the output before you (or they) run it. Do not reveal the output first.
- Make **small steps**: one function or one feature at a time.
- After writing code, explain it line by line in plain words when asked.
- The learner reads and owns every line. Never add code the learner has not seen.
- When something breaks, show the error and help the learner read it. Do not just
  silently fix it.

---

## 7. Tooling and commands

- **Python 3.15** (pinned in `.python-version`), managed by **uv**.
- **Pyright** in **strict** mode (configured in `pyproject.toml`).
- **ruff** for linting and formatting.
- Dev tools are in the `dev` dependency group; `uv sync` installs them.

```powershell
uv run python main.py      # run the program
uv run pyright             # type check (must show 0 errors)
uv run ruff check          # lint
uv run ruff format         # format the code
```

Before every commit, all three checks must pass: the program runs, `pyright` shows 0
errors, `ruff check` passes.

### Code style

- **Every** variable and function gets a type label (strict Pyright needs them).
  Examples: `count: int = 0`, `names: list[str] = []`,
  `item: dict[str, str] = {...}`, `def total(items: list[dict[str, int]]) -> int:`.
- Money is always whole cents as `int`, never `float`.
- Weights are whole grams as `int`.
- Small, pure functions with clear names. Use `assert` lines to check function results
  (the learner knows `assert` from 13.6).
- Comments explain *why*, in simple English.
- Keep all code in `main.py` until the learner learns imports.

### Records and type hints (a known limit)

A strict-typed dict holds one value type, for example `dict[str, str]`. Until the learner
learns union types or classes, keep each record's values a single type. For example,
store everything as text, or keep numbers in a separate dict. If mixed types become
really necessary, use the new-concept rule in section 5.

### Environment note (Windows, Claude desktop app)

Inside the Claude desktop app, uv cannot install Python into
`C:\Users\HP\AppData\Roaming\uv\python` because the app redirects writes under AppData.
Python 3.15 was installed with:

```powershell
$env:UV_PYTHON_INSTALL_DIR = "C:\Users\HP\.local\uv-python"; uv python install 3.15
```

In a normal terminal, plain `uv` commands work as usual.

---

## 8. Concepts introduced early (log)

| Date | Concept | Where used | Explained? |
|---|---|---|---|
| none yet | | | |

---

## 9. Git and GitHub

- Repository: <https://github.com/mumtazmaqsood/mailroom> (private).
- Main branch: `main`.
- Small commits with clear messages saying *what* and *why*
  (for example `add function to count parcels per person`).
- Run all checks (section 7) before committing.
- Never commit `.venv/` or secrets. `.gitignore` already handles `.venv`.
- Commit or push only when the learner asks.

---

## 10. Project roadmap (draft, adjust with the learner)

Each step uses only concepts known at that point.

1. **Mail items as records**: a list of dicts, each with recipient, kind
   (`letter` or `parcel`), and status. Print them. *(13.7)*
2. **Questions about the mail**: count items per person, filter parcels, find who has
   mail waiting. *(13.4 to 13.7)*
3. **Sorting**: sort items by recipient name or by weight. *(13.7)*
4. **Load mail from a text file**: *(after 13.8)*
5. **Arrival dates and "waiting too long" alerts**: *(after 13.9)*
6. **Tests first with TDG**: *(after 13.11)*

---

## 11. Files

| File | Purpose |
|---|---|
| `main.py` | The program (all code lives here for now) |
| `AGENTS.md` | This file: the agent's briefing |
| `CLAUDE.md` | Points Claude Code to this file |
| `README.md` | Short human-facing description |
| `pyproject.toml` | Project settings, dev tools, Pyright config |
| `.python-version` | Pins Python 3.15 |
| `uv.lock` | Exact versions of the dev tools |
