import os
import streamlit as st
import pandas as pd
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
PROCESSED_DIR = os.path.join(BASE, "data", "processed")
REPORTS_DIR = os.path.join(BASE, "data", "reports")


def load_latest_processed():
    files = []
    if os.path.exists(PROCESSED_DIR):
        for f in os.listdir(PROCESSED_DIR):
            if f.endswith(".csv"):
                files.append(os.path.join(PROCESSED_DIR, f))
    if not files:
        return pd.DataFrame()
    latest = sorted(files)[-1]
    return pd.read_csv(latest)


def load_latest_report():
    files = []
    if os.path.exists(REPORTS_DIR):
        for f in os.listdir(REPORTS_DIR):
            if f.endswith(".csv"):
                files.append(os.path.join(REPORTS_DIR, f))
    if not files:
        return pd.DataFrame()
    latest = sorted(files)[-1]
    return pd.read_csv(latest)


def main():
    st.title("Automated Environmental Data Quality Monitoring Pipeline")
    st.write("Streamlit dashboard showing latest weather data, quality scores, and trends.")

    df = load_latest_processed()
    report = load_latest_report()

    if df.empty:
        st.warning("No processed data found. Run the pipeline first.")
        return

    st.header("Latest Weather Data")
    st.dataframe(df.sort_values(by="ingested_at", ascending=False).head(50))

    st.header("Quality Report")
    if not report.empty:
        st.table(report)
    else:
        st.info("No quality report found yet.")

    st.header("Temperature Trends")
    if "temp_c" in df.columns:
        temp_trend = df.groupby("city")["temp_c"].mean()
        st.bar_chart(temp_trend)

    st.header("Humidity Trends")
    if "humidity" in df.columns:
        hum_trend = df.groupby("city")["humidity"].mean()
        st.bar_chart(hum_trend)

    st.sidebar.header("Pipeline Status")
    st.sidebar.write("Last processed:")
    st.sidebar.write(datetime.utcnow().isoformat() + "Z")


if __name__ == "__main__":
    main()
