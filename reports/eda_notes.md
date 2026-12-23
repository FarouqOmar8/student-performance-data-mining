# Data audit and EDA notes (Person 1)

Source: `data/raw/studentInfo.csv`. Each row is one student's enrolment in one course presentation, not one unique student.
All patterns below are associations, not proof of cause.

## Data audit

| Check | Finding | Decision |
|---|---|---|
| Size | 32,593 rows, 12 columns | All expected columns are present |
| Missing values | 1,111 (3.41%), all in `imd_band` | Keep the rows; label as `Unknown` inside the Pipeline |
| Exact duplicates | 0 | Nothing removed |
| Repeated students | 28,785 unique students; 3,538 have more than one record (maximum 5) | Keep; use `id_student` only to group the split |
| IMD label | `10-20` has no `%` sign | Rename to `10-20%` |
| High credits | 35 records above 300 (maximum 655) | Keep; no evidence that they are errors |
| High previous attempts | 56 records above 3 (maximum 6) | Keep; no evidence that they are errors |

Missing `imd_band` values are not spread evenly: 997 of the 1,111 are in North Region (731) and Ireland (266).

## Target distribution

Pass 37.93%, Withdrawn 31.16%, Fail 21.64%, Distinction 9.28%. The classes are imbalanced, so accuracy alone is not enough to judge a model.

## Findings

- **Age:** Distinction is 8.1% for 0-35, 11.9% for 35-55 and 19.0% for 55<=. The oldest group has only 216 records.
- **Education:** Distinction is 28.1% for Post Graduate Qualification (313 records) and 5.5% for Lower Than A Level. Withdrawal is highest for No Formal quals (42.9%, 347 records).
- **Region:** Fail ranges from 17.6% (South Region) to 29.7% (Wales). Withdrawal ranges from 23.1% (Ireland) to 35.6% (North Western Region).
- **IMD band:** Withdrawal is 37.2% in 0-10% and 25.9% in 90-100%. Distinction is 5.1% and 14.1%.
- **Gender:** Differences are small. Withdrawal is 30.5% for F and 31.7% for M.
- **Disability:** Withdrawal is 39.3% for Y and 30.3% for N.
- **Previous attempts:** Fail is 20.2% with none, 30.6% with one and 35.0% with two.
- **Studied credits:** The mean is 91.4 for Withdrawn and 74.2 for Pass, but the median is 60 for every result, so the groups overlap heavily.
- **Course:** Withdrawal ranges from 11.5% (GGG) to 44.5% (CCC).
- **Presentation:** Withdrawal is 26.8% in 2013J and 34.0% in 2014J.

## Limitations

- `studied_credits` means course credits, not hours studied.
- The file has no detailed assessment scores or VLE activity.
- Small groups should be interpreted carefully.
