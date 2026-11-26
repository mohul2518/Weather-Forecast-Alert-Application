
import streamlit as st

from src.weather_api import get_weather_for_city
from src.data_processor import (
    process_current_weather,
    process_hourly_forecast,
    process_daily_forecast
)
from src.forecast import (
    analyze_daily_forecast,
    analyze_hourly_forecast
)
from src.alert_engine import check_weather_alerts


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Weather Forecast & Alert System",
    page_icon="🌦️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS - ROYAL BLUE THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #f3f6ff;
}

section[data-testid="stSidebar"] {
    background-color: #102f65;
}

section[data-testid="stSidebar"] * {
    color: white;
}

.main-title {
    background: linear-gradient(120deg, #102f65, #2563eb);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
}

.main-title h1 {
    color: white;
    font-size: 35px;
}

.main-title p {
    color: #e0eaff;
    font-size: 16px;
}

h1, h2, h3 {
    color: #123b78;
}

[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #d9e4ff;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(20, 50, 100, 0.08);
}

.stButton > button {
    background-color: #174ea6;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}

.stButton > button:hover {
    background-color: #0b3475;
    color: white;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #d9e4ff;
    border-radius: 10px;
}

.footer {
    text-align: center;
    color: #52709d;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# WEATHER DESCRIPTION FUNCTION
# ==========================================

def get_weather_description(code):

    descriptions = {
        0: "Clear Sky ☀️",
        1: "Mainly Clear 🌤️",
        2: "Partly Cloudy ⛅",
        3: "Overcast ☁️",
        45: "Fog 🌫️",
        48: "Depositing Rime Fog",
        51: "Light Drizzle 🌦️",
        53: "Moderate Drizzle 🌦️",
        55: "Dense Drizzle 🌧️",
        61: "Slight Rain 🌧️",
        63: "Moderate Rain 🌧️",
        65: "Heavy Rain 🌧️",
        71: "Slight Snow ❄️",
        73: "Moderate Snow ❄️",
        75: "Heavy Snow ❄️",
        80: "Rain Showers 🌦️",
        81: "Moderate Rain Showers 🌧️",
        82: "Heavy Rain Showers ⛈️",
        95: "Thunderstorm ⛈️",
        96: "Thunderstorm with Hail",
        99: "Heavy Thunderstorm with Hail"
    }

    return descriptions.get(code, "Weather information unavailable")


# ==========================================
# SAFE VALUE FORMATTER
# ==========================================

def format_value(value, unit=""):

    if value is None:
        return "N/A"

    return f"{value}{unit}"


# ==========================================
# DASHBOARD HEADER
# ==========================================

st.markdown("""
<style>
.dashboard-header {
    background: linear-gradient(120deg, #102f65, #2563eb);
    padding: 30px;
    border-radius: 15px;
    text-align: center;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="dashboard-header">'
    '<h1 style="color:white;">🌦️ WEATHER FORECAST & ALERT SYSTEM</h1>'
    '<p style="color:white;">Real-Time Weather Monitoring | '
    'Weather Forecasting | Intelligent Weather Alerts</p>'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🌤️ Weather Dashboard")

st.sidebar.markdown("---")

st.sidebar.subheader("About This Project")

st.sidebar.write(
    "This application provides real-time weather "
    "information, seven-day forecasts, weather alerts "
    "and graphical weather analysis."
)

st.sidebar.markdown("---")

st.sidebar.write("**Features**")

st.sidebar.write("🌡️ Current Weather")
st.sidebar.write("📅 Seven-Day Forecast")
st.sidebar.write("⏰ Hourly Forecast")
st.sidebar.write("🚨 Weather Alerts")
st.sidebar.write("📊 Weather Visualizations")

st.sidebar.markdown("---")

st.sidebar.caption("Data source: Open-Meteo API")


# ==========================================
# CITY SEARCH
# ==========================================

st.subheader("📍 Search Weather by City")

with st.form("weather_search_form"):

    city_name = st.text_input(
        "Enter City Name",
        value="Bengaluru",
        placeholder="Example: Bengaluru, Mumbai, Delhi"
    )

    search_button = st.form_submit_button(
        "🔍 Get Weather Information",
        use_container_width=True
    )


# ==========================================
# FETCH WEATHER INFORMATION
# ==========================================

if search_button:

    if not city_name.strip():

        st.warning("Please enter a city name.")

    else:

        with st.spinner("Fetching weather information..."):

            result = get_weather_for_city(city_name.strip())

        if result is None:

            st.error(
                "Unable to retrieve weather information. "
                "Please check the city name and internet connection."
            )

        else:

            location = result["location"]
            weather_data = result["weather"]

            current_data = process_current_weather(weather_data)

            hourly_data = process_hourly_forecast(weather_data)

            daily_data = process_daily_forecast(weather_data)

            st.success(
                f"Weather information for "
                f"{location['name']}, {location['country']}"
            )

            # ==========================================
            # CURRENT WEATHER
            # ==========================================

            st.header("🌤️ Current Weather")

            current = weather_data.get("current", {})

            weather_code = current.get("weather_code")

            st.subheader(
                get_weather_description(weather_code)
            )

            st.caption(
                f"Local date and time: "
                f"{format_value(current_data.get('Date and Time'))}"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "🌡️ Temperature",
                format_value(
                    current_data.get("Temperature (°C)"),
                    " °C"
                )
            )

            col2.metric(
                "🤗 Feels Like",
                format_value(
                    current_data.get("Feels Like (°C)"),
                    " °C"
                )
            )

            col3.metric(
                "💧 Humidity",
                format_value(
                    current_data.get("Humidity (%)"),
                    "%"
                )
            )

            col4, col5, col6 = st.columns(3)

            col4.metric(
                "💨 Wind Speed",
                format_value(
                    current_data.get("Wind Speed (km/h)"),
                    " km/h"
                )
            )

            col5.metric(
                "🌧️ Precipitation",
                format_value(
                    current_data.get("Precipitation (mm)"),
                    " mm"
                )
            )

            col6.metric(
                "📍 Location",
                location["name"]
            )

            # ==========================================
            # WEATHER ALERTS
            # ==========================================

            st.markdown("---")

            st.header("🚨 Weather Alert Center")

            alerts = check_weather_alerts(
                current_data,
                hourly_data,
                daily_data
            )

            for alert in alerts:

                message = (
                    f"**{alert['type']} — {alert['severity']}**\n\n"
                    f"{alert['message']}"
                )

                if alert["severity"] == "CRITICAL":

                    st.error(message)

                elif alert["severity"] == "WARNING":

                    st.warning(message)

                else:

                    st.info(message)

            # ==========================================
            # HOURLY FORECAST
            # ==========================================

            st.markdown("---")

            st.header("⏰ Hourly Weather Forecast")

            if not hourly_data.empty:

                st.subheader("Hourly Temperature Trend")

                temperature_chart = hourly_data.set_index(
                    "Date and Time"
                )[["Temperature (°C)"]]

                st.line_chart(temperature_chart)

                st.subheader("Hourly Forecast Details")

                st.dataframe(
                    hourly_data.head(24),
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info("Hourly forecast data is unavailable.")

            # ==========================================
            # DAILY FORECAST
            # ==========================================

            st.markdown("---")

            st.header("📅 Seven-Day Weather Forecast")

            if not daily_data.empty:

                st.dataframe(
                    daily_data,
                    use_container_width=True,
                    hide_index=True
                )

                chart_col1, chart_col2 = st.columns(2)

                with chart_col1:

                    st.subheader("🌡️ Daily Temperature")

                    daily_temperature = daily_data.set_index(
                        "Date"
                    )[
                        [
                            "Maximum Temperature (°C)",
                            "Minimum Temperature (°C)"
                        ]
                    ]

                    st.line_chart(daily_temperature)

                with chart_col2:

                    st.subheader("🌧️ Expected Rainfall")

                    daily_rainfall = daily_data.set_index(
                        "Date"
                    )[["Rainfall (mm)"]]

                    st.bar_chart(daily_rainfall)

            else:

                st.info("Daily forecast data is unavailable.")

            # ==========================================
            # FORECAST ANALYSIS
            # ==========================================

            st.markdown("---")

            st.header("📊 Weather Forecast Analysis")

            daily_analysis = analyze_daily_forecast(daily_data)

            hourly_analysis = analyze_hourly_forecast(hourly_data)

            analysis_col1, analysis_col2 = st.columns(2)

            with analysis_col1:

                st.subheader("📅 Daily Forecast Analysis")

                for key, value in daily_analysis.items():

                    st.write(f"**{key}:** {value}")

            with analysis_col2:

                st.subheader("⏰ Hourly Forecast Analysis")

                for key, value in hourly_analysis.items():

                    st.write(f"**{key}:** {value}")

            # ==========================================
            # COMPLETION MESSAGE
            # ==========================================

            st.markdown("---")

            st.success(
                "Weather dashboard generated successfully!"
            )


else:

    st.info(
        "👆 Enter a city name and click "
        "'Get Weather Information' to view the dashboard."
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown("""
<div class="footer">

    <p><b>Weather Forecast & Alert Application</b></p>

    <p>Developed using Python and Streamlit</p>

    <p>Weather data powered by Open-Meteo API</p>

</div>
""", unsafe_allow_html=True)
