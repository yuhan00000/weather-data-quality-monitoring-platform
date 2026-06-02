import os
import logging
from datetime import datetime

from pyspark.sql import SparkSession

from src.utils.logging_config import configure_logging
from src.ingestion.ingestion import fetch_and_store_weather
from src.transformation.transformation import transform_raw_to_spark
from src.validation.validation import run_validations
from src.reporting.reporting import save_quality_report, save_processed_data


def ensure_dirs(paths):
    for p in paths:
        os.makedirs(p, exist_ok=True)


def main():
    BASE = os.path.dirname(__file__)
    data_raw = os.path.join(BASE, "data", "raw")
    data_processed = os.path.join(BASE, "data", "processed")
    data_reports = os.path.join(BASE, "data", "reports")
    logs_dir = os.path.join(BASE, "logs")

    ensure_dirs([data_raw, data_processed, data_reports, logs_dir])

    configure_logging(os.path.join(logs_dir, "pipeline.log"))
    logger = logging.getLogger("pipeline")

    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        logger.error("OPENWEATHER_API_KEY is not set. Exiting.")
        return

    cities_env = os.getenv("CITIES", "London,New York,Tokyo,Sydney")
    cities = [c.strip() for c in cities_env.split(",") if c.strip()]

    logger.info("Starting pipeline for cities: %s", cities)

    # Initialize Spark
    spark = SparkSession.builder.appName("EnvironmentalDataQualityPipeline").getOrCreate()

    try:
        # Ingest
        files = fetch_and_store_weather(api_key, cities, data_raw)
        logger.info("Saved %d raw files", len(files))

        # Transform
        df = transform_raw_to_spark(spark, data_raw)
        logger.info("Transformed raw data into Spark DataFrame with %d rows", df.count())

        # Validate
        report, cleaned_df = run_validations(df)
        logger.info("Validation completed. Quality score: %s", report.get("quality_score"))

        # Reporting & save processed
        timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        report_path = os.path.join(data_reports, f"quality_report_{timestamp}.csv")
        save_quality_report(report, report_path)
        save_processed_data(cleaned_df, data_processed, timestamp)

        logger.info("Pipeline completed successfully")
    except Exception as e:
        logger.exception("Pipeline failed: %s", e)
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
