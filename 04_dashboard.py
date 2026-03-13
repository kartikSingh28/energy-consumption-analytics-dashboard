
import os
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
import streamlit as st

# ── Page Config ──────────────────────────────────────────────
st.set_page_config(
    page_title="India Energy Consumption Analytics",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "consumption.db")

# ── Load Data ────────────────────────────────────────────────
@st.cache_resource
def get_engine():
    return create_engine(f"sqlite:///{DB_PATH}", echo=False)

@st.cache_data
def load_data():
    with get_engine().connect() as conn:
        df = pd.read_sql("SELECT * FROM consumption", conn)
    df["Dates"] = pd.to_datetime(df["Dates"])
    return df

df_full = load_data()

# ── Sidebar ──────────────────────────────────────────────────
st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/3103/3103446.png",
    width=90
)

st.sidebar.title("⚡ Dashboard Controls")

all_years = sorted(df_full["Year"].unique())
all_regions = sorted(df_full["Region_Full"].unique())
all_states = sorted(df_full["States"].unique())

sel_years = st.sidebar.multiselect("Year", all_years, default=all_years)
sel_regions = st.sidebar.multiselect("Region", all_regions, default=all_regions)
sel_states = st.sidebar.multiselect("State", all_states, default=all_states)

N_val = st.sidebar.slider("Top N / Bottom N", 5, 20, 10)

df = df_full[
    df_full["Year"].isin(sel_years) &
    df_full["Region_Full"].isin(sel_regions) &
    df_full["States"].isin(sel_states)
]

# ── Header ───────────────────────────────────────────────────
st.markdown(
    "<h1 style='text-align:center;color:#1f4e79;'>⚡ India Energy Insights Dashboard</h1>"
    "<p style='text-align:center;color:#7f8c8d;font-size:16px;'>"
    "Interactive analysis of electricity usage across Indian states (2019–2020)</p>",
    unsafe_allow_html=True
)

st.markdown("---")

# ── KPI Section ──────────────────────────────────────────────
st.subheader("📊 Key Performance Indicators")

col1, col2, col3, col4, col5, col6 = st.columns(6)

total = df["Usage"].sum()
avg_day = df.groupby(["Dates", "States"])["Usage"].sum().mean()
max_st = df.groupby("States")["Usage"].sum().idxmax()
min_st = df.groupby("States")["Usage"].sum().idxmin()
top_region = df.groupby("Region_Full")["Usage"].sum().idxmax()

yoy = None
if 2019 in sel_years and 2020 in sel_years:
    u19 = df[df["Year"] == 2019]["Usage"].sum()
    u20 = df[df["Year"] == 2020]["Usage"].sum()
    yoy = ((u20 - u19) / u19) * 100 if u19 else None

col1.metric("Total Consumption (MU)", f"{total:,.0f}")
col2.metric("Avg Daily per State", f"{avg_day:,.1f}")
col3.metric("Highest State", max_st)
col4.metric("Lowest State", min_st)
col5.metric("Top Region", top_region)
col6.metric("YoY Change", f"{yoy:+.1f}%" if yoy else "N/A")

st.markdown("---")

# ── State-wise Consumption ───────────────────────────────────
st.subheader("🗺️ State-wise Electricity Consumption")

d = df.groupby("States")["Usage"].sum().reset_index().sort_values("Usage")

fig = px.bar(
    d,
    x="Usage",
    y="States",
    orientation="h",
    color="Usage",
    color_continuous_scale="Turbo",
    height=600
)

fig.update_layout(plot_bgcolor="white", paper_bgcolor="white")

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ── Region Analysis ──────────────────────────────────────────
st.subheader("🌍 Region-wise Consumption")

rd = df.groupby(["Region_Full", "Year"])["Usage"].sum().reset_index()

fig = px.bar(
    rd,
    x="Region_Full",
    y="Usage",
    color="Year",
    barmode="group",
    color_discrete_sequence=["#4C72B0", "#DD8452"]
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ── Monthly Trends ───────────────────────────────────────────
st.subheader("📅 Monthly Consumption Trends")

md = df.groupby(["Year", "Month_Name"])["Usage"].sum().reset_index()

fig = px.line(
    md,
    x="Month_Name",
    y="Usage",
    color="Year",
    markers=True,
    color_discrete_sequence=["#3498db", "#e67e22"]
)

fig.update_layout(
    plot_bgcolor="white",
    paper_bgcolor="white",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ── Daily Trend (New Insight) ─────────────────────────────────
st.subheader("📈 Daily Electricity Demand Trend")

daily = df.groupby("Dates")["Usage"].sum().reset_index()

fig = px.line(
    daily,
    x="Dates",
    y="Usage",
    title="Daily Electricity Consumption Trend",
    color_discrete_sequence=["#2ecc71"]
)

fig.update_layout(
    plot_bgcolor="white",
    paper_bgcolor="white",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ── Top / Bottom States ──────────────────────────────────────
st.subheader(f"🏆 Top {N_val} & Bottom {N_val} States")

state_totals = df.groupby("States")["Usage"].sum().reset_index()

top_df = state_totals.nlargest(N_val, "Usage")
bot_df = state_totals.nsmallest(N_val, "Usage")

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        top_df.sort_values("Usage"),
        x="Usage",
        y="States",
        orientation="h",
        color="Usage",
        color_continuous_scale="Greens"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        bot_df,
        x="Usage",
        y="States",
        orientation="h",
        color="Usage",
        color_continuous_scale="Reds"
    )
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ── Data Table ───────────────────────────────────────────────
st.subheader("📋 Filtered Dataset")

st.dataframe(df, use_container_width=True)

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇ Download Data",
    csv,
    "filtered_consumption.csv",
    "text/csv"
)

# ── Footer ───────────────────────────────────────────────────
st.markdown("---")

st.markdown(
    "<p style='text-align:center;color:#95a5a6;'>"
    "Energy Analytics Dashboard | Electricity Consumption Trends in India | Built with Streamlit</p>",
    unsafe_allow_html=True
)

