import pandas as pd
import streamlit as st

def read_file(file):
    if file is None:
        raise ValueError("Please upload a file.")
    file_name = file.name.lower()
    if file_name.endswith(".csv"):
        file.seek(0)
        try:
            return pd.read_csv(file)
        except UnicodeDecodeError:
            file.seek(0)
            return pd.read_csv(file, encoding= "latin_1")
    else:
        raise ValueError("Unsupported file format. Please upload CSV file")

def empty_file_check(df):
    df = df.copy()
    if df.empty:
        ValueError("The uploaded file contains no data.")
    else:
        return df