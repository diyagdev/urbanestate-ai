#!/usr/bin/env python3
"""
Seed Data Script for UrbanEstate AI
Generates realistic Indian property data for testing
"""

import os
import sys
import random
from datetime import datetime, timedelta
import json

# Add parent directory to path to import app modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import db, User, Property, PropertyImage, Inquiry
from app import create_app

def clear_existing_data():
    """Clear all existing data from tables in correct order"""
    print("Clearing existing data...")
    
    # Clear in order of dependencies (child tables first)
    db.session.query(PropertyImage).delete()
    db.session.query(Inquiry).delete()
    db.session.query(Property).delete() 
    db.session.query(User).delete()
    
    db.session.commit()
    print("All existing data cleared.")

def create_seed_users():
    """Create seed users for different roles with bcrypt hashing"""
    users_data = [
        {
            'name': 'Admin User',
            'email': 'admin@urbanestate.ai',
            'role': 'Admin',
            'password': 'admin123'
        },
        {
            'name': 'John Buyer',
            'email': 'buyer@urbanestate.ai',
            'role': 'Buyer',
            'password': 'buyer123'
        },
        {
            'name': 'Sarah Seller',
            'email': 'seller@urbanestate.ai',
            'role': 'Seller',
            'password': 'seller123'
        },
        {
            'name': 'Mike Agent',
            'email': 'agent@urbanestate.ai',
            'role': 'Agent',
            'password': 'agent123'
        },
        {
            'name': 'Lisa Investor',
            'email': 'investor@urbanestate.ai',
            'role': 'Investor',
            'password': 'investor123'
        }
    ]
    
    created_users = []
    for user_data in users_data:
        # Create user directly since we cleared all data
        user = User(
            name=user_data['name'],
            email=user_data['email'],
            role=user_data['role']
        )
        user.set_password(user_data['password'])  # Uses bcrypt hashing
        db.session.add(user)
        created_users.append(user)
        print(f"Created user: {user.email}")
    
    db.session.commit()
    print(f"Created {len(created_users)} users")
    return created_users

