# Work routine

## Start

```bash
cd ~/projects/us-equity-crypto-signals
source .venv/bin/activate
git switch main
git pull
```

## Run the app (terminal 1, leave it open)

```bash
uvicorn api.main:app --reload     # stop with Ctrl+C
```

Open http://127.0.0.1:8000

## Work (terminal 2, activate .venv here too)

| Task | Command |
|---|---|
| Edit a file | `nano path/to/file` |
| Run tests | `python -m pytest -q` |
| Add a library | `pip install name`, then `pip freeze > requirements.txt` |

## Save: every change uses a branch and pull request

```bash
git switch -c task-name                 # once, at the start
python -m pytest -q                     # must pass
git status                              # no keys, no data files
git add .
git commit -m "Say what changed"
git push -u origin task-name
gh pr create --fill
gh pr diff                              # review
gh pr merge --squash --delete-branch
```

## Research rules

- Log every signal variant you try.
- Do not look at the holdout before stage 6.

## Nano keys

| Action | Keys |
|---|---|
| Save / exit | Ctrl+O then Enter / Ctrl+X |
| Search / go to line | Ctrl+W / Ctrl+_ |
| Select / copy | Alt+A then arrows / Alt+6 |
| Cut / paste | Ctrl+K / Ctrl+U |
| Undo / redo | Alt+U / Alt+E |

## If something breaks

| Problem | Fix |
|---|---|
| "Unable to connect" | Start `uvicorn` |
| Page does not update | Ctrl+Shift+R, then check the F12 Console |
| `ModuleNotFoundError` | `source .venv/bin/activate` |
| Push to `main` rejected | Use a branch and pull request |
