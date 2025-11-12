from .api import get_weather
from .formatter import format_weather

def run():
    """
    CLI interface for weather app.
    """
    print("=== Weather Report Console App ===")
    city = input("Enter city name: ")

    # Fetch weather
    weather_data = get_weather(city)

    # Format and print output
    print(format_weather(weather_data))


# Run CLI when executed directly
if __name__ == "__main__":
    run()
