from mcp.server import MCPServer
import requests

weather = MCPServer("weather-server")

@weather.tool()
async def get_weather(location: str) -> str:
    """Get current weather information for a city."""

    try:
        url = f"https://wttr.in/{location}?format=j1"

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        current = data["current_condition"][0]
        area = data["nearest_area"][0]

        city = area["areaName"][0]["value"]
        country = area["country"][0]["value"]

        temperature = current["temp_C"]
        condition = current["weatherDesc"][0]["value"]

        return (
            f"Weather in {city}, {country}\n"
            f"Condition: {condition}\n"
            f"Temperature: {temperature}°C"
        )

    except requests.exceptions.RequestException:
        return f"Could not fetch weather information for {location}"
    except (KeyError, IndexError):
        return f"Could not find weather information for {location}"

if __name__== "__main__":
    weather.run()