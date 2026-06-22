# UrbanEstate AI - Real Estate SaaS Platform

A comprehensive full-stack real estate platform powered by artificial intelligence, built with Flask and modern web technologies.

## 🏠 Features

### Core Platform
- **Role-Based Authentication**: Admin, Buyer, Seller, Agent, Investor roles
- **Property Management**: Complete property listing and management system
- **Advanced Search**: Filter properties by type, location, price, and features
- **Interactive Maps**: Leaflet.js integration for property location visualization
- **Inquiry System**: User inquiries and response management

### AI-Powered Features
- **Property Price Prediction**: ML models for accurate price estimation
- **Recommendation Engine**: Personalized property recommendations
- **Market Analysis**: Real-time market trends and insights
- **Image Classification**: Automated property image categorization

### Analytics & Reporting
- **R Integration**: Advanced statistical analysis with R
- **PDF Reports**: Automated report generation
- **Dashboard Analytics**: Real-time metrics and KPIs
- **User Behavior Analysis**: Track and analyze user engagement

### CMS Integration
- **WordPress REST API**: Seamless content management integration
- **Two-way Synchronization**: Sync content between platforms
- **User Management**: Unified user authentication across systems

## 🛠 Tech Stack

### Backend
- **Framework**: Python Flask
- **Database**: SQLite (configurable for PostgreSQL/MySQL)
- **Authentication**: bcrypt password hashing
- **API**: RESTful API design

### Frontend
- **UI Framework**: Bootstrap 5
- **JavaScript**: Vanilla JS with modern ES6+ features
- **Maps**: Leaflet.js for interactive mapping
- **Icons**: Font Awesome

### AI & Analytics
- **Machine Learning**: scikit-learn
- **Data Processing**: pandas, numpy
- **Statistical Analysis**: R integration
- **Visualization**: matplotlib, plotly

### Additional Tools
- **PDF Generation**: ReportLab
- **Image Processing**: Pillow
- **Email**: Flask-Mail
- **File Upload**: Flask-Uploads

## 📁 Project Structure

```
urbanestate-ai/
├── backend/                    # Flask application
│   ├── app.py                 # Main application entry point
│   ├── config.py              # Configuration settings
│   ├── models.py              # Database models
│   ├── auth.py                # Authentication routes
│   ├── routes.py              # Main application routes
│   └── utils.py               # Utility functions
├── frontend/                   # Frontend assets
│   ├── templates/             # Jinja2 templates
│   │   ├── layout.html       # Base template
│   │   ├── home.html         # Home page
│   │   ├── auth/             # Authentication templates
│   │   ├── dashboard/        # Dashboard templates
│   │   ├── properties/       # Property templates
│   │   └── admin/            # Admin templates
│   └── static/               # Static assets
│       ├── css/style.css     # Custom styles
│       ├── js/main.js        # JavaScript functionality
│       └── images/           # Image assets
├── ai_models/                 # Machine learning models
├── analytics/                 # R integration and analytics
├── reports/                   # PDF report generation
├── wordpress/                 # WordPress integration
├── docs/                      # Documentation
├── database/                  # Database files
└── requirements.txt           # Python dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd urbanestate-ai
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Create .env file
   SECRET_KEY=your-secret-key-here
   DATABASE_URL=sqlite:///database/urbanestate.db
   ```

5. **Initialize database**
   ```bash
   cd backend
   python app.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

7. **Access the application**
   - Open your browser and go to `http://localhost:5000`
   - Register as a new user or use admin credentials

## 👥 User Roles

### Admin
- User management
- Property oversight
- System analytics
- Configuration management

### Buyer
- Property search and filtering
- Save favorite properties
- Submit inquiries
- View recommendations

### Seller
- List and manage properties
- Respond to inquiries
- Track property performance
- Market insights

### Agent
- Manage property listings
- Client relationship management
- Performance analytics
- Lead generation

### Investor
- Investment analytics
- Market trend analysis
- Portfolio management
- ROI calculations

## 🔐 Authentication

The platform uses secure authentication with:
- bcrypt password hashing
- Session-based authentication
- Role-based access control
- CSRF protection
- Input validation

## 📊 Database Schema

### Core Tables
- **users**: User accounts and profiles
- **properties**: Property listings
- **property_images**: Property image gallery
- **inquiries**: User property inquiries

### Relationships
- Users can own multiple properties
- Properties can have multiple images
- Users can submit multiple inquiries
- Properties can receive multiple inquiries

## 🌐 API Endpoints

### Authentication
- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `POST /auth/logout` - User logout

### Properties
- `GET /properties` - List properties with filters
- `GET /property/<id>` - Get property details
- `POST /property/inquire/<id>` - Submit inquiry

### Admin
- `GET /admin/users` - Manage users
- `GET /admin/properties` - Manage properties
- `GET /admin/inquiries` - Manage inquiries

## 🎨 Frontend Features

### Responsive Design
- Mobile-first approach
- Bootstrap 5 components
- Custom CSS animations
- Accessibility compliance

### Interactive Elements
- Dynamic search
- Property filtering
- Image galleries
- Interactive maps

## 🤖 AI Integration

### Property Price Prediction
- Feature engineering
- Model training
- Real-time predictions
- Accuracy monitoring

### Recommendation System
- Collaborative filtering
- Content-based filtering
- Hybrid approach
- Personalization

## 📈 Analytics

### Real-time Metrics
- User engagement
- Property performance
- Market trends
- Conversion rates

### R Integration
- Statistical analysis
- Time series forecasting
- Advanced visualizations
- Automated reporting

## 🔧 Development

### Code Standards
- PEP 8 compliance
- Type hints
- Documentation strings
- Unit testing

### Testing
- pytest for unit tests
- Integration testing
- API testing
- Frontend testing

### Deployment
- Docker support
- Environment configuration
- Production optimization
- Monitoring setup

## 📝 Documentation

Comprehensive documentation available in the `/docs` directory:
- API documentation
- User guides
- Development setup
- Deployment guides

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Check the documentation in `/docs`
- Create an issue in the repository
- Join our developer community

## 🔄 Version History

- **v1.0.0** - Initial release with core functionality
- **v1.1.0** - Added AI features and analytics
- **v1.2.0** - WordPress integration and CMS features
- **v2.0.0** - Enhanced UI/UX and mobile optimization

---

**UrbanEstate AI** - Transforming real estate with artificial intelligence 🏠🤖
