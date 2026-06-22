#!/usr/bin/env python3
"""
UrbanEstate AI - Safe Data Enhancement Script
ONLY adds data, never modifies existing schema or routes
"""

import sys
import os
from datetime import datetime, timedelta
import random

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app import create_app, db
from models import User, Property, Inquiry, Favorite, Feedback, BlogPost, PropertyImage, Locality
from werkzeug.security import generate_password_hash

def safe_add_users():
    """Add users only if they don't exist"""
    print("Adding users...")
    
    existing_emails = [u.email for u in User.query.all()]
    
    users_data = [
        {
            'name': 'Rajesh Kumar',
            'email': 'rajesh.kumar@email.com',
            'password': 'user123',
            'role': 'Buyer',
            'phone': '+91 9876543201'
        },
        {
            'name': 'Priya Sharma',
            'email': 'priya.sharma@email.com',
            'password': 'user123',
            'role': 'Buyer',
            'phone': '+91 9876543202'
        },
        {
            'name': 'Amit Patel',
            'email': 'amit.patel@email.com',
            'password': 'user123',
            'role': 'Buyer',
            'phone': '+91 9876543203'
        },
        {
            'name': 'Neha Gupta',
            'email': 'neha.gupta@email.com',
            'password': 'user123',
            'role': 'Buyer',
            'phone': '+91 9876543204'
        },
        {
            'name': 'Vikram Singh',
            'email': 'vikram.singh@email.com',
            'password': 'user123',
            'role': 'Seller',
            'phone': '+91 9876543205'
        },
        {
            'name': 'Sneha Reddy',
            'email': 'sneha.reddy@email.com',
            'password': 'user123',
            'role': 'Seller',
            'phone': '+91 9876543206'
        },
        {
            'name': 'Karan Mehta',
            'email': 'karan.mehta@email.com',
            'password': 'user123',
            'role': 'Agent',
            'phone': '+91 9876543207'
        },
        {
            'name': 'Ananya Iyer',
            'email': 'ananya.iyer@email.com',
            'password': 'user123',
            'role': 'Agent',
            'phone': '+91 9876543208'
        }
    ]
    
    added_count = 0
    for user_data in users_data:
        if user_data['email'] not in existing_emails:
            user = User(
                name=user_data['name'],
                email=user_data['email'],
                password_hash=generate_password_hash(user_data['password']),
                role=user_data['role'],
                phone=user_data.get('phone'),
                is_active=True
            )
            db.session.add(user)
            added_count += 1
    
    db.session.commit()
    print(f"Added {added_count} new users")
    return added_count > 0

def safe_add_favorites():
    """Add favorites for users"""
    print("Adding favorites...")
    
    users = User.query.filter_by(role='Buyer').all()
    properties = Property.query.filter_by(status='Available').all()
    
    if not users or not properties:
        print("No users or properties available for favorites")
        return False
    
    added_count = 0
    for user in users:
        # Add 2-3 favorites per user
        num_favorites = random.randint(2, min(3, len(properties)))
        selected_properties = random.sample(properties, num_favorites)
        
        for property in selected_properties:
            # Check if already favorited
            existing = db.session.query(Favorite).filter_by(
                user_id=user.id,
                property_id=property.id
            ).first()
            
            if not existing:
                favorite = Favorite(
                    user_id=user.id,
                    property_id=property.id,
                    created_at=datetime.now() - timedelta(days=random.randint(1, 30))
                )
                db.session.add(favorite)
                added_count += 1
    
    db.session.commit()
    print(f"Added {added_count} favorites")
    return added_count > 0

def safe_add_inquiries():
    """Add inquiries for properties"""
    print("Adding inquiries...")
    
    buyers = User.query.filter_by(role='Buyer').all()
    properties = Property.query.filter_by(status='Available').all()
    sellers = User.query.filter_by(role='Seller').all()
    
    if not buyers or not properties:
        print("No buyers or properties available for inquiries")
        return False
    
    added_count = 0
    for buyer in buyers[:5]:  # Limit to first 5 buyers
        # Add 3-4 inquiries per buyer
        num_inquiries = random.randint(3, min(4, len(properties)))
        selected_properties = random.sample(properties, num_inquiries)
        
        for i, property in enumerate(selected_properties):
            # Check if inquiry already exists
            existing = db.session.query(Inquiry).filter_by(
                user_id=buyer.id,
                property_id=property.id
            ).first()
            
            if not existing:
                # Get a random seller as owner
                owner = random.choice(sellers) if sellers else buyers[0]
                
                messages = [
                    "I'm interested in this property. Can you provide more details?",
                    "Looking for a good investment opportunity. Is this property available?",
                    "Please share more information about the amenities and location.",
                    "What is the expected possession date for this property?",
                    "Is the price negotiable? I'm looking for a good deal."
                ]
                
                inquiry = Inquiry(
                    property_id=property.id,
                    user_id=buyer.id,
                    owner_id=owner.id,
                    name=buyer.name,
                    email=buyer.email,
                    phone=buyer.phone,
                    message=random.choice(messages),
                    status=random.choice(['Pending', 'Responded', 'Closed']),
                    created_at=datetime.now() - timedelta(days=random.randint(1, 30))
                )
                db.session.add(inquiry)
                added_count += 1
    
    db.session.commit()
    print(f"Added {added_count} inquiries")
    return added_count > 0

