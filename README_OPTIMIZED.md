# InAgri - Smart Crop Recommendation System (Optimized)

An AI-powered crop recommendation system optimized for frontend integration with a modern web interface, RESTful API, and production-ready deployment.

## 🚀 Key Optimizations

### Backend Optimizations
- **Modular Architecture**: Separated ML model logic into dedicated modules
- **FastAPI Framework**: High-performance async API with automatic documentation
- **Input Validation**: Comprehensive Pydantic schemas for data validation
- **Error Handling**: Robust error handling and logging
- **Model Caching**: Optimized model loading and prediction performance
- **Type Safety**: Full type hints for better code maintainability

### Frontend Optimizations
- **Modern UI**: Responsive Bootstrap-based interface with custom styling
- **Real-time Validation**: Client-side input validation with visual feedback
- **Progressive Enhancement**: Works without JavaScript, enhanced with it
- **Mobile-First**: Responsive design optimized for all devices
- **Performance**: Optimized assets and lazy loading

### Production Optimizations
- **Docker Support**: Multi-stage Docker builds for optimized images
- **Nginx Reverse Proxy**: Load balancing and static file serving
- **Health Checks**: Comprehensive health monitoring
- **Security Headers**: CORS, rate limiting, and security best practices
- **Scalability**: Containerized architecture for easy scaling

## 📁 Project Structure

```
inagri-optimized/
├── app/                          # Backend application
│   ├── __init__.py
│   ├── main.py                   # FastAPI application
│   ├── models/                   # ML model modules
│   │   ├── crop_model.py         # Core ML model
│   │   └── profit_estimator.py   # Profit analysis
│   ├── schemas/                  # Pydantic schemas
│   │   └── crop_schemas.py       # API data models
│   └── api/                      # API endpoints
│       └── crop_api.py           # Crop recommendation API
├── frontend/                     # Frontend application
│   ├── index.html               # Main HTML file
│   ├── styles.css               # Custom CSS
│   └── script.js                # JavaScript functionality
├── models/                       # Trained model storage
├── requirements.txt              # Python dependencies
├── Dockerfile                   # Docker configuration
├── docker-compose.yml           # Multi-container setup
├── nginx.conf                   # Nginx configuration
├── train_model.py               # Model training script
├── run.py                       # Application entry point
└── README_OPTIMIZED.md          # This file
```

## 🛠️ Installation & Setup

### Option 1: Docker (Recommended)

1. **Clone and navigate to the project:**
   ```bash
   git clone <repository-url>
   cd inagri-optimized
   ```

2. **Build and run with Docker Compose:**
   ```bash
   docker-compose up --build
   ```

3. **Access the application:**
   - Frontend: http://localhost
   - API: http://localhost/api
   - API Docs: http://localhost:8000/docs

### Option 2: Local Development

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Train the model:**
   ```bash
   python train_model.py
   ```

3. **Run the application:**
   ```bash
   python run.py
   ```

4. **Access the application:**
   - Frontend: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## 🔧 API Endpoints

### Core Endpoints

- `GET /` - Landing page with API documentation
- `GET /health` - Health check
- `GET /api/v1/crops/health` - API health status

### Crop Recommendation

- `POST /api/v1/crops/recommend` - Basic crop recommendations
- `POST /api/v1/crops/recommend/detailed` - Detailed recommendations with profit estimates
- `GET /api/v1/crops/model/info` - Model information and statistics
- `GET /api/v1/crops/crops/available` - List of available crops
- `GET /api/v1/crops/features` - Input feature information

### Request Format

```json
{
  "nitrogen": 90.0,
  "phosphorus": 42.0,
  "potassium": 43.0,
  "temperature": 20.5,
  "humidity": 82.0,
  "ph": 6.5,
  "rainfall": 202.0
}
```

### Response Format

```json
{
  "recommendations": [
    {
      "crop": "rice",
      "probability": 0.85,
      "confidence": "85.00%"
    }
  ],
  "top_crop": "rice",
  "top_confidence": "85.00%",
  "profit_estimates": [...],
  "crop_rotations": [...]
}
```

## 🎯 Features

