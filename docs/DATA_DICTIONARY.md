# Data Dictionary

The project uses the OULAD `studentInfo.csv` file. A row represents a student's registration in a particular module presentation, not necessarily one unique person.

## Target
- `final_result`: final course outcome. Expected classes: `Pass`, `Fail`, `Withdrawn`, and `Distinction`.

## Input features
| Column | Description |
|---|---|
| `code_module` | Module code |
| `code_presentation` | Presentation/session code |
| `gender` | Student gender category as encoded in the source |
| `region` | Student region |
| `highest_education` | Highest education level |
| `imd_band` | IMD band |
| `age_band` | Student age band |
| `num_of_prev_attempts` | Number of previous attempts |
| `studied_credits` | Number of credits studied |
| `disability` | Disability indicator as encoded in the source |

## Identifier
- `id_student`: student identifier. Exclude it from model input. It may be used as a grouping key to ensure that the same student does not occur in both training and test partitions.

## Scope limitations
This file does not contain detailed assessment scores or virtual-learning-environment click activity. Treat model outputs as decision-support estimates, not definitive judgments about individual students.
