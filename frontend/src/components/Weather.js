import React, { useState } from 'react';
import axios from 'axios';
import { Cloud, CloudRain, Sun, Wind, Droplets, Thermometer, Search, Loader, AlertCircle, X } from 'lucide-react';

const Weather = () => {
  const [city, setCity] = useState('');
  const [weather, setWeather] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [searchHistory, setSearchHistory] = useState([]);

  const API_BASE_URL = process.env.NODE_ENV === 'production' 
    ? '/api' 
    : 'http://localhost:8000';

  const getWeatherIcon = (description) => {
    const desc = description.toLowerCase();
    if (desc.includes('clear') || desc.includes('sun')) {
      return <Sun className="w-16 h-16 text-yellow-400" />;
    } else if (desc.includes('rain') || desc.includes('drizzle')) {
      return <CloudRain className="w-16 h-16 text-blue-400" />;
    } else if (desc.includes('cloud')) {
      return <Cloud className="w-16 h-16 text-gray-400" />;
    } else {
      return <Cloud className="w-16 h-16 text-gray-400" />;
    }
  };

  const fetchWeather = async (cityName) => {
    if (!cityName.trim()) {
      setError('Please enter a city name');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await axios.get(`${API_BASE_URL}/weather`, {
        params: { city: cityName }
      });

      setWeather(response.data);
      
      // Add to search history
      setSearchHistory(prev => {
        const updated = [cityName, ...prev.filter(c => c !== cityName)];
        return updated.slice(0, 5); // Keep only last 5 searches
      });
      
    } catch (err) {
      if (err.response?.status === 404) {
        setError('City not found. Please try another city.');
      } else if (err.response?.status === 500) {
        setError('Server error. Please try again later.');
      } else {
        setError('Failed to fetch weather data. Please check your connection.');
      }
      setWeather(null);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    fetchWeather(city);
  };

  const handleCityClick = (cityName) => {
    setCity(cityName);
    fetchWeather(cityName);
  };

  const clearSearchHistory = () => {
    setSearchHistory([]);
  };

  return (
    <div className="w-full max-w-md mx-auto">
      {/* Search Form */}
      <form onSubmit={handleSubmit} className="mb-8">
        <div className="relative">
          <input
            type="text"
            value={city}
            onChange={(e) => setCity(e.target.value)}
            placeholder="Enter city name..."
            className="w-full px-12 py-4 rounded-full border-2 border-white/20 bg-white/10 backdrop-blur-md text-white placeholder-white/70 focus:outline-none focus:border-white/40 transition-all duration-300 text-lg"
          />
          <Search className="absolute left-4 top-1/2 transform -translate-y-1/2 w-5 h-5 text-white/70" />
          <button
            type="submit"
            disabled={loading}
            className="absolute right-2 top-1/2 transform -translate-y-1/2 bg-white/20 hover:bg-white/30 disabled:opacity-50 disabled:cursor-not-allowed px-4 py-2 rounded-full transition-all duration-300"
          >
            {loading ? (
              <Loader className="w-5 h-5 text-white animate-spin" />
            ) : (
              <span className="text-white font-medium">Search</span>
            )}
          </button>
        </div>
      </form>

      {/* Search History */}
      {searchHistory.length > 0 && (
        <div className="mb-6">
          <div className="flex items-center justify-between mb-2">
            <p className="text-white/70 text-sm">Recent searches:</p>
            <button
              onClick={clearSearchHistory}
              className="text-white/50 hover:text-white/70 text-xs transition-all duration-300 flex items-center gap-1"
              title="Clear all recent searches"
            >
              <X className="w-3 h-3" />
              Clear
            </button>
          </div>
          <div className="flex flex-wrap gap-2">
            {searchHistory.map((cityName, index) => (
              <button
                key={index}
                onClick={() => handleCityClick(cityName)}
                className="px-3 py-1 bg-white/10 hover:bg-white/20 rounded-full text-white text-sm transition-all duration-300"
              >
                {cityName}
              </button>
            ))}
          </div>
        </div>
      )}

      {/* Error Message */}
      {error && (
        <div className="mb-6 p-4 bg-red-500/20 border border-red-500/30 rounded-lg backdrop-blur-md animate-slide-up">
          <div className="flex items-center text-white">
            <AlertCircle className="w-5 h-5 mr-2" />
            <span>{error}</span>
          </div>
        </div>
      )}

      {/* Weather Display */}
      {weather && !loading && (
        <div className="weather-card rounded-2xl p-8 animate-slide-up">
          <div className="text-center mb-6">
            <h2 className="text-3xl font-bold text-gray-800 mb-2">
              {weather.city}
            </h2>
            <div className="flex justify-center mb-4">
              {getWeatherIcon(weather.description)}
            </div>
            <p className="text-xl text-gray-600 capitalize">
              {weather.description}
            </p>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div className="bg-weather-light rounded-lg p-4 text-center">
              <div className="flex items-center justify-center mb-2">
                <Thermometer className="w-6 h-6 text-weather-blue mr-2" />
                <span className="text-sm text-gray-600">Temperature</span>
              </div>
              <p className="text-2xl font-bold text-gray-800">
                {weather.temperature}°C
              </p>
            </div>

            <div className="bg-weather-light rounded-lg p-4 text-center">
              <div className="flex items-center justify-center mb-2">
                <Droplets className="w-6 h-6 text-weather-blue mr-2" />
                <span className="text-sm text-gray-600">Humidity</span>
              </div>
              <p className="text-2xl font-bold text-gray-800">
                {weather.humidity}%
              </p>
            </div>

            <div className="bg-weather-light rounded-lg p-4 text-center col-span-2">
              <div className="flex items-center justify-center mb-2">
                <Wind className="w-6 h-6 text-weather-blue mr-2" />
                <span className="text-sm text-gray-600">Wind Speed</span>
              </div>
              <p className="text-2xl font-bold text-gray-800">
                {weather.wind_speed} m/s
              </p>
            </div>
          </div>

          <div className="mt-6 text-center">
            <p className="text-sm text-gray-500">
              Last updated: {new Date().toLocaleTimeString()}
            </p>
          </div>
        </div>
      )}

      {/* Loading State */}
      {loading && (
        <div className="weather-card rounded-2xl p-12 text-center">
          <div className="loading-spinner mx-auto mb-4"></div>
          <p className="text-gray-600">Fetching weather data...</p>
        </div>
      )}

      {/* Initial State */}
      {!weather && !loading && !error && (
        <div className="weather-card rounded-2xl p-12 text-center">
          <Cloud className="w-16 h-16 text-gray-400 mx-auto mb-4" />
          <h3 className="text-xl font-semibold text-gray-700 mb-2">
            Welcome to Weather App
          </h3>
          <p className="text-gray-500">
            Enter a city name to get current weather information
          </p>
        </div>
      )}
    </div>
  );
};

export default Weather;
