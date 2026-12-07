import numpy as np
import pandas as pd

from services.validator import VALID_RANGES, validate_data


def statistical_analysis(device_id=None):
    valid_df, _, _ = validate_data()

    if device_id is not None:
        valid_df = valid_df[valid_df["device_id"] == device_id]

    if valid_df.empty:
        return pd.DataFrame()

    results = []

    for col in VALID_RANGES:
        values = valid_df[col].to_numpy()

        results.append(
            {
                "Column": col,
                "Mean": round(np.mean(values), 2),
                "Median": round(np.median(values), 2),
                "Min": round(np.min(values), 2),
                "Max": round(np.max(values), 2),
                "Std Dev": round(np.std(values, ddof=1), 2) if len(values) > 1 else 0.0,
            }
        )

    return pd.DataFrame(results).set_index("Column")