def safe_add_feedback():
    """Add feedback entries"""
    print("Adding feedback...")
    
    users = User.query.all()
    
    if not users:
        print("No users available for feedback")
        return False
    
    feedback_data = [
        {
            'name': 'Rajesh Kumar',
            'email': 'rajesh.kumar@email.com',
            'rating': 5,
            'message': 'Excellent platform! Found my dream home within a week. The property listings are comprehensive and the search filters are very helpful.'
        },
        {
            'name': 'Priya Sharma',
            'email': 'priya.sharma@email.com',
            'rating': 4,
            'message': 'Great experience using UrbanEstate AI. The AI recommendations were spot on and saved me a lot of time. Customer support was also very responsive.'
        },
        {
            'name': 'Amit Patel',
            'email': 'amit.patel@email.com',
            'rating': 5,
            'message': 'Outstanding service! The platform is user-friendly and the property details are very accurate. The virtual tours feature is amazing.'
        },
        {
            'name': 'Neha Gupta',
            'email': 'neha.gupta@email.com',
            'rating': 4,
            'message': 'Very satisfied with the service. The platform helped me find the perfect property in my budget. The loan assistance feature was very useful.'
        },
        {
            'name': 'Vikram Singh',
            'email': 'vikram.singh@email.com',
            'rating': 5,
            'message': 'As a seller, I found the platform very effective. My property was sold within 2 weeks of listing. The dashboard analytics are very helpful.'
        },
        {
            'name': 'Sneha Reddy',
            'email': 'sneha.reddy@email.com',
            'rating': 4,
            'message': 'Good platform with modern features. The mobile app is very convenient for managing listings on the go. Would recommend to others.'
        },
        {
            'name': 'Karan Mehta',
            'email': 'karan.mehta@email.com',
            'rating': 5,
            'message': 'Professional platform with excellent features. The lead management system helps me track clients effectively. Great for agents!'
        },
        {
            'name': 'Ananya Iyer',
            'email': 'ananya.iyer@email.com',
            'rating': 4,
            'message': 'Smooth experience from property search to purchase. The analytics insights helped me make the right decision. Very impressed!'
        }
    ]
    
    added_count = 0
    for feedback_info in feedback_data:
        # Check if feedback already exists
        existing = db.session.query(Feedback).filter_by(
            email=feedback_info['email']
        ).first()
        
        if not existing:
            feedback = Feedback(
                name=feedback_info['name'],
                email=feedback_info['email'],
                rating=feedback_info['rating'],
                message=feedback_info['message'],
                created_at=datetime.now() - timedelta(days=random.randint(1, 60))
            )
            db.session.add(feedback)
            added_count += 1
    
    db.session.commit()
    print(f"Added {added_count} feedback entries")
    return added_count > 0

def safe_add_blog_posts():
    """Ensure blog posts have no NULL fields"""
    print("Updating blog posts...")
    
    posts = BlogPost.query.all()
    updated_count = 0
    
    for post in posts:
        updated = False
        
        # Ensure no NULL fields
        if not post.meta_title:
            post.meta_title = post.title
            updated = True
        
        if not post.meta_description:
            post.meta_description = post.excerpt or post.content[:200] + "..."
            updated = True
        
        if not post.published_at:
            post.published_at = post.created_at
            updated = True
        
        if updated:
            updated_count += 1
    
    db.session.commit()
    print(f"Updated {updated_count} blog posts")
    return updated_count > 0

def safe_add_reports():
    """Add sample reports using existing data"""
    print("Adding reports...")
    
    users = User.query.all()
    properties = Property.query.all()
    
    if not users or not properties:
        print("No users or properties available for reports")
        return False
    
    # Since Report model might not exist, we'll skip this for safety
    print("Reports skipped (safety measure - model might not exist)")
    return False

def main():
    """Main function to safely enhance data"""
    print("Starting safe data enhancement...")
    
    app = create_app()
    
    with app.app_context():
        # Add data safely
        users_added = safe_add_users()
        favorites_added = safe_add_favorites()
        inquiries_added = safe_add_inquiries()
        feedback_added = safe_add_feedback()
        blog_updated = safe_add_blog_posts()
        reports_added = safe_add_reports()
        
        print("\n" + "="*50)
        print("SAFE DATA ENHANCEMENT COMPLETED!")
        print("="*50)
        print(f"Users: {'Added' if users_added else 'Already exist'}")
        print(f"Favorites: {'Added' if favorites_added else 'No new additions'}")
        print(f"Inquiries: {'Added' if inquiries_added else 'No new additions'}")
        print(f"Feedback: {'Added' if feedback_added else 'Already exist'}")
        print(f"Blog Posts: {'Updated' if blog_updated else 'Already complete'}")
        print(f"Reports: Skipped (safety)")
        print("="*50)
        print("Platform enhanced safely - no schema changes!")

if __name__ == '__main__':
    main()
