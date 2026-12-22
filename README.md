# Student Performance Analysis — Data Mining

A Python-based Data Mining project that analyzes the OULAD `studentInfo.csv` dataset and classifies each student-course record into `Pass`, `Fail`, `Withdrawn`, or `Distinction`.

## Work in VS Code (no notebooks required)

### 1. Clone the repository

```bash
git clone https://github.com/FarouqOmar8/student-performance-data-mining.git
cd student-performance-data-mining
code .
```

### 2. Create the environment and install packages

Windows PowerShell:

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```

### 3. Add the dataset

Place the original `studentInfo.csv` file here:

```text
data/raw/studentInfo.csv
```

The raw CSV is not included in Git because the repository is currently public and the file contains student-level records and identifiers. Each team member should place their local copy in this folder.

### 4. Run the data analysis

```bash
python -m src.data_analysis
```

This checks data quality and creates summary tables and a target-distribution chart in `reports/`.

### 5. Run the classification models

```bash
python -m src.modeling
```

This trains Decision Tree, Random Forest, and Gaussian Naive Bayes, then saves the model comparison and confusion matrices in `reports/`.

## Project structure

```text
student-performance-data-mining/
├── data/
│   └── raw/
│       └── studentInfo.csv       # local only; not committed
├── src/
│   ├── data_analysis.py          # audit + EDA
│   ├── preprocessing.py          # reusable preprocessing pipeline
│   └── modeling.py               # train + evaluate models
├── reports/                      # generated results
├── README.md
├── TEAM_GUIDE.md                 # task split + Git workflow
├── requirements.txt
└── .gitignore
```

## Important methodology

- `id_student` is an identifier, not a predictive feature.
- The same student's records must not be split between training and testing. The modeling script uses a group-aware split by `id_student`.
- Imputation and encoding are fitted inside the training Pipeline to avoid data leakage.
- The target classes are imbalanced, so compare Macro-F1 and Weighted-F1 as well as Accuracy.
- Interpret patterns as associations, not proof of causation.

See [TEAM_GUIDE.md](TEAM_GUIDE.md) for ownership and collaboration rules.
