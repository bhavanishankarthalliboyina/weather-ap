import React from 'react';
import Weather from './components/Weather';
import './App.css';

function App() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-400 via-purple-500 to-pink-500 relative overflow-hidden">
      {/* 3D Weather Background */}
      <div className="weather-3d-background">
        {/* Animated 3D Clouds */}
        <div className="cloud-3d cloud-1"></div>
        <div className="cloud-3d cloud-2"></div>
        <div className="cloud-3d cloud-3"></div>
        
        {/* 3D Sun */}
        <div className="sun-3d"></div>
        
        {/* 3D Rain Drops */}
        <div className="rain-3d rain-1"></div>
        <div className="rain-3d rain-2"></div>
        <div className="rain-3d rain-3"></div>
        <div className="rain-3d rain-4"></div>
        <div className="rain-3d rain-5"></div>
        <div className="rain-3d rain-6"></div>
        <div className="rain-3d rain-7"></div>
        <div className="rain-3d rain-8"></div>
        <div className="rain-3d rain-9"></div>
        
        {/* 3D Lightning */}
        <div className="lightning-3d"></div>
        
        {/* 3D Stars */}
        <div className="star-3d star-1"></div>
        <div className="star-3d star-2"></div>
        <div className="star-3d star-3"></div>
        <div className="star-3d star-4"></div>
        <div className="star-3d star-5"></div>
        <div className="star-3d star-6"></div>
        <div className="star-3d star-7"></div>
        <div className="star-3d star-8"></div>
        <div className="star-3d star-9"></div>
        <div className="star-3d star-10"></div>
      </div>

      <div className="container mx-auto px-4 py-8 relative z-10">
        <header className="text-center mb-8 animate-fade-in">
          <h1 className="text-4xl md:text-6xl font-bold text-white mb-4 drop-shadow-lg">
            ☀️ Weather App
          </h1>
          <p className="text-white text-lg md:text-xl opacity-90">
            Get real-time weather information for any city
          </p>
        </header>
        
        <main className="flex justify-center items-center">
          <Weather />
        </main>
      </div>
    </div>
  );
}

export default App;
