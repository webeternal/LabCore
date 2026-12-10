import pandas as pd

from database import get_records
from services.validator import COLUMNS, validate_data


def evaluate_devices():
    valid_df, invalid_df, _ = validate_data()
    all_df = pd.DataFrame(get_records(), columns=COLUMNS)

    if all_df.empty:
        return pd.DataFrame(), None, None

    rows = []
    for dev_id in all_df["device_id"].dropna().unique():
        valid_cnt = int((valid_df["device_id"] == dev_id).sum())
        invalid_cnt = int((invalid_df["device_id"] == dev_id).sum())
        total = valid_cnt + invalid_cnt

        valid_pct = round((valid_cnt / total) * 100, 2)
        invalid_pct = round((invalid_cnt / total) * 100, 2)

        rows.append(
            {
                "device_id": dev_id,
                "total": total,
                "valid": valid_cnt,
                "invalid": invalid_cnt,
                "valid_pct": valid_pct,
                "invalid_pct": invalid_pct,
            }
        )

    if not rows:
        return pd.DataFrame(), None, None

    eval_df = (
        pd.DataFrame(rows)
        .sort_values("valid_pct", ascending=False)
        .reset_index(drop=True)
    )
    best_device = eval_df.iloc[0]["device_id"]
    worst_device = eval_df.iloc[-1]["device_id"]

    return eval_df, best_device, worst_device
