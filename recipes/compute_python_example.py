# -*- coding: utf-8 -*-
import dataiku
import pandas as pd, numpy as np
from dataiku import pandasutils as pdu

# Read recipe inputs
web_last_month_enriched = dataiku.Dataset("web_last_month_enriched")
web_last_month_enriched_df = web_last_month_enriched.get_dataframe()


# Compute recipe outputs from inputs
# TODO: Replace this part by your actual code that computes the output, as a Pandas dataframe
# NB: DSS also supports other kinds of APIs for reading and writing data. Please see doc.

python_example_df = web_last_month_enriched_df # For this sample code, simply copy input to output


# Write recipe outputs
python_example = dataiku.Dataset("python_example")
python_example.write_with_schema(python_example_df1)
