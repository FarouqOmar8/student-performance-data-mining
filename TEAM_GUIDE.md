# Team Guide — Student Performance Data Mining

## Work split

| Person | Branch | Main responsibility | Main files |
|---|---|---|---|
| Farouq Omar | `feature/preprocessing` | Data understanding, data audit, EDA, cleaning decisions, preprocessing | `src/data_analysis.py`, `src/preprocessing.py` |
| Teammate | `feature/modeling` | Classifier training, evaluation, comparison, interpretation | `src/modeling.py` |

### Person 1 — Data analysis and preprocessing
1. Inspect column types, missing values, duplicates, and repeated student IDs.
2. Explore the distribution of `final_result`.
3. Analyze how student/course attributes relate to the final outcome.
4. Decide and document how missing/unknown values are handled.
5. Maintain the reusable preprocessing component.
6. Share preprocessing changes with Person 2 before final model evaluation.

### Person 2 — Modeling and evaluation
1. Train Decision Tree, Random Forest, and Gaussian Naive Bayes.
2. Use the shared preprocessing pipeline.
3. Use the same group-aware test split for all models.
4. Produce confusion matrices and compare Accuracy, Precision, Recall, Macro-F1, and Weighted-F1.
5. Explain class imbalance and model limitations.

### Shared work
Both members review each other's changes, interpret the results together, and prepare the final report and presentation.

## VS Code setup

Clone the repository:

```bash
git clone https://github.com/FarouqOmar8/student-performance-data-mining.git
cd student-performance-data-mining
code .
```

Create the environment and install dependencies:

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```

Put `studentInfo.csv` in `data/raw/` on each computer.

## Branch workflow

Farouq:

```bash
git switch feature/preprocessing
```

Teammate:

```bash
git switch feature/modeling
```

Before starting work:

```bash
git pull
```

After changing files:

```bash
git add .
git commit -m "Describe your changes"
git push
```

Open a Pull Request from your feature branch into `main`. Do not work directly on `main`.

## Data leakage rules

- Never use `id_student` as a model feature.
- Keep all records from the same `id_student` in only one split.
- Fit imputers, encoders, and scalers using training data only.