def generate_property_data():
    """Generate realistic Indian property data"""
    
    # Property titles by type
    titles = {
        'Apartment': [
            'Modern 2BHK in Prime Location',
            'Luxury 3BHK with City View',
            'Spacious 1BHK Studio Apartment',
            'Premium 4BHK Penthouse',
            'Affordable 2BHK for Family',
            'Elegant 3BHK with Balcony',
            'Cozy 1BHK Near Metro',
            'Deluxe 2BHK with Amenities',
            'Premium 3BHK Garden Facing',
            'Spacious 2BHK Near IT Park'
        ],
        'House': [
            'Independent 3BHK House',
            'Spacious 4BHK Bungalow',
            'Modern 2BHK Independent House',
            'Luxury 5BHK Traditional House',
            'Cozy 2BHK Cottage Style',
            'Elegant 3BHK Townhouse',
            'Traditional 4BHK Family Home',
            'Contemporary 3BHK Modern House'
        ],
        'Villa': [
            'Luxury 4BHK Villa with Pool',
            'Modern 3BHK Independent Villa',
            'Spacious 5BHK Premium Villa',
            'Elegant 4BHK Garden Villa',
            'Contemporary 3BHK Villa',
            'Exclusive 5BHK Luxury Villa',
            'Premium 4BHK Gated Community Villa'
        ],
        'Condo': [
            'Premium 2BHK Condo',
            'Luxury 3BHK Condo',
            'Modern 1BHK Condo',
            'Spacious 4BHK Condo',
            'Elegant 2BHK Condo'
        ],
        'Commercial': [
            'Office Space in Business District',
            'Retail Shop on Main Street',
            'Commercial Complex for Lease',
            'Business Center with Parking',
            'Shop in Prime Commercial Area',
            'Office Space in IT Hub'
        ],
        'Land': [
            'Residential Plot for Development',
            'Commercial Land for Investment',
            'Agricultural Land with Road Access',
            'Industrial Plot with Facilities',
            'Residential Plot in Gated Community'
        ]
    }
    
    # Descriptions
    descriptions = [
        'Beautifully designed property with modern amenities and excellent connectivity to major landmarks.',
        'Prime location property with easy access to schools, hospitals, shopping centers, and public transport.',
        'Well-maintained property with spacious rooms, natural lighting throughout, and premium fittings.',
        'Modern construction with high-quality materials, contemporary design, and state-of-the-art facilities.',
        'Strategically located property with great investment potential, high rental yield, and excellent neighborhood.',
        'Elegant property featuring contemporary architecture, luxury amenities, and peaceful surroundings.',
        'Spacious and well-ventilated property perfect for families, with proximity to educational institutions.',
        'Premium property with luxury amenities, excellent connectivity, and well-developed infrastructure.'
    ]
    
    # Indian cities with correct states and coordinates
    cities_data = {
        # Maharashtra
        'Pune': {
            'state': 'Maharashtra',
            'lat': 18.5204,
            'lng': 73.8567,
            'localities': ['Baner', 'Koregaon Park', 'Kalyani Nagar', 'Viman Nagar', 'Aundh', 'Wakad', 'Hinjewadi', 'Pimpri'],
            'pin_codes': ['411045', '411001', '411014', '411026', '411007', '411057', '411057', '411018']
        },
        'Mumbai': {
            'state': 'Maharashtra',
            'lat': 19.0760,
            'lng': 72.8777,
            'localities': ['Andheri West', 'Bandra', 'Juhu', 'Worli', 'Powai', 'Goregaon', 'Kandivali', 'Borivali'],
            'pin_codes': ['400058', '400050', '400049', '400018', '400076', '400063', '400067', '400091']
        },
        'Nagpur': {
            'state': 'Maharashtra',
            'lat': 21.1458,
            'lng': 79.0882,
            'localities': ['Civil Lines', 'Sadar', 'Dharampeth', 'Ramdaspeth', 'Laxmi Nagar', 'Wardhaman Nagar'],
            'pin_codes': ['440001', '440001', '440013', '440010', '440022', '440008']
        },
        # Karnataka
        'Bangalore': {
            'state': 'Karnataka',
            'lat': 12.9716,
            'lng': 77.5946,
            'localities': ['Whitefield', 'Indiranagar', 'Koramangala', 'HSR Layout', 'Jayanagar', 'Marathahalli', 'Electronic City', 'Bannerghatta'],
            'pin_codes': ['560066', '560038', '560095', '560102', '560041', '560037', '560100', '560076']
        },
        'Mysore': {
            'state': 'Karnataka',
            'lat': 12.2958,
            'lng': 76.6394,
            'localities': ['Saraswathipuram', 'Vijayanagar', 'Kuvempu Nagar', 'Gokulam', 'Hebbal', 'Nazrabad'],
            'pin_codes': ['570009', '570017', '570023', '570002', '570018', '570028']
        },
        # Telangana
        'Hyderabad': {
            'state': 'Telangana',
            'lat': 17.3850,
            'lng': 78.4867,
            'localities': ['Gachibowli', 'Banjara Hills', 'Jubilee Hills', 'Madhapur', 'Kukatpally', 'Secunderabad', 'HITEC City', 'Begumpet'],
            'pin_codes': ['500032', '500034', '500033', '500081', '500072', '500003', '500081', '500016']
        },
        'Warangal': {
            'state': 'Telangana',
            'lat': 18.0000,
            'lng': 79.5800,
            'localities': ['Kazipet', 'Hanamkonda', 'Warangal Fort', 'Kallur', 'Thorrur'],
            'pin_codes': ['506001', '506001', '506001', '506122', '506334']
        },
        # Delhi
        'New Delhi': {
            'state': 'Delhi',
            'lat': 28.6139,
            'lng': 77.2090,
            'localities': ['Connaught Place', 'Karol Bagh', 'Dwarka', 'Rohini', 'Lajpat Nagar', 'Greater Kailash', 'Vasant Kunj', 'Saket'],
            'pin_codes': ['110001', '110005', '110075', '110085', '110024', '110048', '110070', '110017']
        },
        # Tamil Nadu
        'Chennai': {
            'state': 'Tamil Nadu',
            'lat': 13.0827,
            'lng': 80.2707,
            'localities': ['T. Nagar', 'Anna Nagar', 'Velachery', 'Adyar', 'Mylapore', 'Nungambakkam', 'Besant Nagar', 'Egmore'],
            'pin_codes': ['600017', '600040', '600042', '600020', '600004', '600034', '600090', '600008']
        }
    }
    
    # Amenities
    amenities_list = [
        'Swimming Pool', 'Gym', 'Parking', 'Security', 'Garden', 'Clubhouse',
        'Power Backup', 'Lift', 'Water Supply', 'Gas Pipeline', 'Internet',
        'CCTV', 'Intercom', 'Rain Water Harvesting', 'Solar Panels', 'Kids Play Area',
        'Jogging Track', 'Community Hall', 'ATM', 'Grocery Store', 'Pharmacy'
    ]
    
    # Unsplash real estate images
    unsplash_images = [
        'https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=800&h=600&fit=crop&crop=entropy&auto=format',
        'https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800&h=600&fit=crop&crop=entropy&auto=format',
        'https://images.unsplash.com/photo-1600047509797-be0183b161ab?w=800&h=600&fit=crop&crop=entropy&auto=format',
        'https://images.unsplash.com/photo-1600566753376-12c8ab7fb75b?w=800&h=600&fit=crop&crop=entropy&auto=format',
        'https://images.unsplash.com/photo-1600585154526-990dced4db0d?w=800&h=600&fit=crop&crop=entropy&auto=format',
        'https://images.unsplash.com/photo-1600607687939-ce8a6e25f02f?w=800&h=600&fit=crop&crop=entropy&auto=format',
        'https://images.unsplash.com/photo-1600210472415-011017d73874?w=800&h=600&fit=crop&crop=entropy&auto=format',
        'https://images.unsplash.com/photo-1600596542815-ff1940ddff7e?w=800&h=600&fit=crop&crop=entropy&auto=format',
        'https://images.unsplash.com/photo-1600607687644-c717973a514d?w=800&h=600&fit=crop&crop=entropy&auto=format',
        'https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=800&h=600&fit=crop&crop=entropy&auto=format'
    ]
    
    properties = []
    
    for i in range(40):
        # Random city and its data
        city_name = random.choice(list(cities_data.keys()))
        city_info = cities_data[city_name]
        locality = random.choice(city_info['localities'])
        pin_code = random.choice(city_info['pin_codes'])
        
        # Add some random offset to coordinates
        lat = city_info['lat'] + random.uniform(-0.05, 0.05)
        lng = city_info['lng'] + random.uniform(-0.05, 0.05)
        
        # Random property type
        property_type = random.choice(['Apartment', 'House', 'Villa', 'Condo', 'Commercial', 'Land'])
        
        # Generate title
        title_options = titles[property_type]
        title = random.choice(title_options)
        
        # Generate realistic area and price based on type and city (INR)
        if property_type == 'Apartment':
            area = random.randint(600, 3000)
            base_price = random.randint(4000000, 12000000)  # ₹40L - ₹1.2Cr
        elif property_type == 'House':
            area = random.randint(1000, 5000)
            base_price = random.randint(8000000, 30000000)  # ₹80L - ₹3Cr
        elif property_type == 'Villa':
            area = random.randint(2000, 8000)
            base_price = random.randint(15000000, 50000000)  # ₹1.5Cr - ₹5Cr
        elif property_type == 'Condo':
            area = random.randint(600, 2500)
            base_price = random.randint(5000000, 20000000)  # ₹50L - ₹2Cr
        elif property_type == 'Commercial':
            area = random.randint(500, 10000)
            base_price = random.randint(10000000, 80000000)  # ₹1Cr - ₹8Cr
        else:  # Land
            area = random.randint(1000, 20000)
            base_price = random.randint(2000000, 30000000)  # ₹20L - ₹3Cr
        
        # Adjust price based on city
        city_multiplier = {
            'Mumbai': 1.8,
            'Pune': 1.2,
            'Nagpur': 0.8,
            'Bangalore': 1.5,
            'Mysore': 0.7,
            'Hyderabad': 1.1,
            'Warangal': 0.6,
            'New Delhi': 1.6,
            'Chennai': 1.0
        }
        
        price = int(base_price * city_multiplier.get(city_name, 1.0))
        price_per_sqft = round(price / area, 2)
        
        # Random BHK (not for land)
        if property_type == 'Land':
            bhk = 0
        else:
            bhk = random.choice([1, 2, 3, 4, 5])
        
        # Random year built
        year_built = random.randint(1990, 2023)
        
        # Random features
        furnishing = random.choice(['Unfurnished', 'Semi-Furnished', 'Fully-Furnished', None])
        parking = random.choice(['2 cars', '1 car', 'Covered', 'Open', None])
        balcony = random.choice(['2 balconies', '1 balcony', '3 balconies', None])
        
        # Random amenities (3-8 amenities)
        num_amenities = random.randint(3, 8)
        selected_amenities = random.sample(amenities_list, num_amenities)
        amenities = ', '.join(selected_amenities)
        
        # Generate realistic address
        house_number = random.randint(1, 999)
        street_name = random.choice(['Main Road', 'Cross Road', 'Street', 'Avenue', 'Lane'])
        full_address = f'{house_number}, {street_name}, {locality}, {city_name} {pin_code}'
        
        # Create property data
        property_data = {
            'title': title,
            'description': random.choice(descriptions),
            'country': 'India',
            'state': city_info['state'],
            'city': city_name,
            'locality': locality,
            'full_address': full_address,
            'latitude': lat,
            'longitude': lng,
            'property_type': property_type,
            'bhk': bhk,
            'bath': random.randint(1, bhk + 1),  # Bathrooms between 1 and bhk+1
            'area_sqft': area,
            'price': price,
            'price_per_sqft': price_per_sqft,
            'year_built': year_built,
            'floor': f'{random.randint(1, 15)}{random.choice(["st", "nd", "rd", "th"])} floor' if property_type in ['Apartment', 'Condo'] else None,
            'furnishing': furnishing,
            'parking': parking,
            'balcony': balcony,
            'amenities': amenities,
            'status': random.choice(['Available', 'Available', 'Available', 'Pending', 'Sold']),
            'listed_by_user_id': random.choice([2, 3, 4])  # Seller or Agent IDs
        }
        
        properties.append(property_data)
    
    return properties

