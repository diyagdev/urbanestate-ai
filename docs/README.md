# UrbanEstate AI Documentation

This directory contains comprehensive documentation for the UrbanEstate AI platform.

## Documentation Structure

```
docs/
├── README.md                    # This file
├── api/                         # API Documentation
│   ├── authentication.md
│   ├── properties.md
│   ├── users.md
│   └── analytics.md
├── deployment/                  # Deployment Guides
│   ├── development.md
│   ├── production.md
│   └── docker.md
├── user_guide/                  # User Documentation
│   ├── buyer_guide.md
│   ├── seller_guide.md
│   ├── agent_guide.md
│   └── admin_guide.md
├── development/                 # Developer Documentation
│   ├── setup.md
│   ├── contributing.md
│   ├── coding_standards.md
│   └── testing.md
├── architecture/                # Architecture Documentation
│   ├── system_overview.md
│   ├── database_schema.md
│   └── security.md
└── assets/                      # Documentation Assets
    ├── diagrams/
    ├── screenshots/
    └── videos/
```

## Quick Start

### For Developers
1. Read [Development Setup](development/setup.md)
2. Follow [Coding Standards](development/coding_standards.md)
3. Review [API Documentation](api/)

### For Users
1. Choose your role: [Buyer](user_guide/buyer_guide.md), [Seller](user_guide/seller_guide.md), [Agent](user_guide/agent_guide.md)
2. Follow the specific guide for your role

### For Administrators
1. Read [Admin Guide](user_guide/admin_guide.md)
2. Review [Deployment Guide](deployment/)

## API Documentation

The UrbanEstate AI platform provides RESTful APIs for:
- User authentication and management
- Property listings and search
- Analytics and reporting
- AI model predictions

## Architecture Overview

UrbanEstate AI is built with:
- **Backend**: Python Flask
- **Frontend**: HTML, CSS, Bootstrap, JavaScript
- **Database**: SQLite
- **Maps**: Leaflet.js
- **AI**: scikit-learn models
- **Analytics**: R integration
- **CMS**: WordPress REST API

## Security Features

- Role-based authentication
- Password hashing with bcrypt
- Input validation and sanitization
- CSRF protection
- Secure file uploads

## Contributing

We welcome contributions! Please read our [Contributing Guide](development/contributing.md) for details on our code of conduct and the process for submitting pull requests.

## Support

For support:
- Documentation: Check the relevant guides in this directory
- Issues: Report bugs through our issue tracker
- Community: Join our developer community

## License

UrbanEstate AI is licensed under the MIT License. See the LICENSE file for details.
