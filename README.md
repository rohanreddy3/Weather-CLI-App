# Weather CLI App

A command-line weather app built with Python that fetches 
real-time weather data using the OpenWeatherMap API.

## Features
- Get current weather for any city
- Compare weather between two cities
- Save weather data to JSON file
- Handles errors gracefully (invalid city, no internet, bad key)

## Tech Stack
- Python
- requests library
- OpenWeatherMap API
- python-dotenv

## Setup

1. Clone the repo
2. Install dependencies:
   pip install requests python-dotenv

3. Create a .env file:
   OWM_API_KEY=your_api_key_here

4. Run:
   python app.py

## What I learned
- REST API integration using Python requests
- JSON parsing and nested data extraction
- API key management with .env files
- Error handling for network requests
- Reading and using API documentation