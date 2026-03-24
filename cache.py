"""
Caching module for Weather App Backend.
Provides in-memory caching with optional JSON file persistence.
"""

import json
import time
import logging
from typing import Dict, Any, Optional
from pathlib import Path

logger = logging.getLogger(__name__)

class WeatherCache:
    """Simple in-memory cache with optional file persistence."""
    
    def __init__(self, cache_file: str = "weather_cache.json", ttl: int = 300):
        """
        Initialize the cache.
        
        Args:
            cache_file (str): File to persist cache data (optional)
            ttl (int): Time to live for cache entries in seconds (default: 5 minutes)
        """
        self.cache_file = Path(cache_file)
        self.ttl = ttl
        self._cache: Dict[str, Dict[str, Any]] = {}
        self._load_cache()
    
    def _load_cache(self) -> None:
        """Load cache from file if it exists."""
        try:
            if self.cache_file.exists():
                with open(self.cache_file, 'r', encoding='utf-8') as f:
                    self._cache = json.load(f)
                logger.info(f"Loaded {len(self._cache)} cached entries from {self.cache_file}")
        except (json.JSONDecodeError, IOError) as e:
            logger.warning(f"Failed to load cache file: {e}")
            self._cache = {}
    
    def _save_cache(self) -> None:
        """Save cache to file."""
        try:
            with open(self.cache_file, 'w', encoding='utf-8') as f:
                json.dump(self._cache, f, indent=2)
            logger.debug(f"Saved cache to {self.cache_file}")
        except IOError as e:
            logger.warning(f"Failed to save cache file: {e}")
    
    def _is_expired(self, timestamp: float) -> bool:
        """Check if a cache entry has expired."""
        return time.time() - timestamp > self.ttl
    
    def get(self, city: str) -> Optional[Dict[str, Any]]:
        """
        Get cached weather data for a city.
        
        Args:
            city (str): City name
            
        Returns:
            Optional[Dict[str, Any]]: Cached weather data or None if not found/expired
        """
        city_lower = city.lower()
        
        if city_lower not in self._cache:
            return None
        
        cache_entry = self._cache[city_lower]
        
        # Check if entry has expired
        if self._is_expired(cache_entry['timestamp']):
            del self._cache[city_lower]
            self._save_cache()
            logger.info(f"Cache expired for {city}")
            return None
        
        logger.info(f"Cache hit for {city}")
        return cache_entry['data']
    
    def set(self, city: str, data: Dict[str, Any]) -> None:
        """
        Cache weather data for a city.
        
        Args:
            city (str): City name
            data (Dict[str, Any]): Weather data to cache
        """
        city_lower = city.lower()
        
        self._cache[city_lower] = {
            'data': data,
            'timestamp': time.time()
        }
        
        self._save_cache()
        logger.info(f"Cached weather data for {city}")
    
    def clear(self) -> None:
        """Clear all cache entries."""
        self._cache.clear()
        self._save_cache()
        logger.info("Cache cleared")
    
    def get_stats(self) -> Dict[str, Any]:
        """Get cache statistics."""
        current_time = time.time()
        valid_entries = sum(
            1 for entry in self._cache.values()
            if not self._is_expired(entry['timestamp'])
        )
        
        return {
            'total_entries': len(self._cache),
            'valid_entries': valid_entries,
            'expired_entries': len(self._cache) - valid_entries,
            'ttl_seconds': self.ttl
        }

# Global cache instance
weather_cache = WeatherCache()
