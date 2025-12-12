#!/usr/bin/env python3
"""
MCP Client for Weather Information (Streamable HTTP Transport)
This client connects to the MCP weather server over HTTP and allows users to query weather data.
"""

import asyncio
import sys

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def main():
    """Main entry point."""
    # Get server URL from command line or use default
    server_url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000"
    mcp_endpoint = f"{server_url}/mcp"

    print(f"Connecting to MCP weather server at {server_url}...")

    # Connect to the server
    async with streamablehttp_client(mcp_endpoint) as (read_stream, write_stream, _):
        async with ClientSession(read_stream, write_stream) as session:
            # Initialize the session
            await session.initialize()
            print("Connected successfully!\n")

            # Welcome message
            print("=" * 60)
            print("Welcome to the MCP Weather Client!")
            print("=" * 60)
            print("Enter a city name to get weather information.")
            print("Type 'quit' to exit.")
            print("=" * 60)
            print()

            # Interactive loop
            while True:
                try:
                    # Get user input
                    city = input("Enter city name (or 'quit' to exit): ").strip()

                    # Check if user wants to quit
                    if city.lower() == 'quit':
                        print("\nThank you for using the MCP Weather Client!")
                        break

                    # Skip empty input
                    if not city:
                        print("Please enter a city name.\n")
                        continue

                    # Get and display weather
                    print(f"\nFetching weather for {city}...\n")

                    result = await session.call_tool("get_weather", arguments={"city": city})

                    # Display the result
                    if result.content:
                        print(result.content[0].text)
                    else:
                        print("No weather data available")
                    print()

                except KeyboardInterrupt:
                    print("\n\nGoodbye!")
                    break
                except EOFError:
                    print("\n\nGoodbye!")
                    break
                except Exception as e:
                    print(f"\nError: {e}\n")

    return 0

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)