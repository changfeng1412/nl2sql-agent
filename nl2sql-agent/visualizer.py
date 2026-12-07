import plotly.express as px
import pandas as pd

def auto_plot(df: pd.DataFrame):
    if df.shape[1] < 2:
        return None
    col_num = df.select_dtypes(include="number").columns
    if len(col_num) >= 1:
        return px.bar(df, x=df.columns[0], y=col_num[0])
    return None