def create_seed_properties():
    """Create seed properties"""
    properties_data = generate_property_data()
    
    # Get real user IDs
    seller_user = User.query.filter_by(email='seller@urbanestate.ai').first()
    agent_user = User.query.filter_by(email='agent@urbanestate.ai').first()
    
    seller_id = seller_user.id if seller_user else 3
    agent_id = agent_user.id if agent_user else 4
    
    for i, prop_data in enumerate(properties_data):
        # Assign properties to real users
        if i % 2 == 0:
            prop_data['listed_by_user_id'] = seller_id  # Sarah Seller
        else:
            prop_data['listed_by_user_id'] = agent_id  # Mike Agent
        
        property = Property(**prop_data)
        db.session.add(property)
        db.session.flush()  # Get the property ID without committing
        
        # Create main image
        main_image = PropertyImage(
            property_id=property.id,
            image_path=f"uploads/properties/property_{i+1}_main.jpg",
            is_main=True
        )
        db.session.add(main_image)
        
        # Create 2-3 gallery images
        gallery_images = [
            PropertyImage(property_id=property.id, image_path=f"uploads/properties/property_{i+1}_gallery1.jpg", is_main=False),
            PropertyImage(property_id=property.id, image_path=f"uploads/properties/property_{i+1}_gallery2.jpg", is_main=False),
            PropertyImage(property_id=property.id, image_path=f"uploads/properties/property_{i+1}_gallery3.jpg", is_main=False)
        ]
        db.session.add_all(gallery_images)
    
    db.session.commit()
    print(f"Created {len(properties_data)} properties")
    print(f"Properties assigned to: Sarah Seller ({seller_id}) and Mike Agent ({agent_id})")

