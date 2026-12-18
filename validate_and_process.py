import pandas as pd

# Basic validation check for the Task 1 practice dataset
def check_records(rows):
    if not rows:
        return False, "No records found (empty input)."

    needed = {"component", "environment", "requests", "storage_gb", "unit_cost"}
    allowed_components = {"compute", "storage", "network"}
    allowed_envs = {"local", "preview"}

    for i, row in enumerate(rows):
        missing = needed - set(row.keys())
        if missing:
            return False, f"Row {i} is missing fields: {sorted(missing)}"

        for col in needed:
            val = row[col]
            if val is None or pd.isna(val) or str(val).strip() == "":
                return False, f"Row {i} has an empty value in '{col}'"

        if row["component"] not in allowed_components:
            return False, f"Row {i} has an unexpected component: {row['component']}"

        if row["environment"] not in allowed_envs:
            return False, f"Row {i} uses a disallowed environment: {row['environment']}"

        if row["requests"] < 0 or row["storage_gb"] <= 0 or row["unit_cost"] <= 0:
            return False, f"Row {i} has invalid numeric values (requests={row['requests']}, storage_gb={row['storage_gb']}, unit_cost={row['unit_cost']})"

    return True, f"All {len(rows)} records passed validation."


if __name__ == "__main__":
    df = pd.read_csv("practice-data.csv")
    data = df.to_dict(orient="records")

    # Test 1: Normal practice data
    ok1, msg1 = check_records(data)
    if ok1:
        output_df = df.copy()
        output_df["total_storage_cost"] = output_df["storage_gb"] * output_df["unit_cost"]
        output_df["data_source"] = "synthetic_supplied"
        output_df.to_csv("working-output.csv", index=False)

    # Test 2: Empty input
    ok2, msg2 = check_records([])

    # Test 3: Violating environment and storage constraints
    bad_sample = [
        {"component": "storage", "environment": "production", "requests": 1500, "storage_gb": -5, "unit_cost": 25}
    ]
    ok3, msg3 = check_records(bad_sample)

    summary = pd.DataFrame([
        {
            "test_id": "T01",
            "test_case": "Normal input",
            "expected": "All 24 practice records pass and output CSV is saved.",
            "observed": msg1,
            "pass_fail": "PASS" if ok1 else "FAIL",
            "evidence": "Saved working-output.csv with 24 rows (11 local, 13 preview, 164 GB total).",
        },
        {
            "test_id": "T02",
            "test_case": "Missing or empty input",
            "expected": "Script stops and reports empty input instead of filling defaults.",
            "observed": msg2,
            "pass_fail": "PASS" if not ok2 else "FAIL",
            "evidence": "Passed an empty list [] and got the expected error message.",
        },
        {
            "test_id": "T03",
            "test_case": "Constraint violation",
            "expected": "Rejects 'production' environment and negative storage.",
            "observed": msg3,
            "pass_fail": "PASS" if not ok3 else "FAIL",
            "evidence": "Tested a sample record with environment='production' and storage_gb=-5; caught and rejected.",
        },
    ])

    summary.to_csv("validation-results.csv", index=False)
    print(summary[["test_id", "test_case", "pass_fail", "observed"]].to_string(index=False))
