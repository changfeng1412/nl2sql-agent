import streamlit as st
import pandas as pd
from sqlalchemy import text
from config import engine
from nl2sql_agent import generate_sql
from sql_safety_checker import is_safe_sql
from visualizer import auto_plot

st.title("NL2SQL 轻量化数据分析智能体")
question = st.text_input("输入你的数据分析问题：")

if st.button("开始分析") and question:
    sql = generate_sql(question)
    st.code(sql, language="sql")
    safe, msg = is_safe_sql(sql)
    if not safe:
        st.error(f"安全校验失败：{msg}")
    else:
        with engine.connect() as conn:
            res = conn.execute(text(sql))
            df = pd.DataFrame(res.fetchall(), columns=res.keys())
        st.dataframe(df)
        fig = auto_plot(df)
        if fig:
            st.plotly_chart(fig)
