#!/usr/bin/env python3
"""
MCP Server for Weather Information (Streamable HTTP Transport)
This server provides weather data for cities using the Model Context Protocol over HTTP.
"""

import random
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("weather-server")

# Mock weather data for demonstration
WEATHER_CONDITIONS = ["Sunny", "Partly Cloudy", "Cloudy", "Rainy", "Stormy", "Snowy", "Foggy"]
WIND_DIRECTIONS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]


@mcp.tool()
def get_weather(city: str) -> str:
    """Get current weather information for a specific city.

    Args:
        city: The name of the city to get weather for
    """
    # Generate random weather data
    temperature = random.randint(-10, 35)
    condition = random.choice(WEATHER_CONDITIONS)
    humidity = random.randint(30, 90)
    wind_speed = random.randint(0, 50)
    wind_direction = random.choice(WIND_DIRECTIONS)

    # Format the weather report
    weather_report = f"""
Weather Report for {city}
{'=' * (20 + len(city))}
Temperature: {temperature}°C
Condition: {condition}
Humidity: {humidity}%
Wind: {wind_speed} km/h {wind_direction}
"""

    return weather_report.strip()


def main():
    """Main entry point."""
    # Run the server with Streamable HTTP transport
    print("Starting Weather MCP Server with Streamable HTTP...")
    print("Server will be available at: http://localhost:8000")
    print("MCP endpoint: http://localhost:8000/mcp")

    mcp.run(transport='streamable-http')


if __name__ == "__main__":
    main()
