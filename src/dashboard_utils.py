import pandas as pd

def get_kpis(df, value_col):

    return {
        "Total Records": len(df),
        "Mean": round(df[value_col].mean(), 2),
        "Maximum": round(df[value_col].max(), 2),
        "Minimum": round(df[value_col].min(), 2),
        "Std Dev": round(df[value_col].std(), 2)
    }