"""
Configuration module for Weather App Backend.
Handles API key management and environment variables.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class to store application settings."""
    
    # OpenWeatherMap API configuration
    OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
    OPENWEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
    
    # API request parameters
    UNITS = "metric"  # Use metric units (Celsius, m/s, etc.)
    
    @classmethod
    def get_api_key(cls):
        """
        Get the API key from environment variables.
        Reloads environment variables to pick up changes.
        """
        load_dotenv()  # Reload environment variables
        return os.getenv("OPENWEATHER_API_KEY")
    
    @classmethod
    def validate_api_key(cls):
        """
        Validate that the API key is set.
        Raises ValueError if API key is missing.
        """
        api_key = cls.get_api_key()
        if not api_key or api_key == "your_actual_api_key_here":
            raise ValueError(
                "OpenWeatherMap API key not found! "
                "Please set OPENWEATHER_API_KEY environment variable "
                "or create a .env file with the API key."
            )
    
    @classmethod
    def get_weather_url(cls, city: str) -> str:
        """
        Construct the OpenWeatherMap API URL for a given city.
        
        Args:
            city (str): Name of the city to get weather for
            
        Returns:
            str: Complete API URL with parameters
        """
        api_key = cls.get_api_key()
        return (
            f"{cls.OPENWEATHER_BASE_URL}"
            f"?q={city}"
            f"&appid={api_key}"
            f"&units={cls.UNITS}"
        )
