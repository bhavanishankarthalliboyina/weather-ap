"""
Mock weather data for fallback when API rate limit is exceeded.
"""

def get_mock_weather_data(city: str) -> dict:
    """
    Return mock weather data for demonstration purposes.
    
    Args:
        city (str): Name of the city
        
    Returns:
        dict: Mock weather data
    """
    mock_data = {
        "city": city,
        "temperature": 22.5,
        "humidity": 65,
        "description": "Partly Cloudy",
        "wind_speed": 3.2
    }
    return mock_data