### Core Features
- **AI-Powered Recommendations**: RandomForest model with 99%+ accuracy
- **Real-time Predictions**: Fast API responses with optimized model loading
- **Profit Analysis**: Cost-benefit analysis for recommended crops
- **Crop Rotation**: Smart rotation suggestions for sustainable farming
- **Input Validation**: Comprehensive validation for all input parameters

### Technical Features
- **RESTful API**: Clean, documented API endpoints
- **Interactive Documentation**: Swagger UI and ReDoc integration
- **Error Handling**: Detailed error messages and status codes
- **Logging**: Comprehensive logging for debugging and monitoring
- **Health Checks**: System health monitoring endpoints

### Frontend Features
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-time Validation**: Instant feedback on input errors
- **Interactive Results**: Visual representation of recommendations
- **Print Support**: Print-friendly results formatting
- **Progressive Enhancement**: Works without JavaScript

## 🔒 Security Features

- **Input Validation**: Server-side validation of all inputs
- **CORS Configuration**: Proper cross-origin resource sharing
- **Rate Limiting**: API rate limiting to prevent abuse
- **Security Headers**: XSS protection, content type validation
- **Non-root Container**: Docker containers run as non-root user

## 📊 Performance Optimizations

### Backend
- **Async Processing**: FastAPI async/await for better concurrency
- **Model Caching**: Pre-loaded models for faster predictions
- **Efficient Data Structures**: Optimized pandas operations
- **Memory Management**: Proper resource cleanup and garbage collection

### Frontend
- **Asset Optimization**: Minified CSS and JavaScript
- **Lazy Loading**: Progressive loading of resources
- **Caching**: Browser caching for static assets
- **Compression**: Gzip compression for all text assets

### Infrastructure
- **Multi-stage Docker**: Optimized container images
- **Nginx Reverse Proxy**: Efficient static file serving
- **Health Monitoring**: Automated health checks and recovery

## 🚀 Deployment

### Production Deployment

1. **Environment Variables:**
   ```bash
   export MODEL_PATH=/app/models/crop_recommendation_model.pkl
   export DATA_PATH=/app/Crop_recommendation.csv
   ```

2. **Docker Compose:**
   ```bash
   docker-compose -f docker-compose.prod.yml up -d
   ```

3. **Nginx Configuration:**
   - Update `nginx.conf` with your domain
   - Configure SSL certificates
   - Set up proper logging

### Scaling

- **Horizontal Scaling**: Add more API containers
- **Load Balancing**: Use nginx or cloud load balancer
- **Database**: Add PostgreSQL for user data (future enhancement)
- **Caching**: Add Redis for response caching (future enhancement)

## 🧪 Testing

### API Testing

```bash
# Health check
curl http://localhost:8000/health

# Get recommendation
curl -X POST "http://localhost:8000/api/v1/crops/recommend" \
     -H "Content-Type: application/json" \
     -d '{
       "nitrogen": 90,
       "phosphorus": 42,
       "potassium": 43,
       "temperature": 20.5,
       "humidity": 82,
       "ph": 6.5,
       "rainfall": 202
     }'
```

### Frontend Testing

1. Open http://localhost in your browser
2. Fill in the form with test data
3. Verify recommendations are displayed correctly
4. Test responsive design on different screen sizes

## 📈 Monitoring

### Health Checks

- **Application Health**: `/health` endpoint
- **API Health**: `/api/v1/crops/health` endpoint
- **Docker Health**: Container health checks

### Logging

- **Application Logs**: Structured logging with timestamps
- **Access Logs**: Nginx access and error logs
- **Error Tracking**: Comprehensive error logging

## 🔮 Future Enhancements

### Planned Features
- **User Authentication**: User accounts and personalized recommendations
- **Historical Data**: Track recommendation history
- **Weather Integration**: Real-time weather data integration
- **Mobile App**: Native mobile application
- **Advanced Analytics**: Detailed farming analytics dashboard

### Technical Improvements
- **Database Integration**: PostgreSQL for data persistence
- **Caching Layer**: Redis for improved performance
- **Microservices**: Split into microservices architecture
- **ML Pipeline**: Automated model retraining pipeline
- **Monitoring**: Prometheus and Grafana integration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Original dataset from Kaggle
- FastAPI framework
- Bootstrap for frontend styling
- Scikit-learn for machine learning

---

**InAgri** - Empowering farmers with AI-driven crop recommendations for sustainable agriculture.