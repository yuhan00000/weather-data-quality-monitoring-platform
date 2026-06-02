import os
import logging
import pandas as pd
from datetime import datetime

logger = logging.getLogger("pipeline.reporting")


def save_quality_report(report: dict, report_path: str):
    """Save the quality report (simple dict) into a CSV file for auditability."""
    try:
        os.makedirs(os.path.dirname(report_path), exist_ok=True)
        # Normalize report into table rows
        rows = []
        for k, v in report.items():
            rows.append({"metric": k, "value": str(v)})
        df = pd.DataFrame(rows)
        df.to_csv(report_path, index=False)
        logger.info("Saved quality report to %s", report_path)
    except Exception:
        logger.exception("Failed to save quality report")


def save_processed_data(df, processed_dir: str, timestamp: str = None):
    """Save cleaned DataFrame to processed directory as CSV (pandas conversion).

    Note: for larger datasets prefer Parquet via Spark writer.
    """
    try:
        os.makedirs(processed_dir, exist_ok=True)
        ts = timestamp or datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        out_path = os.path.join(processed_dir, f"processed_{ts}.csv")
        # Convert to pandas for lightweight export
        pdf = df.toPandas()
        pdf.to_csv(out_path, index=False)
        logger.info("Saved processed data to %s", out_path)
    except Exception as e:
        print(f"ERROR saving processed data: {e}")
        logger.exception("Failed to save processed data")
