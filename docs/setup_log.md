# Setup log

Project: US Equity and Crypto Return Signal Analysis
Set up on Debian, 25 December 2026.
Repo: https://github.com/Triumph-KT/us-equity-crypto-signals

## Steps, in order

### 1. Folders

```bash
mkdir -p ~/projects/us-equity-crypto-signals
cd ~/projects/us-equity-crypto-signals
mkdir -p data/raw/{sec,prices,binance} data/processed src tests notebooks reports docs
# .gitkeep lets Git keep an empty folder
touch README.md src/.gitkeep tests/.gitkeep notebooks/.gitkeep reports/.gitkeep docs/.gitkeep
# Things Git must not upload
printf '%s\n' '.venv/' '__pycache__/' '.env' 'data/raw/' 'data/processed/' '*.duckdb' '*.parquet' '.ipynb_checkpoints/' > .gitignore
```

### 2. Python

```bash
python3 -m venv .venv          # private environment for this project
source .venv/bin/activate      # switch it on
pip install pandas numpy duckdb pyarrow requests matplotlib scikit-learn statsmodels pytest
pip freeze > requirements.txt  # record versions
```

### 3. Web app folders and libraries

```bash
mkdir -p api web/css web/js
touch api/__init__.py web/css/.gitkeep web/js/.gitkeep
printf '%s\n' '*.db' '*.sqlite3' >> .gitignore   # >> adds, > overwrites
pip install fastapi "uvicorn[standard]" sqlalchemy python-multipart httpx
pip freeze > requirements.txt
```

### 4. Test app (typed by hand in nano)

| File | What it does |
|---|---|
| `api/main.py` | Answers `/api/health` and serves the `web/` folder |
| `web/index.html` | The page |
| `web/js/app.js` | Asks the API and shows the reply |
| `tests/test_api.py` | Checks the API automatically |

Also set nano to use 4 spaces, in `~/.nanorc`:
`set tabsize 4`, `set tabstospaces`, `set autoindent`

### 5. Git

```bash
git init -b main
git status                 # check the list first
git add .
git commit -m "Set up project structure and test web app"
```

### 6. GitHub

```bash
gh repo create us-equity-crypto-signals --public --source=. --push
```

Then on GitHub: Settings, Rules, Rulesets. Ruleset `protect-main` on the default branch: restrict deletions, require a pull request (0 approvals), block force pushes.

### 7. First pull request

Wrote the README on branch `add-readme` and merged it (#1).

## Mistakes and fixes

| Mistake | What happened | Fix |
|---|---|---|
| `cat .ignore` | No such file | The file is `.gitignore` |
| `<script>` above `<body>` | Page stayed "Not connected yet" | Moved it just above `</body>` |
| `<head>`, `<body>` used as closing tags | Silent HTML error | Closing tags need `/` |
| Server not running | "Unable to connect" | Start `uvicorn` and leave it open |
| `"statis"; "ok"` in test | `SyntaxError`, then a failed test | `"status": "ok"` |
| `reponse`, `"api/health"` | Misspelled name, missing `/` | `response`, `"/api/health"` |
| `gh repo view` before creating the repo | "no git remotes found" | Ran `gh repo create` first |

## Decisions and why

| Decision | Why |
|---|---|
| FastAPI backend | Python, so it can reuse the research code |
| Plain HTML, CSS, JavaScript | I am also aiming for web development roles |
| SQLite first, PostgreSQL later | Nothing to install or run at the start |
| No Power BI | Not part of this project |
| Public repo, protected `main` | Show the work and review every change |

## Lessons learned

- Read Python errors from the bottom up.
- A page that does not change means the JavaScript may not be running. Check the F12 Console.
- Load scripts at the end of `body`.
- Type code in small pieces and test each one.