def cleanup_gallery_images():
    """Clean up duplicated and incorrectly formatted gallery images"""
    print("Cleaning up gallery images...")
    
    properties = Property.query.all()
    
    for p in properties:
        if p.gallery_images:
            # Handle JSON string case (from seed data)
            if isinstance(p.gallery_images, str):
                try:
                    # Parse JSON string to list
                    gallery_list = json.loads(p.gallery_images)
                except:
                    # If parsing fails, set to empty list
                    gallery_list = []
            else:
                # Already a list
                gallery_list = p.gallery_images
            
            # Remove duplicates and limit to 10 images
            unique_images = list(set(gallery_list))
            p.gallery_images = unique_images[:10]  # limit to 10 images max
            
            print(f"  - Fixed {p.title}: {len(unique_images)} gallery images")
    
    db.session.commit()
    print("Gallery images cleanup completed.")

def main():
    """Main function to run the seeding process"""
    print("=== UrbanEstate AI Seed Data Script ===")
    
    app = create_app()
    
    with app.app_context():
        # Clear existing data
        print("Clearing existing properties...")
        clear_existing_data()
        
        # Create users
        print("Creating users...")
        users = create_seed_users()
        
        # Create properties
        print("Creating properties...")
        create_seed_properties()
        
        # Clean up any invalid status values
        print("Cleaning up invalid property status values...")
        invalid_count = Property.query.filter_by(status="Rejected").update({
            "status": "Pending"
        })
        db.session.commit()
        if invalid_count > 0:
            print(f"Updated {invalid_count} properties from 'Rejected' to 'Pending' status.")
        
        print("Seed data creation completed!")
        
        # Print summary
        total_users = User.query.count()
        total_properties = Property.query.count()
        
        print(f"\nDatabase Summary:")
        print(f"Total Users: {total_users}")
        print(f"Total Properties: {total_properties}")
        
        print("\nSample Properties:")
        properties = Property.query.limit(5).all()
        for prop in properties:
            print(f"- {prop.title} in {prop.city}, {prop.state} - Rs.{prop.price:,.0f}")

if __name__ == '__main__':
    import sys
    
    # Check if cleanup argument is passed
    if len(sys.argv) > 1 and sys.argv[1] == 'cleanup':
        app = create_app()
        with app.app_context():
            cleanup_gallery_images()
    else:
        main()
