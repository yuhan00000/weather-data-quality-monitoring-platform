import os
import logging
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lit, current_timestamp

logger = logging.getLogger("pipeline.transformation")


def transform_raw_to_spark(spark: SparkSession, raw_dir: str):
    """Read raw JSON files from raw_dir and transform into a flattened Spark DataFrame.

    Expected to read JSON files written by the ingestion step.
    """
    # Read all json files in raw_dir
    path_pattern = os.path.join(raw_dir, "*.json")
    df = spark.read.option("multiline", True).json(path_pattern)

    # Flatten common fields, tolerate missing fields
    df_selected = df.select(
        col("name").alias("city"),
        col("dt").alias("timestamp"),
        col("main.temp").alias("temp_c"),
        col("main.humidity").alias("humidity"),
        col("main.pressure").alias("pressure"),
        col("wind.speed").alias("wind_speed"),
        col("weather").alias("weather"),
        col("_fetched_at").alias("fetched_at")
    )

    # Add ingestion metadata
    df_final = df_selected.withColumn("ingested_at", current_timestamp())

    logger.info("Created transformed DataFrame with columns: %s", df_final.columns)
    return df_final
