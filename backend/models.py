from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from enum import Enum




db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum('Admin', 'Buyer', 'Seller', 'Agent', 'Investor', name='user_roles'), nullable=False, default='Buyer')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    phone = db.Column(db.String(20))
    profile_image = db.Column(db.String(255))
    
    # Relationships
    properties = db.relationship('Property', backref='owner', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def is_admin(self):
        return self.role == 'Admin'
    
    def is_agent(self):
        return self.role == 'Agent'
    
    def is_seller(self):
        return self.role == 'Seller'
    
    def is_buyer(self):
        return self.role == 'Buyer'
    
    def is_investor(self):
        return self.role == 'Investor'
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'is_active': self.is_active,
            'phone': self.phone
        }

class LeadStatus(Enum):
    NEW = "New"
    CONTACTED = "Contacted"
    CLOSED = "Closed"
    REPLIED = "Replied"

class LeadInquiry(db.Model):
    """Lead inquiry model for buyer-agent communication"""
    __tablename__ = 'lead_inquiries'
    
    id = db.Column(db.Integer, primary_key=True)
    property_id = db.Column(db.Integer, db.ForeignKey('properties.id'), nullable=False)
    buyer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    agent_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)  # Assigned agent
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    message = db.Column(db.Text, nullable=False)
    status = db.Column(db.Enum(LeadStatus, default=LeadStatus.NEW), nullable=False)
    reply_message = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    replied_at = db.Column(db.DateTime, nullable=True)
    
    # Relationships
    property = db.relationship('Property', backref='lead_inquiries')
    buyer = db.relationship('User', foreign_keys=[buyer_id], backref='buyer_inquiries')
    agent = db.relationship('User', foreign_keys=[agent_id], backref='agent_leads')
    
    def __repr__(self):
        return f'<LeadInquiry {self.id}: {self.name} - Property {self.property_id}>'

class LeadMessage(db.Model):
    """Lead message model for conversation tracking"""
    __tablename__ = 'lead_messages'
    
    id = db.Column(db.Integer, primary_key=True)
    lead_id = db.Column(db.Integer, db.ForeignKey('lead_inquiries.id'), nullable=False)
    sender = db.Column(db.String(50), nullable=False)  # 'client' or 'agent'
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    lead = db.relationship('LeadInquiry', backref='messages')
    
    def __repr__(self):
        return f'<LeadMessage {self.id}: {self.sender} - Lead {self.lead_id}>'

class LocalityInsight(db.Model):
    """Locality intelligence model for property advisory insights"""
    __tablename__ = 'locality_insights'
    
    id = db.Column(db.Integer, primary_key=True)
    city = db.Column(db.String(100), nullable=False)
    area = db.Column(db.String(100), nullable=False)
    price_trend_3yr = db.Column(db.Float, nullable=False)  # Percentage change in 3 years
    investment_score = db.Column(db.Float, nullable=False)  # Score out of 10
    rental_yield = db.Column(db.Float, nullable=False)  # Annual rental yield percentage
    schools_nearby = db.Column(db.Integer, nullable=False)  # Number of schools
    hospitals_nearby = db.Column(db.Integer, nullable=False)  # Number of hospitals
    malls_nearby = db.Column(db.Integer, nullable=False)  # Number of malls
    metro_distance = db.Column(db.String(50))  # Distance to nearest metro
    growth_summary = db.Column(db.Text, nullable=False)  # Growth analysis summary
    
    def __repr__(self):
        return f'<LocalityInsight {self.city} - {self.area}>'

class Facility(db.Model):
    """Facility model for nearby amenities around properties"""
    __tablename__ = 'facilities'
    
    id = db.Column(db.Integer, primary_key=True)
    city = db.Column(db.String(100), nullable=False)
    area = db.Column(db.String(100), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.Enum('school', 'hospital', 'mall', 'park', 'restaurant', 'metro', name='facility_categories'), nullable=False)
    distance_km = db.Column(db.Float, nullable=False)
    
    def __repr__(self):
        return f'<Facility {self.name} - {self.category} in {self.city}>'

