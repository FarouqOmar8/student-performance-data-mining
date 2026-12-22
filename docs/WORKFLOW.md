# Git and VS Code Workflow

## Branch ownership

| Person | Branch | Scope |
|---|---|---|
| Farouq Omar | `feature/preprocessing` | Data audit, EDA, preprocessing |
| Teammate | `feature/modeling` | Models, evaluation, comparison |
| Shared | `main` | Reviewed, integrated project |

## First-time setup

Clone the repository, then open the folder in VS Code:

```bash
git clone https://github.com/FarouqOmar8/student-performance-data-mining.git
cd student-performance-data-mining
code .
```

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Switch to your assigned branch

Farouq:

```bash
git switch feature/preprocessing
```

Teammate:

```bash
git switch feature/modeling
```

If the branch is not present locally yet:

```bash
git fetch origin
git switch --track origin/feature/preprocessing
# or:
git switch --track origin/feature/modeling
```

## Save and push your work

```bash
git status
git add .
git commit -m "Describe the change"
git push -u origin HEAD
```

## Pull Request process

1. Open the repository on GitHub.
2. Choose **Compare & pull request** for your feature branch.
3. Set the base branch to `main`.
4. Explain what changed and what should be reviewed.
5. Ask the other teammate to review.
6. Merge only after checking that the files and results are correct.

## Keep your branch updated

Before starting a new work session:

```bash
git fetch origin
git pull
```

If `main` has new shared changes, update your feature branch deliberately:

```bash
git switch main
git pull origin main
git switch feature/preprocessing
git merge main
```

The teammate should replace `feature/preprocessing` with `feature/modeling`.

## Collaboration rules

- Do not commit directly to `main`.
- Do not edit the other person's assigned files unless you coordinate first.
- Do not commit virtual environments, generated reports, or local raw data.
- Use clear commit messages and review Pull Requests before merging.
