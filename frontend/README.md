# Weather App Frontend

A modern, responsive React frontend for the Weather API backend. Features a beautiful UI with real-time weather data, search functionality, and elegant animations.

## Features

- **Modern React App**: Built with React 18 and modern hooks
- **Beautiful UI**: Gradient backgrounds, glassmorphism effects, and smooth animations
- **Real-time Weather**: Fetches current weather data from the FastAPI backend
- **Search Functionality**: Search weather by city name with instant results
- **Search History**: Keeps track of your recent searches for quick access
- **Error Handling**: User-friendly error messages for various scenarios
- **Loading States**: Smooth loading animations while fetching data
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **Weather Icons**: Dynamic weather icons based on weather conditions
- **Tailwind CSS**: Modern utility-first CSS framework for styling

## Prerequisites

Make sure you have the Weather API backend running:
- Backend should be running on `http://localhost:8000`
- Follow the backend setup instructions in the main README

## Setup Instructions

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Start the Development Server

```bash
npm start
```

The app will open at `http://localhost:3000` in your browser.

### 3. Build for Production

```bash
npm run build
```

## Project Structure

```
frontend/
├── public/
│   └── index.html              # HTML template
├── src/
│   ├── components/
│   │   └── Weather.js          # Main weather component
│   ├── App.js                  # Main app component
│   ├── App.css                 # App-specific styles
│   ├── index.css               # Global styles and Tailwind
│   └── index.js                # React entry point
├── package.json                # Dependencies and scripts
├── tailwind.config.js          # Tailwind configuration
├── postcss.config.js           # PostCSS configuration
└── README.md                   # This file
```

## Usage

### Basic Weather Search

1. Open the app in your browser
2. Type a city name in the search box
3. Press Enter or click the Search button
4. View the current weather information

### Features

- **Search History**: Click on any recent search to quickly get weather for that city
- **Weather Icons**: Icons change based on weather conditions (sun, rain, clouds)
- **Detailed Information**: View temperature, humidity, wind speed, and weather description
- **Error Handling**: Clear error messages if city is not found or API is unavailable
- **Loading States**: Visual feedback while fetching weather data

## UI Components

### Search Bar
- Modern glassmorphism design
- Real-time search functionality
- Loading state indicator
- Search history integration

### Weather Card
- Beautiful card design with backdrop blur
- Weather icon based on conditions
- Temperature, humidity, and wind speed display
- Last updated timestamp

### Error Messages
- User-friendly error display
- Different messages for different error types
- Smooth animations

## API Integration

The frontend connects to the FastAPI backend using:

- **Base URL**: `http://localhost:8000`
- **Weather Endpoint**: `/weather?city={city_name}`
- **Error Handling**: Proper HTTP status code handling
- **Axios**: For HTTP requests with better error handling

## Styling

### Tailwind CSS Configuration

Custom theme colors and animations:
- `weather-blue`: Custom blue color scheme
- `weather-light`: Light background colors
- Custom animations: `fade-in`, `slide-up`
- Responsive breakpoints for all screen sizes

### CSS Features

- Gradient backgrounds
- Glassmorphism effects
- Smooth transitions
- Loading spinners
- Hover states
- Mobile-first responsive design

## Dependencies

### Production Dependencies
- **react**: ^18.2.0 - React library
- **react-dom**: ^18.2.0 - React DOM renderer
- **axios**: ^1.6.0 - HTTP client for API calls
- **lucide-react**: ^0.294.0 - Beautiful icons

### Development Dependencies
- **react-scripts**: 5.0.1 - Create React App scripts
- **tailwindcss**: ^3.3.0 - CSS framework
- **autoprefixer**: ^10.4.16 - CSS autoprefixer
- **postcss**: ^8.4.32 - CSS post-processor

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Performance Features

- **Lazy Loading**: Components load as needed
- **Optimized Bundle**: Production build is optimized
- **Efficient Re-renders**: Proper React state management
- **Smooth Animations**: CSS animations for better UX

## Troubleshooting

### Common Issues

1. **"Network Error"**
   - Ensure the backend is running on `http://localhost:8000`
   - Check if the backend server is started

2. **"City not found"**
   - Try using full city names with country codes (e.g., "London,GB")
   - Check city name spelling

3. **Styling Issues**
   - Ensure Tailwind CSS is properly installed
   - Run `npm install` to install all dependencies

4. **Build Errors**
   - Clear node_modules and reinstall: `rm -rf node_modules && npm install`
   - Check Node.js version (recommended: 16+)

## Development

### Adding New Features

1. Create new components in `src/components/`
2. Follow the existing code style and patterns
3. Use Tailwind CSS for styling
4. Test on different screen sizes

### Code Style

- Use functional components with hooks
- Implement proper error handling
- Use descriptive variable names
- Add comments for complex logic
- Follow React best practices

## Production Deployment

### Build Commands

```bash
# Build for production
npm run build

# Test the build locally
serve -s build
```

### Environment Variables

Create a `.env` file for production:

```env
REACT_APP_API_URL=http://your-backend-url.com
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.
