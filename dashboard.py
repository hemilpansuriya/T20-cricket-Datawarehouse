import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

# 1. Database Connection (Cached to prevent reconnecting on every click)
@st.cache_resource
def get_connection():
    return create_engine('postgresql://airflow:airflow@localhost:5432/cricket_warehouse')

engine = get_connection()

st.set_page_config(page_title="T20 Pro Analytics", layout="wide")
st.title("🏏 T20 International Match Center")

# 2. Sidebar Data Loading (Cached for speed)
@st.cache_data
def get_match_list():
    query = "SELECT match_id, date, team_1, team_2 FROM matchwise_data ORDER BY date DESC"
    df = pd.read_sql(query, engine)
    df['label'] = df['date'].astype(str) + ": " + df['team_1'] + " vs " + df['team_2']
    return df

df_matches = get_match_list()
selected_label = st.sidebar.selectbox("Select a Match", df_matches['label'])
selected_id = df_matches[df_matches['label'] == selected_label]['match_id'].values[0]

# 3. Fetch Match Data
@st.cache_data
def get_ball_by_ball(m_id):
    query = f"SELECT * FROM deliverywise_data WHERE match_id = {m_id}"
    return pd.read_sql(query, engine)

df = get_ball_by_ball(selected_id)

# 4. Top-Level Metrics
st.markdown("---")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Score", f"{df['total_runs'].sum()}/{df['player_dismissed'].count()}")
c2.metric("Extras", df['extra_runs'].sum())
c3.metric("Boundaries (4s/6s)", len(df[df['batsman_runs'].isin([4, 6])]))
c4.metric("Dots", len(df[df['total_runs'] == 0]))

# 5. Visualizations
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Innings Run Progression")
    df['cum_runs'] = df.groupby('innings_number')['total_runs'].cumsum()
    fig_runs = px.line(df, x='over_number', y='cum_runs', color='innings_number', template="plotly_dark")
    st.plotly_chart(fig_runs, use_container_width=True)

with col_right:
    st.subheader("Top Run Scorers")
    batter_stats = df.groupby('batter')['batsman_runs'].sum().sort_values(ascending=False).head(5)
    fig_bat = px.bar(batter_stats, orientation='h', color_discrete_sequence=['#FFA500'])
    st.plotly_chart(fig_bat, use_container_width=True)