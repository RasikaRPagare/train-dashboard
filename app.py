import streamlit as st
import pandas as pd

# -------------------------------
# API RESPONSE (Simulated)
# -------------------------------
api_response = {
    "train_name": "Rajdhani Express",
    "train_number": "12301",
    "route": [
        {"station": "New Delhi",      "arrival": "Source",      "departure": "07:05"},
        {"station": "Kanpur Central", "arrival": "10:10",       "departure": "10:15"},
        {"station": "Allahabad Jn",   "arrival": "12:00",       "departure": "12:10"},
        {"station": "Patna Jn",       "arrival": "16:30",       "departure": "16:40"},
        {"station": "Howrah Jn",      "arrival": "21:30",       "departure": "Destination"}
    ]
}

# -------------------------------
# PARSE DATA INTO DATAFRAME
# -------------------------------
route_data = []

for stop in api_response["route"]:
    route_data.append({
        "Station": stop["station"],
        "Arrival": stop["arrival"],
        "Departure": stop["departure"]
    })

df = pd.DataFrame(route_data)

# -------------------------------
# APP UI
# -------------------------------
st.set_page_config(page_title="Train Dashboard", layout="centered")

# Title Section
st.title(f"🚆 {api_response['train_name']}")
st.subheader(f"Train Number: {api_response['train_number']}")

# Insights
st.markdown(f"**Total Stops:** {len(df)}")

# -------------------------------
# FILTER OPTION
# -------------------------------
show_major_only = st.checkbox("Show only first 3 major stops")

if show_major_only:
    st.dataframe(df.head(3), use_container_width=True)
else:
    st.dataframe(df, use_container_width=True)

# -------------------------------
# STATION SELECTOR
# -------------------------------
station_list = df["Station"].tolist()
selected_station = st.selectbox("Select a station", station_list)

selected_row = df[df["Station"] == selected_station].iloc[0]

# Clean Arrival / Departure display
arrival = selected_row["Arrival"]
departure = selected_row["Departure"]

if arrival == "Source":
    arrival = "— (Train Starts Here)"
if departure == "Destination":
    departure = "— (Train Ends Here)"

# -------------------------------
# DISPLAY SELECTED STATION INFO
# -------------------------------
st.markdown(f"### 📍 Selected Station: {selected_station}")

st.text(f"Arrival Time: {arrival}")
st.text(f"Departure Time: {departure}")