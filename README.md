# Student Performance Analysis — Data Mining

A two-person Data Mining project that analyzes OULAD student-course records and classifies the final course outcome into **Pass**, **Fail**, **Withdrawn**, or **Distinction**.

## Dataset

- File expected locally at: `data/raw/studentInfo.csv`
- Expected shape from the project report: 32,593 rows × 12 columns.
- Target: `final_result`
- Identifier/grouping column: `id_student` (never used as a predictive feature).

The raw CSV is intentionally not committed to this repository. Each team member should place the same source file in `data/raw/`. See [data/raw/README.md](data/raw/README.md).

## Team responsibilities

| Member | Branch | Responsibility |
|---|---|---|
| Farouq Omar | `feature/preprocessing` | Data audit, EDA, data-quality notes, and preprocessing component |
| Teammate | `feature/modeling` | Model training, evaluation, comparison, and interpretation |

See [docs/TEAM_ROLES.md](docs/TEAM_ROLES.md) for the detailed hand-off and task checklist.

## Project structure

```text
data/
  raw/                  # Local source CSV (not committed)
  processed/            # Generated clean/intermediate data
notebooks/
  01_eda_preprocessing.ipynb
  02_modeling_evaluation.ipynb
src/
  data_audit.py
  preprocessing.py
  train_models.py
docs/
  TEAM_ROLES.md
  WORKFLOW.md
  DATA_DICTIONARY.md
reports/
  eda/
  model_evaluation/
models/                  # Saved models, if needed
tests/
```

## Setup in VS Code

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

Place `studentInfo.csv` in `data/raw/`, then run the audit:

```bash
python -m src.data_audit
```

Run the baseline model comparison:

```bash
python -m src.train_models
```

Generated summaries are saved under `reports/`.

## Important methodology notes

1. Exclude `id_student` from model features.
2. Use `id_student` as the grouping key for a group-aware train/test split, so records belonging to one student do not occur in both sets.
3. Fit imputers and encoders on the training data only. Keep preprocessing inside each model Pipeline to avoid data leakage.
4. The class distribution is not balanced; report macro and weighted F1 in addition to accuracy.
5. Interpret findings as associations, not evidence that an attribute causes an outcome.

## Collaboration

- Do not commit directly to `main`.
- Work on your assigned feature branch.
- Commit focused changes and push your branch.
- Open a Pull Request to `main`; the other member reviews before merging.

See [docs/WORKFLOW.md](docs/WORKFLOW.md).