class Property(db.Model):
    __tablename__ = 'properties'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Location fields
    country = db.Column(db.String(100), nullable=False, default='India')
    state = db.Column(db.String(100), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    locality = db.Column(db.String(100))
    full_address = db.Column(db.Text, nullable=False)
    
    # Coordinates
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    
    # Property details
    property_type = db.Column(db.Enum('House', 'Apartment', 'Condo', 'Commercial', 'Land', 'Villa', name='property_types'), nullable=False)
    bhk = db.Column(db.Integer, nullable=False)  # Bedroom, Hall, Kitchen
    bath = db.Column(db.Integer, nullable=False)  # Number of bathrooms
    area_sqft = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Numeric(12, 2), nullable=False)
    price_per_sqft = db.Column(db.Numeric(10, 2))
    
    # Additional details
    year_built = db.Column(db.Integer)
    floor = db.Column(db.String(50))
    furnishing = db.Column(db.Enum('Unfurnished', 'Semi-Furnished', 'Fully-Furnished', name='furnishing_types'))
    
    # Features
    parking = db.Column(db.String(100))
    balcony = db.Column(db.String(50))
    amenities = db.Column(db.Text)  # JSON string of amenities
    
    # Status and ownership
    status = db.Column(db.Enum('Available', 'Sold', 'Pending', 'Rented', name='property_status'), default='Available')
    listed_by_user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    images = db.relationship('PropertyImage', backref='property', lazy=True, cascade='all, delete-orphan')
    inquiries = db.relationship('Inquiry', backref='property', lazy=True)
    
    def __repr__(self):
        return f'<Property {self.title} - {self.city}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'country': self.country,
            'state': self.state,
            'city': self.city,
            'locality': self.locality,
            'full_address': self.full_address,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'property_type': self.property_type,
            'bhk': self.bhk,
            'area_sqft': self.area_sqft,
            'price': float(self.price),
            'price_per_sqft': float(self.price_per_sqft) if self.price_per_sqft else None,
            'year_built': self.year_built,
            'floor': self.floor,
            'furnishing': self.furnishing,
            'parking': self.parking,
            'balcony': self.balcony,
            'amenities': self.amenities,
            'main_image': self.main_image,
            'image_gallery': self.image_gallery,
            'status': self.status,
            'listed_by_user_id': self.listed_by_user_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class Inquiry(db.Model):
    __tablename__ = 'inquiries'
    
    id = db.Column(db.Integer, primary_key=True)
    property_id = db.Column(db.Integer, db.ForeignKey('properties.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(100))
    email = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    owner_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    message = db.Column(db.Text, nullable=False)
    reply = db.Column(db.Text)
    status = db.Column(db.Enum('Pending', 'Responded', 'Closed', name='inquiry_status'), default='Pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Explicit relationships to resolve ambiguity
    buyer = db.relationship(
        'User',
        foreign_keys=[user_id],
        backref='sent_inquiries'
    )
    owner = db.relationship(
        'User', 
        foreign_keys=[owner_id],
        backref='received_inquiries'
    )


class Favorite(db.Model):
    __tablename__ = 'favorites'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    property_id = db.Column(db.Integer, db.ForeignKey('properties.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref='favorites')
    property = db.relationship('Property', backref='favorited_by')
    
    # Ensure a user can only favorite a property once
    __table_args__ = (db.UniqueConstraint('user_id', 'property_id', name='unique_user_property_favorite'),)


class Locality(db.Model):
    __tablename__ = 'localities'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    city = db.Column(db.String(120))
    avg_price = db.Column(db.Float)
    growth_rate = db.Column(db.Float)
    description = db.Column(db.Text)
    
    def __repr__(self):
        return f'<Locality {self.name} - {self.city}>'

class PropertyImage(db.Model):
    __tablename__ = "property_images"
    
    __table_args__ = {"extend_existing": True}
    
    id = db.Column(db.Integer, primary_key=True)
    
    property_id = db.Column(
        db.Integer,
        db.ForeignKey("properties.id"),
        nullable=False
    )
    
    image_path = db.Column(db.String(255), nullable=False)
    
    is_main = db.Column(db.Boolean, default=False)
    
    created_at = db.Column(
        db.DateTime,
        default=db.func.now()
    )
    
    def __repr__(self):
        return f'<PropertyImage {self.image_path}>'

class Report(db.Model):
    __tablename__ = 'reports'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    property_id = db.Column(db.Integer, db.ForeignKey('properties.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    modules_selected = db.Column(db.Text, nullable=False)  # JSON string of selected modules
    file_path = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref=db.backref('reports', lazy=True))
    property = db.relationship('Property', backref=db.backref('reports', lazy=True))
    
    def __repr__(self):
        return f'<Report {self.title}>'

class Feedback(db.Model):
    __tablename__ = 'feedback'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    rating = db.Column(db.Integer, nullable=False)  # 1–5
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Feedback {self.id} by {self.name}>'

class BlogPost(db.Model):
    __tablename__ = 'blog_posts'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), nullable=False, unique=True)
    excerpt = db.Column(db.Text)
    content = db.Column(db.Text, nullable=False)
    featured_image = db.Column(db.String(255))
    category = db.Column(db.String(50), nullable=False)
    tags = db.Column(db.String(500))
    author_name = db.Column(db.String(100), nullable=False)
    status = db.Column(db.Enum('draft', 'published', name='post_status'), default='draft')
    meta_title = db.Column(db.String(200))
    meta_description = db.Column(db.String(300))
    views_count = db.Column(db.Integer, default=0)
    featured = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    published_at = db.Column(db.DateTime)
    
    def __repr__(self):
        return f'<BlogPost {self.title}>'
    
    def get_tag_list(self):
        """Convert tags string to list"""
        if self.tags:
            return [tag.strip() for tag in self.tags.split(',')]
        return []
    
    def set_tag_list(self, tag_list):
        """Convert tag list to string"""
        if tag_list:
            self.tags = ', '.join(tag_list)
        else:
            self.tags = ''

class Contact(db.Model):
    __tablename__ = 'contacts'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    subject = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    reply = db.Column(db.Text)  # NEW
    status = db.Column(db.String(50), default='New')  # NEW
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Contact {self.id} by {self.name}>'
