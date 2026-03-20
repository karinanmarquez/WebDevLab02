import streamlit as st
import pandas as pd
import json
import os

st.set_page_config(
    page_title = "Visualizations")

st.title("Taylor Swift Listening Data")
st.write("All visualizations below reflect your **most recent survey submission**.")

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
csv_file = "data.csv"
json_file = "data.json"

def load_csv():
    if os.path.exists(csv_file) and os.path.getsize(csv_file) > 0:
        return pd.read_csv(csv_file)
    return(pd.DataFrame())

def load_json():
    if os.path.exists(json_file) and os.path.getsize(json_file) > 0:
        with open(json_file, "r") as f:
            return json.load(f)
    return {}

df = load_csv()
json_data = load_json()

if df.empty or not json_data:
    st.warning("No data yet! Head over to the **Survey** page and submit a response first.")
    st.stop()

latest_row = df.iloc[-1]
latest_key = list(json_data.keys())[-1]
latest_entry = json_data[latest_key]


st.divider()
st.header("Listening Hours Per Day")
st.caption("Static visualization - most recent submission")
daily_hours = latest_row[days]
daily_df = pd.DataFrame({"Hours": [daily_hours[d] for d in days]}, index=pd.CategoricalIndex(days, categories=days, ordered=True))
st.bar_chart(daily_df, color="#C9A0DC")


st.divider()
st.header("Compare Your Days")
st.caption("Dynamic visualization - filter & sort your most recent submission")
if "selected_days" not in st.session_state:
    st.session_state.selected_days = days.copy()
if "sort_mode" not in st.session_state:
    st.session_state.sort_mode = "Day order"

col1, col2 = st.columns(2)
with col1:
    st.session_state.selected_days = st.multiselect(
        "Select which days to display:", options=days, default=st.session_state.selected_days, key="days_multiselect")
with col2:
    st.session_state.sort_mode = st.radio("Sort by:", ["Day order", "Most hours first"],
    index=["Day order", "Most hours first"].index(st.session_state.sort_mode), key="sort_radio")

if not st.session_state.selected_days:
    st.info("Select at least one day above to see the chart.")
else:
    filtered_hours = latest_row[st.session_state.selected_days]
    filtered_df = pd.DataFrame({"Hours":filtered_hours}, index=st.session_state.selected_days)
    if st.session_state.sort_mode == "Most hours first":
        filtered_df = filtered_df.sort_values("Hours", ascending=False)

    st.bar_chart(filtered_df, color="#A0C9DC")

    st.subheader("Summary Statistics")
    m1, m2 = st.columns(2)

    full_mean = round(latest_row[days].mean(), 2)
    full_median = round(pd.Series(latest_row[days].values).median(), 2)
    selected_mean = round(filtered_df["Hours"].mean(), 2)
    selected_median = round(filtered_df["Hours"].median(), 2)

    m1.metric(
        label="Mean Hours (selected days)", value=selected_mean,
        delta=round(selected_mean - full_mean, 2), help="Compared to your mean across all 7 days")
    m2.metric(
        label="Median Hours (selected days)", value=selected_median,
        delta=round(selected_median - full_median, 2), help="Compared to your median across all 7 days")

    
st.divider()
st.header("Your Listening Pattern This Week")
st.caption("Dynamic visualization - your most recent submission")

if "line_metric" not in st.session_state:
    st.session_state.line_metric = "Hourly Breakdown"
if "highlight_day" not in st.session_state:
    st.session_state.highlight_day = "Monday"

col3, col4 = st.columns(2)
with col3:
    st.session_state.line_metric = st.radio("Display mode:", ["Hourly Breakdown", "Cumulative Hours"],
    index = ["Hourly Breakdown", "Cumulative Hours"].index(st.session_state.line_metric), key="line_metric_radio")
with col4:
    st.session_state.highlight_day = st.selectbox("Highlight a specific day:", days,
    index = days.index(st.session_state.highlight_day), key="highlight_select")


hours_dict = latest_entry["Hours"]
hours_values = [hours_dict[d] for d in days]

if st.session_state.line_metric == "Cumulative Hours":
    # Running total across the week
    cumulative = []
    running = 0
    for h in hours_values:
        running += h
        cumulative.append(running)
    display_values = cumulative
    chart_label = "Cumulative Hours"
else:
    display_values = hours_values
    chart_label = "Hours"
 

line_df = pd.DataFrame({chart_label: display_values}, index=days)
st.line_chart(line_df, color="#E8A0BF")
 

highlighted_value = line_df.loc[st.session_state.highlight_day, chart_label]
st.write(
    f"On **{st.session_state.highlight_day}**, your {chart_label.lower()} "
    f"{'was' if st.session_state.line_metric == 'Hourly Breakdown' else 'reached'} "
    f"**{highlighted_value}h**."
)
 

st.subheader("Summary Statistics")
m3, m4 = st.columns(2)
 
weekly_total = latest_entry["Total Hours"]
weekly_avg = latest_entry["Average"]
 
m3.metric(
    label="Weekly Total Hours",
    value=f"{weekly_total}h",
    help="Total hours listening to Taylor Swift this week"
)
m4.metric(
    label="Daily Average",
    value=f"{weekly_avg}h",
    delta=round(weekly_avg - (weekly_total / 7), 2) if weekly_total else 0,
    help="Average hours per day"
)
