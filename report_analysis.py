import pandas as pd

def report_check(df):
    df = df.copy()
    report = {}
    
    report["number_of_rows"] = df.shape[0]
    report["number_of_cols"] = df.shape[1]
    report["missing_values"] = int(df.isna().sum().sum())
    report["duplicate_rows"] = int(df.duplicated().sum())

    return report