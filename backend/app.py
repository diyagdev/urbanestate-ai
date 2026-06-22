from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os

from config import Config
from models import db, User
from auth import auth_bp
from routes import main_bp

def create_app():
    # Get the absolute path to the backend directory
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    # Get the project root directory (one level up from backend)
    project_root = os.path.dirname(backend_dir)
    
    # Initialize Flask with custom template and static folders
    app = Flask(__name__, 
                template_folder=os.path.join(project_root, 'frontend', 'templates'),
                static_folder=os.path.join(project_root, 'frontend', 'static'))
    
    app.config.from_object(Config)
    app.secret_key = "urbanestate_secret_key"
    
    # Initialize database
    db.init_app(app)
    
    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(main_bp)
    
    # Ensure database directory exists
    database_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database')
    os.makedirs(database_dir, exist_ok=True)
    
    # Ensure upload directory exists
    UPLOAD_FOLDER = "static/uploads/properties"
    app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    
    # Create database tables
    with app.app_context():
        db.create_all()
        print("Database tables created successfully!")
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
