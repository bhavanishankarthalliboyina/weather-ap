"""
Main FastAPI application for Weather App Backend.
Provides REST API endpoints for weather data retrieval.
"""

import logging
from typing import Dict, Any
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from weather import weather_service
from cache import weather_cache

# Configure logging
logger = logging.getLogger(__name__)

# Create FastAPI application instance
app = FastAPI(
    title="Weather API",
    description="A simple weather API that fetches weather data from OpenWeatherMap",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend URL
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

@app.get("/")
async def root() -> Dict[str, str]:
    """
    Root endpoint that returns a welcome message.
    
    Returns:
        Dict[str, str]: Welcome message
    """
    return {
        "message": "Welcome to Weather API!",
        "description": "Use /weather?city={city_name} to get weather information",
        "example": "/weather?city=London"
    }

@app.get("/weather")
async def get_weather(
    city: str = Query(..., description="Name of the city to get weather for")
) -> Dict[str, Any]:
    """
    Get weather data for a specific city.
    
    Args:
        city (str): Name of the city to get weather for
        
    Returns:
        Dict[str, Any]: Weather data including temperature, humidity, description, and wind speed
        
    Raises:
        HTTPException: If city not found or API request fails
    """
    try:
        # Get weather data using the weather service
        weather_data = weather_service.get_weather(city)
        
        logger.info(f"Successfully retrieved weather data for {city}")
        return weather_data
        
    except ValueError as e:
        # Handle city not found error
        if "City not found" in str(e):
            logger.warning(f"City not found: {city}")
            raise HTTPException(
                status_code=404,
                detail={"error": "City not found"}
            )
        elif "Invalid API key" in str(e):
            logger.error("Invalid API key error")
            raise HTTPException(
                status_code=500,
                detail={"error": "Weather service configuration error"}
            )
        elif "API rate limit exceeded" in str(e):
            logger.error("API rate limit exceeded")
            raise HTTPException(
                status_code=429,
                detail={"error": "API rate limit exceeded. Please try again later."}
            )
        else:
            logger.error(f"Value error for {city}: {str(e)}")
            raise HTTPException(
                status_code=400,
                detail={"error": str(e)}
            )
            
    except Exception as e:
        # Handle other unexpected errors
        logger.error(f"Unexpected error getting weather for {city}: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail={"error": "Internal server error"}
        )

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """
    Custom exception handler for HTTP exceptions.
    Returns consistent error response format.
    """
    return JSONResponse(
        status_code=exc.status_code,
        content=exc.detail
    )

@app.get("/health")
async def health_check() -> Dict[str, str]:
    """
    Health check endpoint to verify the API is running.
    
    Returns:
        Dict[str, str]: Health status
    """
    return {"status": "healthy", "service": "weather-api"}

@app.get("/cache/stats")
async def cache_stats() -> Dict[str, Any]:
    """
    Get cache statistics.
    
    Returns:
        Dict[str, Any]: Cache statistics including total entries, valid entries, etc.
    """
    return weather_cache.get_stats()

@app.delete("/cache")
async def clear_cache() -> Dict[str, str]:
    """
    Clear all cache entries.
    
    Returns:
        Dict[str, str]: Confirmation message
    """
    weather_cache.clear()
    return {"message": "Cache cleared successfully"}

if __name__ == "__main__":
    import uvicorn
    
    # Run the application directly
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
