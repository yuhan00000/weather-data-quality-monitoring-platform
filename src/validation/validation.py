import logging
from pyspark.sql.functions import col, when
from pyspark.sql import DataFrame
import pandas as pd

logger = logging.getLogger("pipeline.validation")


def run_validations(df: DataFrame):
    """Run a set of data quality validations on the Spark DataFrame.

    Returns: (report_dict, cleaned_df)
    """
    report = {}

    total_rows = df.count()
    report["total_rows"] = total_rows

    # Missing values per column
    missing = {}
    for c in df.columns:
        missing_count = df.filter(col(c).isNull()).count()
        missing[c] = int(missing_count)
    report["missing_values"] = missing

    # Duplicates (entire row)
    dedup_count = df.dropDuplicates().count()
    duplicates = total_rows - dedup_count
    report["duplicate_rows"] = int(duplicates)

    # Invalid temperature ranges (Celsius realistic bounds)
    invalid_temp = df.filter((col("temp_c") < -90) | (col("temp_c") > 60)).count()
    report["invalid_temp_count"] = int(invalid_temp)

    # Invalid humidity values
    invalid_humidity = df.filter((col("humidity") < 0) | (col("humidity") > 100)).count()
    report["invalid_humidity_count"] = int(invalid_humidity)

    # Schema consistency: expected columns
    expected = {"city", "timestamp", "temp_c", "humidity", "pressure", "wind_speed", "fetched_at", "ingested_at"}
    missing_columns = list(expected.difference(set(df.columns)))
    report["missing_columns"] = missing_columns

    # Compute quality score (simple heuristic)
    score = 100
    score -= min(50, 5 * report["duplicate_rows"])  # duplicates penalized
    score -= min(30, 1 * (sum(missing.values())))
    score -= min(10, report["invalid_temp_count"] * 2)
    score -= min(10, report["invalid_humidity_count"] * 2)
    report["quality_score"] = max(0, int(score))

    # Cleaning: drop fully null rows, clip temps and humidity
    cleaned = df.dropna(how="all")
    cleaned = cleaned.dropDuplicates()
    # Clip values using when
    cleaned = cleaned.withColumn("temp_c", when(col("temp_c") < -90, None).when(col("temp_c") > 60, None).otherwise(col("temp_c")))
    cleaned = cleaned.withColumn("humidity", when((col("humidity") < 0) | (col("humidity") > 100), None).otherwise(col("humidity")))

    # For reporting convenience convert some of report to DataFrame-friendly form
    report["missing_values_sample"] = {k: v for k, v in missing.items() if v > 0}

    logger.info("Validation report: %s", report)

    return report, cleaned
