# -*- coding: utf-8 -*-
import dataiku
import pandas as pd, numpy as np
from dataiku import pandasutils as pdu

# Read recipe inputs
web_last_month_enriched = dataiku.Dataset("web_last_month_enriched")
df = web_last_month_enriched.get_dataframe()

# Define date range
start = pd.Timestamp('2025-01-01')
end = pd.Timestamp('2026-01-01')
date_range_days = (end - start).days  # 365

# Generate random dates
rng = np.random.default_rng(seed=42)

df['start_date'] = pd.to_datetime(
    rng.integers(0, date_range_days, size=len(df)), unit='D', origin=start
).normalize()  # .normalize() strips the time component

df['sign_date'] = pd.to_datetime(
    rng.integers(0, date_range_days, size=len(df)), unit='D', origin=start
).normalize()

# Write recipe outputs
web_last_month_enriched_dates = dataiku.Dataset("web_last_month_enriched_dates")
web_last_month_enriched_dates.write_with_schema(df)
