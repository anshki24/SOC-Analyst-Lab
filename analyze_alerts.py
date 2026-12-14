#!/usr/bin/env python3
"""Summarize a CSV of SOC alerts for basic analyst triage practice."""
import argparse
from pathlib import Path
import pandas as pd

REQUIRED = {"timestamp", "alert_id", "rule_description", "severity", "agent", "status"}

def main():
    parser = argparse.ArgumentParser(description="Summarize SOC alert CSV data.")
    parser.add_argument("--input", default="data/sample_alerts.csv", help="Path to alert CSV")
    args = parser.parse_args()
    path = Path(args.input)
    if not path.is_file():
        raise SystemExit(f"Input file not found: {path}")
    df = pd.read_csv(path)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise SystemExit("Missing required columns: " + ", ".join(sorted(missing)))
    df["severity"] = pd.to_numeric(df["severity"], errors="coerce")
    print(f"Loaded {len(df)} alerts from {path}")
    print("\nAlerts by severity:")
    print(df.groupby("severity", dropna=False).size().sort_index().to_string())
    high = df[df["severity"] >= 7].sort_values("timestamp")
    print(f"\nHigh-severity alerts (severity >= 7): {len(high)}")
    if high.empty:
        print("No high-severity alerts in this dataset.")
    else:
        cols = [c for c in ["timestamp", "alert_id", "rule_description", "severity", "agent", "source_ip", "user", "status"] if c in high.columns]
        print(high[cols].to_string(index=False))
    print("\nTriage reminder: validate context and correlate events before declaring an incident.")

if __name__ == "__main__":
    main()
