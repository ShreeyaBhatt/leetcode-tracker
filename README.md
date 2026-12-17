# LeetCode Tracker

A personal record of daily LeetCode problem solutions, organized by date,
programming language, and difficulty. The repository currently contains
**339 solution files**: **235 Python** files and **104 SQL** files.

## Purpose

This repository is used to build consistency through regular practice while
keeping a searchable history of completed solutions. Each submission is stored
as source code so the approach can be reviewed or reused later.

## Repository layout

The main folders represent months, and each solution is organized by completion
date and category:

```text
<Month>/
└── <day>-<month>/
    ├── Python/
    │   ├── Easy/
    │   ├── Medium/
    │   └── Hard/
    └── SQL/
        ├── Easy/
        ├── Medium/
        └── Hard/
```

For example:

```text
Sept/18-9/Python/Easy/P1.py
Sept/18-9/SQL/Medium/P176.sql
Dec/17-12/Python/Medium/P59.py
```

## Daily practice goal

The practice goals vary by language:

| Track | Easy | Medium | Hard |
| --- | --- | --- | --- |
| Python | 2 problems | 1 problem | Optional |
| SQL | 3 problems | 2 problems | 1 problem |

The SQL goal is based on the completion of the free problem set. The **Hard**
category is part of the SQL goal and remains optional for Python practice.

## Solution file conventions

- Python solutions use a LeetCode-compatible `Solution` class.
- SQL solutions contain directly runnable query statements.
- Python files use the `.py` extension.
- SQL files use the `.sql` extension.
- Files are named with the LeetCode problem number prefixed by `P`, for example
  `P1.py` or `P182.sql`.
- Solutions are placed under the date on which they were completed.

## Browse the archive

| Month | Python | SQL |
| --- | ---: | ---: |
| September | 27 | 30 |
| October | 57 | 57 |
| November | 79 | 17 |
| December | 72 | 0 |

The `Jan` folder is reserved for the upcoming practice month. Counts reflect
the solution files currently stored in the repository.

## Running Python solutions

Python 3 is sufficient for running or editing the solution files. There is no
third-party package setup. Open a solution and run it with:

```powershell
python .\Sept\18-9\Python\Easy\P1.py
```

Python files can also be pasted into the corresponding LeetCode problem editor
or imported into a local test script for custom cases.

## Using SQL solutions

Open a `.sql` file and execute the query in the SQL environment associated with
the corresponding LeetCode database problem. SQL dialect compatibility may vary
by problem requirements.

## Contributing

To add a new solution:

1. Create the date folder using the existing format: `<Month>/<day>-<month>/`.
2. Add the solution under `Python/<Difficulty>/` or `SQL/<Difficulty>/`.
3. Name the file `P<number>.py` or `P<number>.sql`.
4. Use the appropriate language and difficulty folder.
5. Commit and push the update.

## Guidelines

- Prioritize understanding the algorithm or query over simply passing a test.
- Keep solutions self-contained and easy to review.
- Preserve the repository's date-based and difficulty-based organization.
- Maintain a consistent daily practice streak when possible.
