import pandas as pd

from database import get_records

VALID_RANGES = {
    "temperature": (-50.0, 150.0),  # °C
    "humidity": (0.0, 100.0),       # %
    "pressure": (800.0, 1200.0),    # hPa
}

COLUMNS = ["id", "device_id", "humidity", "temperature", "pressure", "timestamp"]


def validate_data():
    records = get_records()
    if not records:
        empty_df = pd.DataFrame(columns=COLUMNS)
        empty_summary = {"total": 0, "valid": 0, "invalid": 0, "invalid_pct": 0.0}
        return empty_df, empty_df, empty_summary

    df = pd.DataFrame(records, columns=COLUMNS)

    err_reasons = []
    for _, row in df.iterrows():
        row_errors = []
        if pd.isna(row["device_id"]) or not str(row["device_id"]).strip():
            row_errors.append("Missing device_id")
        if pd.isna(pd.to_datetime(row["timestamp"], errors="coerce")):
            row_errors.append("Invalid/missing timestamp")

        for field, (min_val, max_val) in VALID_RANGES.items():
            value = row[field]
            if pd.isna(value) or str(value).strip() == "":
                row_errors.append(f"Missing {field}")
            else:
                try:
                    num = float(value)
                    if not (min_val <= num <= max_val):
                        row_errors.append(
                            f"{field} out of range ({num} not in [{min_val}, {max_val}])"
                        )
                except ValueError:
                    row_errors.append(f"Non-numeric {field} ('{value}')")

        err_reasons.append("; ".join(row_errors))

    df = df.copy()
    df["error_reason"] = err_reasons

    valid_df = df[df["error_reason"] == ""].drop(columns=["error_reason"]).copy()
    invalid_df = df[df["error_reason"] != ""].copy()

    for field in VALID_RANGES:
        valid_df[field] = valid_df[field].astype(float)

    total_records = len(df)
    valid_records = len(valid_df)
    invalid_records = len(invalid_df)
    invalid_pct = (
        round((invalid_records / total_records) * 100, 2) if total_records > 0 else 0.0
    )

    summary = {
        "total": total_records,
        "valid": valid_records,
        "invalid": invalid_records,
        "invalid_pct": invalid_pct,
    }

    return valid_df, invalid_df, summary
