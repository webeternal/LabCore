from datetime import datetime

from database.db_manager import get_devices
from services.analyzer import statistical_analysis
from services.evaluator import evaluate_devices
from services.validator import validate_data


def export_report(file_path="lab_report.txt"):
    devices = get_devices()
    _, invalid_df, valid_summary = validate_data()
    stats_df = statistical_analysis()
    eval_df, best_device, worst_device = evaluate_devices()

    lines = [
        "LAB REPORT",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "1. General Overview",
        f"Registered Devices: {len(devices)}",
        f"Total Records: {valid_summary['total']}",
        "",
        "2. Data Validation",
        f"Valid Records: {valid_summary['valid']}",
        f"Invalid Records: {valid_summary['invalid']} ({valid_summary['invalid_pct']}%)",
        "",
    ]

    if not invalid_df.empty:
        lines.append("Invalid Records:")
        lines.append(invalid_df.to_string(index=False))
        lines.append("")

    lines.append("3. Statistical Analysis")
    if not stats_df.empty:
        lines.append(stats_df.to_string())
    else:
        lines.append("No valid data available for statistical analysis.")
    lines.append("")

    lines.append("4. Device Evaluation")
    if not eval_df.empty:
        lines.append(eval_df.to_string(index=False))
        lines.append(f"Best Device: {best_device}")
        lines.append(
            f"Worst Device: {worst_device if worst_device is not None else 'N/A (only one device)'}"
        )
        lines.append("")
    else:
        lines.append("No device evaluation data available.")
        lines.append("")

    with open(file_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    return file_path
