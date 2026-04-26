import streamlit as st
import pandas as pd
import plotly.express as px

# 读取数据
df = pd.read_csv("D:/year2/ACC102/Track4/final_data.csv")

# 页面设置
st.set_page_config(page_title="AAPL财务分析工具", layout="wide")

# 标题
st.title("📊 AAPL 2020-2024 财务与股价可视化")
st.subheader("ACC102 Track4 作业")

# 数据展示
st.dataframe(df, use_container_width=True)

# 图表1
st.subheader("📈 核心财务指标趋势")
option = st.selectbox("选择指标", ["总资产", "销售收入", "净利润", "ROE"])
col_map = {"总资产":"at", "销售收入":"sale", "净利润":"ni", "ROE":"roe"}
fig = px.line(df, x="datadate", y=col_map[option], title=option+"趋势")
st.plotly_chart(fig)

# 图表2
st.subheader("💰 股价 vs 净利润 对比")

# 1. 先画股价（绑定到y轴）
fig2 = px.line(
    df,
    x="datadate",
    y="prc",
    title="股价 vs 净利润",
    labels={"prc": "股价 (美元/股)"}
)

# 2. 再添加净利润，绑定到y轴2
fig2.add_trace(
    px.line(
        df,
        x="datadate",
        y="ni",
        labels={"ni": "净利润 (百万美元)"}
    ).data[0].update(yaxis="y2")
)

# 3. 设置双轴布局
fig2.update_layout(
    yaxis=dict(title="股价 (美元/股)"),
    yaxis2=dict(
        title="净利润 (百万美元)",
        overlaying="y",
        side="right",
        showgrid=False
    ),
    legend_title="指标"
)
st.plotly_chart(fig2, use_container_width=True)