
# SWYNEX TECHNOLOGIES
## Data Engineering Internship
### Task: Validate Warehouse Tables

## Author Details
- Name: Mathiha Amreen MU
- ID: SWX-2026-006581

## Project Objective
Validate simulated retail warehouse data by checking row
counts, total amount, duplicate keys, missing values and
incremental replay consistency.

## Tools Used
- Python
- Pandas
- Google Colab
- CSV files

## Input Files
- practice-data.csv
- data-dictionary.csv
- validation-template.csv
- Task 02 warehouse output
- Synthetic incremental batch

## Workflow
1. Load and inspect the supplied practice dataset.
2. Load the previous Task 02 warehouse output.
3. Load the incremental batch.
4. Merge incremental records using event_id as the key.
5. Validate row counts, amount sums and duplicate keys.
6. Replay the incremental batch and check consistency.
7. Test missing values, duplicate keys and empty input.
8. Save the validated warehouse and validation report.

## Validation Results

| Test | Observed Result | Status |
|---|---|---|
| Warehouse row count | 161 | PASSED |
| Total amount | 84053 | PASSED |
| Duplicate event IDs | 0 | PASSED |
| Duplicate order IDs | 0 | PASSED |
| Incremental replay | Count and amount unchanged | PASSED |
| Missing value test | 1 missing value detected | PASSED |
| Duplicate key test | 1 duplicate detected | PASSED |
| Empty input test | Empty input detected | PASSED |

## Output Files
- validated_warehouse.csv
- warehouse-validation-results.csv
- warehouse_validation.py
- validation-evidence.txt

## Setup and Execution
1. Open the Google Colab notebook.
2. Upload the supplied practice CSV files.
3. Upload and extract the previous Task 02 ZIP output.
4. Run the notebook cells in order.
5. Check the generated warehouse and validation report files.

## Assumptions
- event_id is treated as the unique event key.
- Incremental replay uses event_id to identify existing events.
- The project uses simulated practice data.
- Amount values are summed without changing their units.

## Limitations
- This is a Pandas-based warehouse simulation.
- No production database or live customer data is used.
- Validation is performed on the supplied and synthetic datasets.

## Conclusion
Warehouse validation and incremental replay tests completed.
The repeated replay did not increase the record count or
change the total amount. Missing values, duplicate keys
and empty input were detected successfully.
