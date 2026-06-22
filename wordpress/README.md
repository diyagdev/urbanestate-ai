# WordPress Integration Directory

This directory contains WordPress REST API integration functionality for UrbanEstate AI.

## Structure

```
wordpress/
├── __init__.py
├── wordpress_api.py
├── content_sync.py
├── user_sync.py
├── blog_manager.py
├── media_manager.py
├── cms_integration.py
├── webhooks.py
└── requirements.txt
```

## WordPress REST API Integration

### 1. API Client
- **File**: `wordpress_api.py`
- **Purpose**: WordPress REST API client
- **Features**: Authentication, request handling, error management

### 2. Content Synchronization
- **File**: `content_sync.py`
- **Purpose**: Sync content between Flask app and WordPress
- **Features**: Property listings, blog posts, pages

### 3. User Management
- **File**: `user_sync.py`
- **Purpose**: Synchronize users between platforms
- **Features**: User creation, role mapping, profile sync

### 4. Blog Management
- **File**: `blog_manager.py`
- **Purpose**: Manage WordPress blog posts
- **Features**: Create, update, delete posts

## API Configuration

```python
from wordpress.wordpress_api import WordPressAPI

# Initialize WordPress API client
wp_api = WordPressAPI(
    url='https://your-wordpress-site.com',
    username='api_user',
    password='application_password'
)

# Test connection
if wp_api.test_connection():
    print("WordPress API connection successful")
```

## Content Sync Examples

```python
from wordpress.content_sync import ContentSync

# Sync property to WordPress blog
sync = ContentSync()
sync.create_property_post(property_id)

# Update existing post
sync.update_post(post_id, content_data)

# Sync multiple properties
sync.bulk_sync_properties()
```

## Webhook Integration

Handle WordPress webhooks:

```python
from wordpress.webhooks import WebhookHandler

# Handle post updates
@webhook_handler.on('post_updated')
def handle_post_update(data):
    # Sync updated content back to Flask app
    pass
```

## Features

- **Two-way synchronization** between Flask app and WordPress
- **User role mapping** (Admin, Agent, Seller, Buyer, Investor)
- **Media management** for property images
- **SEO optimization** for property listings
- **Comment management** across platforms
- **Analytics integration** for content performance

## Security

- Application passwords for API authentication
- Role-based access control
- Request rate limiting
- Data validation and sanitization

## Benefits

- **Content Management**: Use WordPress for content management
- **SEO**: Leverage WordPress SEO capabilities
- **User Experience**: Familiar WordPress interface
- **Extensibility**: WordPress plugin ecosystem
- **Performance**: Optimized content delivery
