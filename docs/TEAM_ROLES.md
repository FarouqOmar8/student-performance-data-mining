# Team Roles and Work Split

This project is divided between two people. Each person owns a separate branch and separate main deliverables.

## Member 1 — Farouq Omar
**Branch:** `feature/preprocessing`

Responsibilities:
1. Inspect the dataset structure, data types, missing values, duplicate rows, and identifier behavior.
2. Perform Exploratory Data Analysis (EDA).
3. Analyze the distribution of `final_result` and relationships between the input attributes and the target.
4. Document data-quality decisions, including how unknown or missing values are handled.
5. Implement and document the reusable preprocessing component in `src/preprocessing.py`.
6. Prepare the EDA notebook and share the preprocessing hand-off with Member 2.

Deliverables:
- `notebooks/01_eda_preprocessing.ipynb`
- EDA summaries and charts under `reports/eda/`
- `src/preprocessing.py`
- Updated `docs/DATA_DICTIONARY.md` if a data definition needs clarification

## Member 2 — Teammate
**Branch:** `feature/modeling`

Responsibilities:
1. Integrate the preprocessing component into Scikit-learn Pipelines.
2. Train the required classifiers: Decision Tree, Random Forest, and Naive Bayes.
3. Evaluate each model on the same group-aware test set.
4. Produce a confusion matrix and classification metrics for each model.
5. Compare Accuracy, Macro Precision/Recall/F1, and Weighted Precision/Recall/F1.
6. Interpret the results and identify limitations without overstating model performance.

Deliverables:
- `notebooks/02_modeling_evaluation.ipynb`
- `src/train_models.py`
- Evaluation tables and confusion matrices under `reports/model_evaluation/`
- A concise model comparison and interpretation

## Shared responsibilities
- Agree on data-cleaning decisions before final model comparison.
- Review each other's Pull Requests.
- Write the final report and presentation together.
- Ensure all conclusions describe associations, not causation.

## Handoff contract
- Do not use `id_student` as a predictive feature.
- Use `id_student` only as a grouping key when splitting data.
- Fit imputation and encoding steps on training data only. Keep preprocessing inside the model Pipeline.
- Member 1 should communicate any preprocessing changes to Member 2 before the final evaluation run.
