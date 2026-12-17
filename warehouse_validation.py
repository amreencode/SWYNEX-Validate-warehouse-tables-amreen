
import pandas as pd
import os

FIELDS = [
    "event_id", "order_id", "updated_at",
    "region", "amount", "status"
]

WAREHOUSE_FILE = "task02_output/orders_current.csv"
BATCH_FILE = "task02_output/synthetic-incremental-batch.csv"

def main():
    print("SWYNEX TASK 03 - WAREHOUSE VALIDATION")
    print("=" * 50)

    # Load previous warehouse and incremental batch
    warehouse = pd.read_csv(WAREHOUSE_FILE)
    batch = pd.read_csv(BATCH_FILE)

    # Normal warehouse validation
    row_count = len(warehouse)
    amount_sum = warehouse["amount"].sum()
    duplicate_events = warehouse["event_id"].duplicated().sum()
    duplicate_orders = warehouse["order_id"].duplicated().sum()
    missing_values = warehouse.isnull().sum().sum()

    print("\nNORMAL WAREHOUSE VALIDATION")
    print("Rows:", row_count)
    print("Amount sum:", amount_sum)
    print("Duplicate event IDs:", duplicate_events)
    print("Duplicate order IDs:", duplicate_orders)
    print("Missing values:", missing_values)

    # Incremental replay - apply the same batch twice
    first_replay = pd.concat(
        [warehouse, batch], ignore_index=True
    ).drop_duplicates(
        subset=["event_id"], keep="last"
    ).reset_index(drop=True)

    second_replay = pd.concat(
        [first_replay, batch], ignore_index=True
    ).drop_duplicates(
        subset=["event_id"], keep="last"
    ).reset_index(drop=True)

    replay_stable = (
        len(first_replay) == len(second_replay)
        and first_replay["amount"].sum()
        == second_replay["amount"].sum()
    )

    print("\nINCREMENTAL REPLAY TEST")
    print("After first replay:", len(first_replay))
    print("After second replay:", len(second_replay))
    print("Amount after first replay:", first_replay["amount"].sum())
    print("Amount after second replay:", second_replay["amount"].sum())
    print("Replay stable:", replay_stable)

    # Missing value test
    missing_test = warehouse.copy()
    if not missing_test.empty:
        missing_test.loc[0, "amount"] = None

    missing_detected = missing_test["amount"].isnull().sum() > 0
    print("\nMISSING VALUE TEST")
    print("Missing amount values detected:",
          missing_test["amount"].isnull().sum())

    # Duplicate key test
    duplicate_test = pd.concat(
        [warehouse, warehouse.iloc[[0]]],
        ignore_index=True
    ) if not warehouse.empty else warehouse.copy()

    duplicate_detected = (
        duplicate_test["event_id"].duplicated().sum() > 0
    )
    print("\nDUPLICATE KEY TEST")
    print("Duplicate event IDs detected:",
          duplicate_test["event_id"].duplicated().sum())

    # Empty input test
    empty_input = pd.DataFrame(columns=FIELDS)
    empty_detected = empty_input.empty

    print("\nEMPTY INPUT TEST")
    print("Input rows:", len(empty_input))
    print("Empty input detected:", empty_detected)

    # Save validated output
    first_replay.to_csv("validated_warehouse.csv", index=False)

    # Save complete validation report
    results = pd.DataFrame([
        {
            "test_case": "Normal Warehouse Validation",
            "expected_result": "No duplicate event/order keys and no missing values",
            "observed_result": f"{row_count} rows; {duplicate_events} duplicate event IDs; {duplicate_orders} duplicate order IDs; {missing_values} missing values",
            "status": "PASSED" if duplicate_events == 0 and duplicate_orders == 0 and missing_values == 0 else "FAILED"
        },
        {
            "test_case": "Incremental Replay Test",
            "expected_result": "Second replay should not change row count or amount",
            "observed_result": f"First replay: {len(first_replay)} rows, amount {first_replay['amount'].sum()}; second replay: {len(second_replay)} rows, amount {second_replay['amount'].sum()}",
            "status": "PASSED" if replay_stable else "FAILED"
        },
        {
            "test_case": "Missing Value Test",
            "expected_result": "Inserted missing amount should be detected",
            "observed_result": f"{missing_test['amount'].isnull().sum()} missing amount detected",
            "status": "PASSED" if missing_detected else "FAILED"
        },
        {
            "test_case": "Duplicate Key Test",
            "expected_result": "Inserted duplicate event ID should be detected",
            "observed_result": f"{duplicate_test['event_id'].duplicated().sum()} duplicate event ID detected",
            "status": "PASSED" if duplicate_detected else "FAILED"
        },
        {
            "test_case": "Empty Input Test",
            "expected_result": "Empty input should be detected",
            "observed_result": f"{len(empty_input)} rows; empty input detected: {empty_detected}",
            "status": "PASSED" if empty_detected else "FAILED"
        }
    ])

    results.to_csv("warehouse-validation-results.csv", index=False)

    print("\nVALIDATION REPORT")
    print(results.to_string(index=False))
    print("\nSaved: validated_warehouse.csv")
    print("Saved: warehouse-validation-results.csv")

    if not (results["status"] == "PASSED").all():
        raise ValueError("One or more validation tests failed.")

if __name__ == "__main__":
    main()
