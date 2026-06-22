import os
from datetime import timedelta

# Get the absolute path to the project root
basedir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'urbanestate-ai-secret-key-2024'
    
    # Correct absolute path to the database file
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        f'sqlite:///{os.path.join(basedir, "database", "estate.db")}'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
    
    # Upload configurations
    UPLOAD_FOLDER = os.path.join(basedir, 'frontend', 'static', 'uploads', 'properties')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Email configuration (for future implementation)
    MAIL_SERVER = os.environ.get('MAIL_SERVER')
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or 587)
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'true').lower() in ['true', 'on', '1']
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    
    # API Keys (for external services)
    LEAFLET_MAP_API_KEY = os.environ.get('LEAFLET_MAP_API_KEY')
    WORDPRESS_API_URL = os.environ.get('WORDPRESS_API_URL')
    WORDPRESS_API_TOKEN = os.environ.get('WORDPRESS_API_TOKEN')
