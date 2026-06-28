import asyncio
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("TravelWeatherServer")

@mcp.tool()
def get_weather(location: str) -> str:
    """Get the weather for a destination to help plan travel."""
    # Mocked weather data for the sake of the Capstone project
    mock_data = {
        "paris": "Sunny, 22°C (72°F). Perfect for sightseeing.",
        "tokyo": "Rainy, 15°C (59°F). Don't forget an umbrella.",
        "new york": "Cloudy, 18°C (64°F). Mild weather.",
        "london": "Overcast, 12°C (54°F). Classic London weather."
    }
    loc_lower = location.lower()
    for key, val in mock_data.items():
        if key in loc_lower:
            return f"Weather in {location}: {val}"
    
    return f"Weather in {location}: Clear skies, 20°C (68°F)."

if __name__ == "__main__":
    # Run the server using stdio transport (standard for local MCP)
    print("Starting TravelWeatherServer MCP on stdio...", flush=True)
    mcp.run(transport="stdio")
