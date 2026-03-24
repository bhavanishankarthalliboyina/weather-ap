"""
Weather module for Weather App Backend.
Handles API calls to OpenWeatherMap and data processing.
"""

import requests
import logging
from typing import Dict, Optional, Any
from config import Config
from cache import weather_cache
from mock_weather import get_mock_weather_data

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class WeatherService:
    """Service class to handle weather data operations."""
    
    def __init__(self):
        """Initialize the weather service."""
        # Validate API key on initialization
        Config.validate_api_key()
        self.session = requests.Session()
        # Set timeout for API requests (10 seconds)
        self.timeout = 10
    
    def fetch_weather_data(self, city: str) -> Dict[str, Any]:
        """
        Fetch weather data from OpenWeatherMap API for a given city.
        
        Args:
            city (str): Name of the city to get weather for
            
        Returns:
            Dict[str, Any]: Raw weather data from API
            
        Raises:
            requests.exceptions.RequestException: If API request fails
            ValueError: If city is not found or API returns error
        """
        # Construct API URL
        url = Config.get_weather_url(city)
        
        logger.info(f"Fetching weather data for city: {city}")
        
        try:
            # Make API request
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()  # Raise exception for HTTP errors
            
            data = response.json()
            logger.info(f"Successfully fetched weather data for {city}")
            return data
            
        except requests.exceptions.Timeout:
            logger.error(f"Request timeout for city: {city}")
            raise requests.exceptions.RequestException("Request timed out")
            
        except requests.exceptions.ConnectionError:
            logger.error(f"Connection error for city: {city}")
            raise requests.exceptions.RequestException("Connection failed")
            
        except requests.exceptions.HTTPError as e:
            if response.status_code == 404:
                logger.warning(f"City not found: {city}")
                raise ValueError("City not found")
            elif response.status_code == 401:
                logger.error("Invalid API key")
                raise ValueError("Invalid API key")
            elif response.status_code == 429:
                logger.error("API rate limit exceeded")
                raise ValueError("API rate limit exceeded. Please try again later.")
            else:
                logger.error(f"HTTP error {response.status_code} for city: {city}")
                raise requests.exceptions.RequestException(f"HTTP error: {response.status_code}")
    
    def format_weather_data(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Format raw weather data into a clean JSON response.
        
        Args:
            raw_data (Dict[str, Any]): Raw weather data from OpenWeatherMap API
            
        Returns:
            Dict[str, Any]: Formatted weather data
        """
        try:
            # Extract relevant information from raw data
            formatted_data = {
                "city": raw_data["name"],
                "temperature": round(raw_data["main"]["temp"], 1),
                "humidity": raw_data["main"]["humidity"],
                "description": raw_data["weather"][0]["description"].title(),
                "wind_speed": raw_data["wind"]["speed"]
            }
            
            logger.info(f"Successfully formatted weather data for {formatted_data['city']}")
            return formatted_data
            
        except KeyError as e:
            logger.error(f"Missing key in weather data: {e}")
            raise ValueError("Invalid weather data format")
    
    def get_weather(self, city: str) -> Dict[str, Any]:
        """
        Get formatted weather data for a city.
        Uses caching to avoid repeated API calls.
        Falls back to mock data if API rate limit is exceeded.
        
        Args:
            city (str): Name of the city to get weather for
            
        Returns:
            Dict[str, Any]: Formatted weather data
            
        Raises:
            ValueError: If city not found or data format is invalid
            requests.exceptions.RequestException: If API request fails
        """
        try:
            # Check cache first
            cached_data = weather_cache.get(city)
            if cached_data:
                return cached_data
            
            # Fetch raw weather data
            raw_data = self.fetch_weather_data(city)
            
            # Format the data
            formatted_data = self.format_weather_data(raw_data)
            
            # Cache the result
            weather_cache.set(city, formatted_data)
            
            return formatted_data
            
        except ValueError as e:
            if "API rate limit exceeded" in str(e):
                logger.warning(f"API rate limit exceeded for {city}, using mock data")
                return get_mock_weather_data(city)
            else:
                # Re-raise other ValueErrors
                logger.error(f"Error getting weather for {city}: {str(e)}")
                raise
        except (requests.exceptions.RequestException) as e:
            logger.error(f"Network error getting weather for {city}: {str(e)}")
            # Return mock data for network errors too
            return get_mock_weather_data(city)

# Create a global weather service instance
weather_service = WeatherService()
