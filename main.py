
from src.weather_api import get_weather_for_city

from src.data_processor import (
    process_current_weather,
    process_hourly_forecast,
    process_daily_forecast,
    display_current_weather,
    display_forecast
)

from src.forecast import (
    analyze_daily_forecast,
    analyze_hourly_forecast,
    display_analysis
)

from src.alert_engine import (
    check_weather_alerts,
    display_alerts
)

from src.visualization import generate_all_charts


def main():

    print("=" * 55)
    print("       WEATHER FORECAST & ALERT APPLICATION")
    print("=" * 55)

    city_name = input("\nEnter city name: ").strip()

    if not city_name:
        print("Please enter a valid city name.")
        return

    print("\nFetching weather information...")

    result = get_weather_for_city(city_name)

    if result is None:
        print("Unable to retrieve weather information.")
        return

    location = result["location"]
    weather = result["weather"]

    print("\nWeather retrieved successfully!")
    print(f"City: {location['name']}")
    print(f"Country: {location['country']}")

    # PHASE 4: DATA PROCESSING

    current_data = process_current_weather(weather)
    hourly_data = process_hourly_forecast(weather)
    daily_data = process_daily_forecast(weather)

    display_current_weather(current_data)

    display_forecast(
        hourly_data.head(12),
        "NEXT 12 HOURS FORECAST"
    )

    display_forecast(
        daily_data,
        "7-DAY WEATHER FORECAST"
    )

    # PHASE 5: WEATHER ANALYSIS

    daily_analysis = analyze_daily_forecast(daily_data)

    display_analysis(daily_analysis)

    hourly_analysis = analyze_hourly_forecast(hourly_data)

    print("\n========== HOURLY ANALYSIS ==========")

    if hourly_analysis:
        for key, value in hourly_analysis.items():
            print(f"{key}: {value}")

    # PHASE 6: WEATHER ALERTS

    alerts = check_weather_alerts(
        current_data,
        hourly_data,
        daily_data
    )

    display_alerts(alerts)

    # PHASE 7: WEATHER VISUALIZATION

    generate_all_charts(
        hourly_data,
        daily_data,
        location["name"]
    )

    print("\n" + "=" * 55)
    print("WEATHER APPLICATION EXECUTION COMPLETED!")
    print("=" * 55)


if __name__ == "__main__":
    main()
