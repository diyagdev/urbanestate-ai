#!/usr/bin/env python3
"""
UrbanEstate AI - Complete Realistic Database Seed
Creates realistic Indian real estate data with no repetition
"""

import sys
import os
from datetime import datetime, timedelta
import random

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app import create_app, db
from models import User, Property, Inquiry, Favorite, Feedback, BlogPost, PropertyImage, Locality, LeadInquiry, LeadMessage, LocalityInsight, Contact, LeadStatus
from werkzeug.security import generate_password_hash

def create_users():
    """Create realistic users with Indian names"""
    print("Creating users...")
    
    users_data = [
        # Admin
        {
            'name': 'Admin User',
            'email': 'admin@urbanestate.ai',
            'password': 'admin123',
            'role': 'Admin',
            'phone': '+91 9876543200'
        },
        # Sellers
        {
            'name': 'Rajesh Sharma',
            'email': 'rajesh.sharma@email.com',
            'password': 'seller123',
            'role': 'Seller',
            'phone': '+91 9876543201',
            'city': 'Mumbai'
        },
        {
            'name': 'Priya Mehta',
            'email': 'priya.mehta@email.com',
            'password': 'seller123',
            'role': 'Seller',
            'phone': '+91 9876543202',
            'city': 'Pune'
        },
        {
            'name': 'Arjun Reddy',
            'email': 'arjun.reddy@email.com',
            'password': 'seller123',
            'role': 'Seller',
            'phone': '+91 9876543203',
            'city': 'Hyderabad'
        },
        {
            'name': 'Sneha Iyer',
            'email': 'sneha.iyer@email.com',
            'password': 'seller123',
            'role': 'Seller',
            'phone': '+91 9876543204',
            'city': 'Chennai'
        },
        {
            'name': 'Vikram Singh',
            'email': 'vikram.singh@email.com',
            'password': 'seller123',
            'role': 'Seller',
            'phone': '+91 9876543205',
            'city': 'Delhi'
        },
        # Buyers
        {
            'name': 'Karan Patel',
            'email': 'karan.patel@email.com',
            'password': 'buyer123',
            'role': 'Buyer',
            'phone': '+91 9876543206'
        },
        {
            'name': 'Neha Kapoor',
            'email': 'neha.kapoor@email.com',
            'password': 'buyer123',
            'role': 'Buyer',
            'phone': '+91 9876543207'
        },
        {
            'name': 'Rohit Verma',
            'email': 'rohit.verma@email.com',
            'password': 'buyer123',
            'role': 'Buyer',
            'phone': '+91 9876543208'
        },
        {
            'name': 'Ananya Das',
            'email': 'ananya.das@email.com',
            'password': 'buyer123',
            'role': 'Buyer',
            'phone': '+91 9876543209'
        },
        {
            'name': 'Aditya Joshi',
            'email': 'aditya.joshi@email.com',
            'password': 'buyer123',
            'role': 'Buyer',
            'phone': '+91 9876543210'
        },
        # Agents
        {
            'name': 'Amit Verma',
            'email': 'amit.verma@email.com',
            'password': 'agent123',
            'role': 'Agent',
            'phone': '+91 9876543211'
        },
        {
            'name': 'Kavita Nair',
            'email': 'kavita.nair@email.com',
            'password': 'agent123',
            'role': 'Agent',
            'phone': '+91 9876543212'
        },
        {
            'name': 'Sameer Khan',
            'email': 'sameer.khan@email.com',
            'password': 'agent123',
            'role': 'Agent',
            'phone': '+91 9876543213'
        }
    ]
    
    created_users = []
    for user_data in users_data:
        user = User(
            name=user_data['name'],
            email=user_data['email'],
            password_hash=generate_password_hash(user_data['password']),
            role=user_data['role'],
            phone=user_data.get('phone'),
            is_active=True
        )
        db.session.add(user)
        created_users.append(user)
    
    db.session.commit()
    print(f"Created {len(created_users)} users")
    return created_users

def create_properties(users):
    """Create realistic properties with no repetition"""
    print("Creating properties...")
    
    properties_data = [
        # Rajesh Sharma (Mumbai) - 10 properties
        {
            'seller_email': 'rajesh.sharma@email.com',
            'properties': [
                {
                    'title': 'Sea View 3BHK Apartment in Bandra',
                    'city': 'Mumbai',
                    'locality': 'Bandra West',
                    'address': '123 Linking Road, Bandra West, Mumbai - 400050',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1450,
                    'price': 28000000,
                    'status': 'Available',
                    'description': 'Luxurious 3BHK sea view apartment in the heart of Bandra. This premium property offers breathtaking views of the Arabian Sea and Mumbai skyline. The apartment features modern interiors with wooden flooring, modular kitchen, and spacious balconies. Located in one of Mumbai\'s most prestigious neighborhoods with easy access to high-end restaurants, shopping malls, and international schools. The building offers 24/7 security, swimming pool, gym, and covered parking.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House", "Garden"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2020,
                    'floor': '15th Floor (Total 20 Floors)',
                    'image_keywords': 'apartment,sea view,luxury'
                },
                {
                    'title': 'Modern 2BHK in Andheri East',
                    'city': 'Mumbai',
                    'locality': 'Andheri East',
                    'address': '456 Sakinaka, Andheri East, Mumbai - 400069',
                    'property_type': 'Apartment',
                    'bhk': 2,
                    'bath': 2,
                    'area_sqft': 980,
                    'price': 15000000,
                    'status': 'Sold',
                    'description': 'Well-designed 2BHK apartment in Andheri East, perfect for young professionals. The property offers excellent connectivity to the metro station and international airport. Features include modern kitchen with premium appliances, spacious living room, and master bedroom with attached bathroom. The complex provides amenities like gym, children\'s play area, and 24-hour security.',
                    'amenities': '["Parking", "Gym", "Security", "Lift", "Power Backup", "Children\'s Play Area"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2019,
                    'floor': '8th Floor (Total 12 Floors)',
                    'image_keywords': 'apartment,modern,urban'
                },
                {
                    'title': 'Spacious 4BHK in Juhu',
                    'city': 'Mumbai',
                    'locality': 'Juhu',
                    'address': '789 Juhu Scheme, Juhu, Mumbai - 400049',
                    'property_type': 'Apartment',
                    'bhk': 4,
                    'bath': 3,
                    'area_sqft': 2200,
                    'price': 45000000,
                    'status': 'Available',
                    'description': 'Ultra-luxurious 4BHK apartment in the prime location of Juhu. This spacious property offers panoramic sea views and is located close to Juhu Beach. The apartment features premium marble flooring, designer kitchen, home theater room, and servant quarters. Building amenities include private elevator access, swimming pool, health club, and landscaped gardens.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House", "Garden", "Home Theater", "Servant Quarters"]',
                    'parking': '3 Cars',
                    'balcony': '3',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2021,
                    'floor': '18th Floor (Total 25 Floors)',
                    'image_keywords': 'apartment,luxury,spacious'
                },
                {
                    'title': 'Penthouse in Worli',
                    'city': 'Mumbai',
                    'locality': 'Worli',
                    'address': '321 Worli Sea Face, Worli, Mumbai - 400018',
                    'property_type': 'Apartment',
                    'bhk': 5,
                    'bath': 4,
                    'area_sqft': 3500,
                    'price': 75000000,
                    'status': 'Pending',
                    'description': 'Exclusive penthouse in Worli with stunning panoramic views of the Mumbai skyline and sea. This luxury property features private terrace garden, jacuzzi, home automation system, and premium Italian marble flooring. The penthouse includes 5 bedrooms, private elevator, swimming pool, and entertainment room. Located in Mumbai\'s most prestigious commercial and residential hub.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House", "Garden", "Home Automation", "Private Elevator", "Terrace Garden"]',
                    'parking': '4 Cars',
                    'balcony': '4',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2022,
                    'floor': 'Penthouse (Total 30 Floors)',
                    'image_keywords': 'penthouse,luxury,terrace'
                },
                {
                    'title': 'Commercial Office Space in BKC',
                    'city': 'Mumbai',
                    'locality': 'Bandra Kurla Complex',
                    'address': '456 G Block, BKC, Mumbai - 400051',
                    'property_type': 'Commercial',
                    'bhk': 0,
                    'bath': 4,
                    'area_sqft': 2500,
                    'price': 35000000,
                    'status': 'Available',
                    'description': 'Premium commercial office space in Bandra Kurla Complex, Mumbai\'s premier business district. This fully furnished office features modern workstations, conference rooms, private cabins, and reception area. The building offers 24/7 security, power backup, high-speed elevators, and ample parking. Ideal for multinational companies and startups.',
                    'amenities': '["Parking", "Security", "Lift", "Power Backup", "Conference Rooms", "Reception", "Cafeteria"]',
                    'parking': '10 Cars',
                    'balcony': '0',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2020,
                    'floor': '12th Floor (Total 15 Floors)',
                    'image_keywords': 'office,commercial,modern'
                },
                {
                    'title': 'Studio Apartment in Marine Lines',
                    'city': 'Mumbai',
                    'locality': 'Marine Lines',
                    'address': '789 Marine Drive, Marine Lines, Mumbai - 400020',
                    'property_type': 'Apartment',
                    'bhk': 1,
                    'bath': 1,
                    'area_sqft': 450,
                    'price': 8000000,
                    'status': 'Available',
                    'description': 'Compact studio apartment in Marine Lines with queen\'s necklace view. Perfect for singles or young couples. The studio features an open-plan layout with modern kitchenette, Murphy bed, and smart storage solutions. Building amenities include 24/7 security, gym, and rooftop garden. Located close to Churchgate station and Marine Drive promenade.',
                    'amenities': '["Parking", "Gym", "Security", "Lift", "Rooftop Garden", "Smart Storage"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2021,
                    'floor': '6th Floor (Total 10 Floors)',
                    'image_keywords': 'studio,apartment,compact'
                },
                {
                    'title': '3BHK in Powai',
                    'city': 'Mumbai',
                    'locality': 'Powai',
                    'address': '123 Hiranandani Gardens, Powai, Mumbai - 400076',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1350,
                    'price': 18000000,
                    'status': 'Sold',
                    'description': 'Beautiful 3BHK apartment in Hiranandani Gardens, Powai. This property offers lush green views and is located in one of Mumbai\'s well-planned residential complexes. Features include modular kitchen, spacious bedrooms, and covered parking. Complex amenities include swimming pool, tennis court, jogging track, and shopping center within the premises.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Tennis Court", "Jogging Track", "Shopping Center"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2018,
                    'floor': '10th Floor (Total 18 Floors)',
                    'image_keywords': 'apartment,residential,garden'
                },
                {
                    'title': '2BHK in Ghatkopar',
                    'city': 'Mumbai',
                    'locality': 'Ghatkopar West',
                    'address': '456 MG Road, Ghatkopar West, Mumbai - 400086',
                    'property_type': 'Apartment',
                    'bhk': 2,
                    'bath': 2,
                    'area_sqft': 850,
                    'price': 12000000,
                    'status': 'Available',
                    'description': 'Affordable 2BHK apartment in Ghatkopar West with excellent metro connectivity. This property is perfect for small families and offers good value for money. Features include modern kitchen, spacious living area, and cross ventilation. Building amenities include security, parking, and children\'s play area.',
                    'amenities': '["Parking", "Security", "Lift", "Children\'s Play Area", "Power Backup"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Unfurnished',
                    'year_built': 2017,
                    'floor': '5th Floor (Total 8 Floors)',
                    'image_keywords': 'apartment,affordable,family'
                },
                {
                    'title': 'Luxury Villa in Malabar Hill',
                    'city': 'Mumbai',
                    'locality': 'Malabar Hill',
                    'address': '789 Malabar Hill, Mumbai - 400006',
                    'property_type': 'Villa',
                    'bhk': 6,
                    'bath': 5,
                    'area_sqft': 5500,
                    'price': 120000000,
                    'status': 'Available',
                    'description': 'Exclusive luxury villa in Mumbai\'s most prestigious location - Malabar Hill. This heritage property combines classic architecture with modern amenities. Features include private swimming pool, landscaped garden, home theater, wine cellar, and servant quarters. The villa offers panoramic sea views and is located close to Hanging Gardens and Kamala Nehru Park.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Garden", "Home Theater", "Wine Cellar", "Servant Quarters", "Power Backup"]',
                    'parking': '6 Cars',
                    'balcony': '0',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 1995,
                    'floor': 'Ground + 2 Floors',
                    'image_keywords': 'villa,luxury,heritage'
                },
                {
                    'title': '1RK in Dadar',
                    'city': 'Mumbai',
                    'locality': 'Dadar East',
                    'address': '123 Dadar TT, Dadar East, Mumbai - 400014',
                    'property_type': 'Apartment',
                    'bhk': 1,
                    'bath': 1,
                    'area_sqft': 350,
                    'price': 6000000,
                    'status': 'Available',
                    'description': 'Compact 1RK apartment in Dadar East, perfect for students or working professionals. This budget-friendly property offers excellent railway connectivity and is close to educational institutions. Features include efficient space utilization, basic kitchen setup, and common parking. Building amenities include security and water supply.',
                    'amenities': '["Security", "Water Supply", "Common Parking"]',
                    'parking': '0',
                    'balcony': '1',
                    'furnishing': 'Unfurnished',
                    'year_built': 2015,
                    'floor': '3rd Floor (Total 5 Floors)',
                    'image_keywords': 'apartment,compact,budget'
                }
            ]
        },
        # Priya Mehta (Pune) - 9 properties
        {
            'seller_email': 'priya.mehta@email.com',
            'properties': [
                {
                    'title': 'Modern 2BHK Flat in Hinjewadi',
                    'city': 'Pune',
                    'locality': 'Hinjewadi Phase 1',
                    'address': '123 Rajiv Gandhi Infotech Park, Hinjewadi, Pune - 411057',
                    'property_type': 'Apartment',
                    'bhk': 2,
                    'bath': 2,
                    'area_sqft': 980,
                    'price': 8500000,
                    'status': 'Available',
                    'description': 'Modern 2BHK apartment in Hinjewadi, Pune\'s IT hub. This property is perfect for tech professionals working in nearby IT parks. Features include modular kitchen, premium fittings, and dedicated workspace. Complex amenities include gym, swimming pool, and 24/7 security. Located close to Mumbai-Pune Expressway.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House"]',
                    'parking': '1 Car',
                    'balcony': '2',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2021,
                    'floor': '7th Floor (Total 14 Floors)',
                    'image_keywords': 'apartment,modern,it hub'
                },
                {
                    'title': '3BHK in Kalyani Nagar',
                    'city': 'Pune',
                    'locality': 'Kalyani Nagar',
                    'address': '456 Aga Khan Road, Kalyani Nagar, Pune - 411014',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1450,
                    'price': 15000000,
                    'status': 'Sold',
                    'description': 'Spacious 3BHK apartment in upscale Kalyani Nagar. This premium property offers modern lifestyle with proximity to high-end restaurants, malls, and IT companies. Features include Italian marble flooring, designer kitchen, and master bedroom with walk-in closet. Building amenities include rooftop swimming pool, gym, and landscaped gardens.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House", "Garden", "Walk-in Closet"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2020,
                    'floor': '12th Floor (Total 18 Floors)',
                    'image_keywords': 'apartment,premium,upscale'
                },
                {
                    'title': 'Independent House in Koregaon Park',
                    'city': 'Pune',
                    'locality': 'Koregaon Park',
                    'address': '789 North Main Road, Koregaon Park, Pune - 411001',
                    'property_type': 'House',
                    'bhk': 4,
                    'bath': 3,
                    'area_sqft': 2800,
                    'price': 35000000,
                    'status': 'Available',
                    'description': 'Beautiful independent house in the posh Koregaon Park area. This property offers luxury living with private garden and modern amenities. Features include spacious living areas, designer kitchen, home office, and servant quarters. Located close to O Hotel, German Bakery, and Pune Railway Station.',
                    'amenities': '["Parking", "Garden", "Security", "Power Backup", "Home Office", "Servant Quarters", "Water Storage"]',
                    'parking': '3 Cars',
                    'balcony': '0',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2018,
                    'floor': 'Ground + 1 Floor',
                    'image_keywords': 'house,independent,luxury'
                },
                {
                    'title': '1BHK in Kothrud',
                    'city': 'Pune',
                    'locality': 'Kothrud',
                    'address': '123 Karve Road, Kothrud, Pune - 411038',
                    'property_type': 'Apartment',
                    'bhk': 1,
                    'bath': 1,
                    'area_sqft': 650,
                    'price': 5500000,
                    'status': 'Available',
                    'description': 'Compact 1BHK apartment in Kothrud, ideal for students and young professionals. This budget-friendly property offers good connectivity to educational institutions and IT hubs. Features include efficient space planning, basic kitchen setup, and cross ventilation. Building amenities include security and parking.',
                    'amenities': '["Parking", "Security", "Lift", "Water Supply"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Unfurnished',
                    'year_built': 2019,
                    'floor': '4th Floor (Total 7 Floors)',
                    'image_keywords': 'apartment,compact,budget'
                },
                {
                    'title': '4BHK in Magarpatta City',
                    'city': 'Pune',
                    'locality': 'Magarpatta City',
                    'address': '456 Cyber City, Magarpatta City, Pune - 411013',
                    'property_type': 'Apartment',
                    'bhk': 4,
                    'bath': 3,
                    'area_sqft': 2100,
                    'price': 22000000,
                    'status': 'Pending',
                    'description': 'Luxurious 4BHK apartment in Magarpatta City, Pune\'s integrated township. This premium property offers modern lifestyle with all amenities within the complex. Features include spacious rooms, modular kitchen, and home automation. Complex amenities include international school, hospital, shopping mall, and sports facilities.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House", "Garden", "Home Automation", "Sports Facilities"]',
                    'parking': '2 Cars',
                    'balcony': '3',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2022,
                    'floor': '15th Floor (Total 20 Floors)',
                    'image_keywords': 'apartment,luxury,township'
                },
                {
                    'title': '3BHK in Baner',
                    'city': 'Pune',
                    'locality': 'Baner',
                    'address': '789 Baner-Pashan Link Road, Baner, Pune - 411045',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1650,
                    'price': 18000000,
                    'status': 'Available',
                    'description': 'Modern 3BHK apartment in rapidly developing Baner area. This property offers excellent connectivity to Hinjewadi and Mumbai-Pune Expressway. Features include contemporary interiors, spacious balconies, and premium fittings. Building amenities include gym, children\'s play area, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Lift", "Power Backup", "Children\'s Play Area", "Club House"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2021,
                    'floor': '9th Floor (Total 16 Floors)',
                    'image_keywords': 'apartment,modern,developing'
                },
                {
                    'title': '2BHK in Viman Nagar',
                    'city': 'Pune',
                    'locality': 'Viman Nagar',
                    'address': '123 Airport Road, Viman Nagar, Pune - 411014',
                    'property_type': 'Apartment',
                    'bhk': 2,
                    'bath': 2,
                    'area_sqft': 950,
                    'price': 9000000,
                    'status': 'Sold',
                    'description': 'Well-located 2BHK apartment in Viman Nagar, close to Pune Airport. This property is ideal for frequent travelers and aviation professionals. Features include modern kitchen, spacious living area, and covered parking. Building amenities include gym, swimming pool, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2020,
                    'floor': '6th Floor (Total 12 Floors)',
                    'image_keywords': 'apartment,airport,convenient'
                },
                {
                    'title': 'Penthouse in Aundh',
                    'city': 'Pune',
                    'locality': 'Aundh',
                    'address': '456 Aundh Road, Aundh, Pune - 411007',
                    'property_type': 'Apartment',
                    'bhk': 4,
                    'bath': 3,
                    'area_sqft': 2800,
                    'price': 32000000,
                    'status': 'Available',
                    'description': 'Exclusive penthouse in upscale Aundh area with panoramic city views. This luxury property features private terrace garden, home theater, and premium finishes. The penthouse includes 4 bedrooms, private elevator access, and servant quarters. Located close to educational institutions and shopping centers.',
                    'amenities': '["Parking", "Gym", "Security", "Terrace Garden", "Lift", "Power Backup", "Home Theater", "Servant Quarters"]',
                    'parking': '3 Cars',
                    'balcony': '4',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2022,
                    'floor': 'Penthouse (Total 18 Floors)',
                    'image_keywords': 'penthouse,terrace,exclusive'
                },
                {
                    'title': '3BHK in Wakad',
                    'city': 'Pune',
                    'locality': 'Wakad',
                    'address': '789 Wakad-Hinjewadi Road, Wakad, Pune - 411057',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1550,
                    'price': 17000000,
                    'status': 'Available',
                    'description': 'Modern 3BHK apartment in fast-developing Wakad area. This property offers excellent connectivity to Hinjewadi IT park and Mumbai-Pune Expressway. Features include contemporary design, spacious rooms, and modern amenities. Building amenities include gym, swimming pool, and children\'s play area.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Children\'s Play Area"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2021,
                    'floor': '11th Floor (Total 15 Floors)',
                    'image_keywords': 'apartment,modern,developing'
                }
            ]
        },
        # Arjun Reddy (Hyderabad) - 8 properties
        {
            'seller_email': 'arjun.reddy@email.com',
            'properties': [
                {
                    'title': 'Independent House in Jubilee Hills',
                    'city': 'Hyderabad',
                    'locality': 'Jubilee Hills',
                    'address': '123 Road No. 36, Jubilee Hills, Hyderabad - 500033',
                    'property_type': 'House',
                    'bhk': 5,
                    'bath': 4,
                    'area_sqft': 4200,
                    'price': 42000000,
                    'status': 'Available',
                    'description': 'Luxurious independent house in prestigious Jubilee Hills. This premium property offers modern architecture with traditional elements. Features include private swimming pool, landscaped garden, home theater, and servant quarters. Located close to Jubilee Hills International School and KBR National Park.',
                    'amenities': '["Parking", "Garden", "Security", "Swimming Pool", "Power Backup", "Home Theater", "Servant Quarters", "Water Storage"]',
                    'parking': '4 Cars',
                    'balcony': '0',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2019,
                    'floor': 'Ground + 2 Floors',
                    'image_keywords': 'house,luxury,independent'
                },
                {
                    'title': '3BHK Flat in Gachibowli',
                    'city': 'Hyderabad',
                    'locality': 'Gachibowli',
                    'address': '456 Financial District, Gachibowli, Hyderabad - 500032',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1650,
                    'price': 12000000,
                    'status': 'Sold',
                    'description': 'Modern 3BHK apartment in Gachibowli, Hyderabad\'s financial district. This property is perfect for IT professionals working in nearby tech companies. Features include contemporary interiors, modular kitchen, and dedicated workspace. Complex amenities include gym, swimming pool, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2021,
                    'floor': '8th Floor (Total 14 Floors)',
                    'image_keywords': 'apartment,modern,financial district'
                },
                {
                    'title': '4BHK Villa in Banjara Hills',
                    'city': 'Hyderabad',
                    'locality': 'Banjara Hills',
                    'address': '789 Road No. 12, Banjara Hills, Hyderabad - 500034',
                    'property_type': 'Villa',
                    'bhk': 4,
                    'bath': 3,
                    'area_sqft': 3500,
                    'price': 38000000,
                    'status': 'Available',
                    'description': 'Elegant 4BHK villa in upscale Banjara Hills area. This luxury property offers modern lifestyle with premium amenities. Features include private garden, swimming pool, home theater, and servant quarters. Located close to Taj Krishna Hotel and high-end shopping areas.',
                    'amenities': '["Parking", "Garden", "Security", "Swimming Pool", "Power Backup", "Home Theater", "Servant Quarters"]',
                    'parking': '3 Cars',
                    'balcony': '0',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2020,
                    'floor': 'Ground + 1 Floor',
                    'image_keywords': 'villa,luxury,upscale'
                },
                {
                    'title': '2BHK in HITEC City',
                    'city': 'Hyderabad',
                    'locality': 'HITEC City',
                    'address': '123 Cyber Towers, HITEC City, Hyderabad - 500081',
                    'property_type': 'Apartment',
                    'bhk': 2,
                    'bath': 2,
                    'area_sqft': 1050,
                    'price': 9500000,
                    'status': 'Available',
                    'description': 'Contemporary 2BHK apartment in HITEC City, Hyderabad\'s IT hub. This property is ideal for tech professionals and offers excellent connectivity to major tech companies. Features include modern kitchen, spacious living area, and premium fittings. Building amenities include gym, swimming pool, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2022,
                    'floor': '6th Floor (Total 12 Floors)',
                    'image_keywords': 'apartment,modern,it hub'
                },
                {
                    'title': '3BHK in Madhapur',
                    'city': 'Hyderabad',
                    'locality': 'Madhapur',
                    'address': '456 Madhapur Main Road, Madhapur, Hyderabad - 500081',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1550,
                    'price': 13000000,
                    'status': 'Pending',
                    'description': 'Spacious 3BHK apartment in bustling Madhapur area. This property offers excellent connectivity to IT parks and entertainment zones. Features include contemporary interiors, modular kitchen, and spacious balconies. Building amenities include gym, swimming pool, and children\'s play area.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Children\'s Play Area"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2021,
                    'floor': '9th Floor (Total 16 Floors)',
                    'image_keywords': 'apartment,spacious,bustling'
                },
                {
                    'title': 'Luxury Apartment in Golkonda',
                    'city': 'Hyderabad',
                    'locality': 'Golkonda',
                    'address': '789 Fort Road, Golkonda, Hyderabad - 500008',
                    'property_type': 'Apartment',
                    'bhk': 4,
                    'bath': 3,
                    'area_sqft': 2200,
                    'price': 25000000,
                    'status': 'Available',
                    'description': 'Premium 4BHK apartment in historic Golkonda area with modern amenities. This property offers panoramic views of the city and Golkonda Fort. Features include Italian marble flooring, designer kitchen, and home automation. Building amenities include swimming pool, gym, and landscaped gardens.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Garden", "Home Automation"]',
                    'parking': '2 Cars',
                    'balcony': '3',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2022,
                    'floor': '14th Floor (Total 20 Floors)',
                    'image_keywords': 'apartment,premium,panoramic'
                },
                {
                    'title': '2BHK in Kukatpally',
                    'city': 'Hyderabad',
                    'locality': 'Kukatpally',
                    'address': '123 KPHB Colony, Kukatpally, Hyderabad - 500072',
                    'property_type': 'Apartment',
                    'bhk': 2,
                    'bath': 2,
                    'area_sqft': 980,
                    'price': 7500000,
                    'status': 'Available',
                    'description': 'Affordable 2BHK apartment in Kukatpally, perfect for small families. This property offers good connectivity to IT hubs and educational institutions. Features include modern kitchen, spacious living area, and cross ventilation. Building amenities include security, parking, and children\'s play area.',
                    'amenities': '["Parking", "Security", "Lift", "Children\'s Play Area", "Power Backup"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Unfurnished',
                    'year_built': 2019,
                    'floor': '5th Floor (Total 10 Floors)',
                    'image_keywords': 'apartment,affordable,family'
                },
                {
                    'title': '3BHK in Secunderabad',
                    'city': 'Hyderabad',
                    'locality': 'Secunderabad',
                    'address': '456 SP Road, Secunderabad - 500003',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1450,
                    'price': 11000000,
                    'status': 'Sold',
                    'description': 'Well-located 3BHK apartment in Secunderabad with excellent railway connectivity. This property offers traditional charm with modern amenities. Features include spacious rooms, modular kitchen, and covered parking. Building amenities include gym, swimming pool, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2020,
                    'floor': '7th Floor (Total 12 Floors)',
                    'image_keywords': 'apartment,traditional,well located'
                }
            ]
        },
        # Sneha Iyer (Chennai) - 8 properties
        {
            'seller_email': 'sneha.iyer@email.com',
            'properties': [
                {
                    'title': '3BHK Apartment in Adyar',
                    'city': 'Chennai',
                    'locality': 'Adyar',
                    'address': '123 LB Road, Adyar, Chennai - 600020',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1550,
                    'price': 14000000,
                    'status': 'Available',
                    'description': 'Modern 3BHK apartment in prime Adyar location. This property offers excellent connectivity to IT corridor and educational institutions. Features include contemporary interiors, modular kitchen, and spacious balconies. Building amenities include gym, swimming pool, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2021,
                    'floor': '8th Floor (Total 15 Floors)',
                    'image_keywords': 'apartment,modern,prime location'
                },
                {
                    'title': 'Independent House in Besant Nagar',
                    'city': 'Chennai',
                    'locality': 'Besant Nagar',
                    'address': '456 Elliot\'s Beach Road, Besant Nagar, Chennai - 600090',
                    'property_type': 'House',
                    'bhk': 4,
                    'bath': 3,
                    'area_sqft': 3200,
                    'price': 28000000,
                    'status': 'Available',
                    'description': 'Beautiful independent house in upscale Besant Nagar, close to Elliot\'s Beach. This property offers modern living with beach proximity. Features include private garden, spacious rooms, and servant quarters. Located close to Theosophical Society and premium schools.',
                    'amenities': '["Parking", "Garden", "Security", "Power Backup", "Servant Quarters", "Water Storage"]',
                    'parking': '3 Cars',
                    'balcony': '0',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2018,
                    'floor': 'Ground + 1 Floor',
                    'image_keywords': 'house,beach,upscale'
                },
                {
                    'title': '2BHK in T Nagar',
                    'city': 'Chennai',
                    'locality': 'T Nagar',
                    'address': '789 Thyagaraya Road, T Nagar, Chennai - 600017',
                    'property_type': 'Apartment',
                    'bhk': 2,
                    'bath': 2,
                    'area_sqft': 950,
                    'price': 12000000,
                    'status': 'Sold',
                    'description': 'Premium 2BHK apartment in commercial hub T Nagar. This property offers excellent connectivity to shopping areas and railway station. Features include modern kitchen, premium fittings, and covered parking. Building amenities include gym, swimming pool, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2020,
                    'floor': '6th Floor (Total 12 Floors)',
                    'image_keywords': 'apartment,premium,commercial hub'
                },
                {
                    'title': '4BHK Villa in ECR',
                    'city': 'Chennai',
                    'locality': 'East Coast Road',
                    'address': '123 ECR, Chennai - 600115',
                    'property_type': 'Villa',
                    'bhk': 4,
                    'bath': 3,
                    'area_sqft': 3800,
                    'price': 35000000,
                    'status': 'Available',
                    'description': 'Luxurious 4BHK beachfront villa on East Coast Road. This premium property offers stunning sea views and private beach access. Features include private swimming pool, landscaped garden, home theater, and servant quarters. Located close to Mahabalipuram and resorts.',
                    'amenities': '["Parking", "Garden", "Security", "Swimming Pool", "Beach Access", "Home Theater", "Servant Quarters"]',
                    'parking': '4 Cars',
                    'balcony': '0',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2021,
                    'floor': 'Ground + 2 Floors',
                    'image_keywords': 'villa,beachfront,luxury'
                },
                {
                    'title': '3BHK in Anna Nagar',
                    'city': 'Chennai',
                    'locality': 'Anna Nagar',
                    'address': '456 3rd Avenue, Anna Nagar, Chennai - 600040',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1450,
                    'price': 13000000,
                    'status': 'Available',
                    'description': 'Well-designed 3BHK apartment in well-planned Anna Nagar. This property offers excellent connectivity to schools and shopping areas. Features include spacious rooms, modular kitchen, and covered parking. Building amenities include gym, swimming pool, and children\'s play area.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Children\'s Play Area"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2019,
                    'floor': '7th Floor (Total 14 Floors)',
                    'image_keywords': 'apartment,well planned,family'
                },
                {
                    'title': '2BHK in Velachery',
                    'city': 'Chennai',
                    'locality': 'Velachery',
                    'address': '789 Velachery Main Road, Velachery, Chennai - 600042',
                    'property_type': 'Apartment',
                    'bhk': 2,
                    'bath': 2,
                    'area_sqft': 1050,
                    'price': 9000000,
                    'status': 'Available',
                    'description': 'Modern 2BHK apartment in developing Velachery area. This property offers excellent connectivity to IT corridor and airport. Features include contemporary interiors, modular kitchen, and spacious balconies. Building amenities include gym, swimming pool, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2021,
                    'floor': '5th Floor (Total 12 Floors)',
                    'image_keywords': 'apartment,modern,developing'
                },
                {
                    'title': '3BHK in Mylapore',
                    'city': 'Chennai',
                    'locality': 'Mylapore',
                    'address': '123 R K Mutt Road, Mylapore, Chennai - 600004',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1650,
                    'price': 16000000,
                    'status': 'Pending',
                    'description': 'Premium 3BHK apartment in cultural hub Mylapore. This property offers traditional charm with modern amenities. Features include spacious rooms, designer kitchen, and covered parking. Located close to Kapaleeshwarar Temple and cultural centers.',
                    'amenities': '["Parking", "Gym", "Security", "Lift", "Power Backup", "Club House"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2022,
                    'floor': '9th Floor (Total 16 Floors)',
                    'image_keywords': 'apartment,premium,cultural'
                },
                {
                    'title': '1BHK in Nungambakkam',
                    'city': 'Chennai',
                    'locality': 'Nungambakkam',
                    'address': '456 Nungambakkam High Road, Chennai - 600034',
                    'property_type': 'Apartment',
                    'bhk': 1,
                    'bath': 1,
                    'area_sqft': 650,
                    'price': 7000000,
                    'status': 'Available',
                    'description': 'Compact 1BHK apartment in prime Nungambakkam location. This property is perfect for singles and young professionals. Features include efficient space planning, modern kitchenette, and covered parking. Building amenities include security and lift.',
                    'amenities': '["Parking", "Security", "Lift", "Power Backup"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Unfurnished',
                    'year_built': 2020,
                    'floor': '4th Floor (Total 8 Floors)',
                    'image_keywords': 'apartment,compact,prime'
                }
            ]
        },
        # Vikram Singh (Delhi) - 8 properties
        {
            'seller_email': 'vikram.singh@email.com',
            'properties': [
                {
                    'title': '4BHK Farm House in Chhatarpur',
                    'city': 'Delhi',
                    'locality': 'Chhatarpur',
                    'address': '123 Chhatarpur Enclave, Delhi - 110074',
                    'property_type': 'House',
                    'bhk': 4,
                    'bath': 3,
                    'area_sqft': 4500,
                    'price': 150000000,
                    'status': 'Available',
                    'description': 'Luxurious 4BHK farm house in upscale Chhatarpur area. This premium property offers modern luxury with farm house charm. Features include private swimming pool, landscaped garden, home theater, and servant quarters. Located close to Qutub Minar and premium farm houses.',
                    'amenities': '["Parking", "Garden", "Security", "Swimming Pool", "Power Backup", "Home Theater", "Servant Quarters", "Water Storage"]',
                    'parking': '5 Cars',
                    'balcony': '0',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2019,
                    'floor': 'Ground + 1 Floor',
                    'image_keywords': 'farm house,luxury,upscale'
                },
                {
                    'title': '3BHK in South Extension',
                    'city': 'Delhi',
                    'locality': 'South Extension',
                    'address': '456 South Extension Part 1, Delhi - 110049',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1750,
                    'price': 25000000,
                    'status': 'Sold',
                    'description': 'Premium 3BHK apartment in elite South Extension area. This property offers excellent connectivity to metro and shopping areas. Features include Italian marble flooring, designer kitchen, and premium fittings. Building amenities include gym, swimming pool, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2020,
                    'floor': '8th Floor (Total 12 Floors)',
                    'image_keywords': 'apartment,premium,elite'
                },
                {
                    'title': '2BHK in Lajpat Nagar',
                    'city': 'Delhi',
                    'locality': 'Lajpat Nagar',
                    'address': '789 Lajpat Nagar Central Market, Delhi - 110024',
                    'property_type': 'Apartment',
                    'bhk': 2,
                    'bath': 2,
                    'area_sqft': 1100,
                    'price': 12000000,
                    'status': 'Available',
                    'description': 'Well-located 2BHK apartment in bustling Lajpat Nagar area. This property offers excellent connectivity to metro and shopping areas. Features include spacious rooms, modular kitchen, and covered parking. Building amenities include gym, swimming pool, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Lift", "Power Backup", "Club House"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2019,
                    'floor': '4th Floor (Total 8 Floors)',
                    'image_keywords': 'apartment,well located,bustling'
                },
                {
                    'title': '3BHK in Greater Kailash',
                    'city': 'Delhi',
                    'locality': 'Greater Kailash',
                    'address': '123 Greater Kailash Part 1, Delhi - 110048',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1850,
                    'price': 28000000,
                    'status': 'Available',
                    'description': 'Luxurious 3BHK apartment in prestigious Greater Kailash area. This premium property offers modern lifestyle with excellent connectivity. Features include premium marble flooring, designer kitchen, and home automation. Building amenities include swimming pool, gym, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Home Automation", "Club House"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Fully-Furnished',
                    'year_built': 2021,
                    'floor': '10th Floor (Total 15 Floors)',
                    'image_keywords': 'apartment,luxurious,prestigious'
                },
                {
                    'title': '4BHK in Vasant Kunj',
                    'city': 'Delhi',
                    'locality': 'Vasant Kunj',
                    'address': '456 Vasant Kunj Enclave, Delhi - 110070',
                    'property_type': 'Apartment',
                    'bhk': 4,
                    'bath': 3,
                    'area_sqft': 2200,
                    'price': 32000000,
                    'status': 'Pending',
                    'description': 'Spacious 4BHK apartment in upscale Vasant Kunj area. This property offers excellent connectivity to airport and diplomatic area. Features include contemporary interiors, modular kitchen, and spacious balconies. Building amenities include gym, swimming pool, and children\'s play area.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Children\'s Play Area", "Club House"]',
                    'parking': '2 Cars',
                    'balcony': '3',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2022,
                    'floor': '12th Floor (Total 18 Floors)',
                    'image_keywords': 'apartment,spacious,upscale'
                },
                {
                    'title': '2BHK in Rohini',
                    'city': 'Delhi',
                    'locality': 'Rohini',
                    'address': '789 Rohini Sector 15, Delhi - 110085',
                    'property_type': 'Apartment',
                    'bhk': 2,
                    'bath': 2,
                    'area_sqft': 950,
                    'price': 8500000,
                    'status': 'Available',
                    'description': 'Affordable 2BHK apartment in well-planned Rohini area. This property offers excellent connectivity to metro and educational institutions. Features include modern kitchen, spacious living area, and cross ventilation. Building amenities include security, parking, and children\'s play area.',
                    'amenities': '["Parking", "Security", "Lift", "Children\'s Play Area", "Power Backup"]',
                    'parking': '1 Car',
                    'balcony': '1',
                    'furnishing': 'Unfurnished',
                    'year_built': 2018,
                    'floor': '6th Floor (Total 10 Floors)',
                    'image_keywords': 'apartment,affordable,well planned'
                },
                {
                    'title': '3BHK in Dwarka',
                    'city': 'Delhi',
                    'locality': 'Dwarka',
                    'address': '123 Dwarka Sector 21, Delhi - 110075',
                    'property_type': 'Apartment',
                    'bhk': 3,
                    'bath': 2,
                    'area_sqft': 1550,
                    'price': 14000000,
                    'status': 'Available',
                    'description': 'Modern 3BHK apartment in well-planned Dwarka area. This property offers excellent connectivity to airport and metro. Features include contemporary interiors, modular kitchen, and covered parking. Building amenities include gym, swimming pool, and 24/7 security.',
                    'amenities': '["Parking", "Gym", "Security", "Swimming Pool", "Lift", "Power Backup", "Club House"]',
                    'parking': '2 Cars',
                    'balcony': '2',
                    'furnishing': 'Semi-Furnished',
                    'year_built': 2021,
                    'floor': '8th Floor (Total 14 Floors)',
                    'image_keywords': 'apartment,modern,well planned'
                },
                {
                    'title': '1BHK in Paharganj',
                    'city': 'Delhi',
                    'locality': 'Paharganj',
                    'address': '456 Paharganj Main Bazaar, Delhi - 110055',
                    'property_type': 'Apartment',
                    'bhk': 1,
                    'bath': 1,
                    'area_sqft': 550,
                    'price': 6000000,
                    'status': 'Sold',
                    'description': 'Compact 1BHK apartment in bustling Paharganj area. This property is perfect for singles and offers excellent connectivity to railway station. Features include efficient space planning, basic kitchen setup, and common parking. Building amenities include security and water supply.',
                    'amenities': '["Security", "Water Supply", "Common Parking"]',
                    'parking': '0',
                    'balcony': '1',
                    'furnishing': 'Unfurnished',
                    'year_built': 2017,
                    'floor': '3rd Floor (Total 5 Floors)',
                    'image_keywords': 'apartment,compact,bustling'
                }
            ]
        }
    ]
    
    created_properties = []
    
    for seller_data in properties_data:
        seller = next(u for u in users if u.email == seller_data['seller_email'])
        
        for prop_data in seller_data['properties']:
            property = Property(
                title=prop_data['title'],
                description=prop_data['description'],
                country='India',
                state=get_state_for_city(prop_data['city']),
                city=prop_data['city'],
                locality=prop_data['locality'],
                full_address=prop_data['address'],
                latitude=random.uniform(12.0, 28.0),
                longitude=random.uniform(70.0, 88.0),
                property_type=prop_data['property_type'],
                bhk=prop_data['bhk'],
                bath=prop_data['bath'],
                area_sqft=prop_data['area_sqft'],
                price=prop_data['price'],
                price_per_sqft=round(prop_data['price'] / prop_data['area_sqft'], 2),
                year_built=prop_data['year_built'],
                floor=prop_data['floor'],
                furnishing=prop_data['furnishing'],
                parking=prop_data['parking'],
                balcony=prop_data['balcony'],
                amenities=prop_data['amenities'],
                status=prop_data['status'],
                listed_by_user_id=seller.id
            )
            db.session.add(property)
            created_properties.append(property)
    
    db.session.commit()
    print(f"Created {len(created_properties)} properties")
    return created_properties

def get_state_for_city(city):
    """Get state for Indian cities"""
    city_state_map = {
        'Mumbai': 'Maharashtra',
        'Pune': 'Maharashtra',
        'Bangalore': 'Karnataka',
        'Hyderabad': 'Telangana',
        'Chennai': 'Tamil Nadu',
        'Delhi': 'Delhi',
        'Gurgaon': 'Haryana',
        'Noida': 'Uttar Pradesh',
        'Sangli': 'Maharashtra',
        'Kolhapur': 'Maharashtra',
        'Belgaum': 'Karnataka'
    }
    return city_state_map.get(city, 'Unknown')

def create_property_images(properties):
    """Create realistic property images"""
    print("Creating property images...")
    
    created_images = []
    for property in properties:
        # Create 3-5 images per property
        num_images = random.randint(3, 5)
        
        for i in range(num_images):
            # Generate unique image URL based on property keywords
            keywords = getattr(property, 'image_keywords', 'property,modern')
            image_url = f"https://source.unsplash.com/800x600/?{keywords.replace(' ', ',')},{i}"
            
            # First image is main image
            is_main = (i == 0)
            
            image = PropertyImage(
                property_id=property.id,
                image_path=image_url,
                is_main=is_main
            )
            db.session.add(image)
            created_images.append(image)
    
    db.session.commit()
    print(f"Created {len(created_images)} property images")
    return created_images

def create_inquiries(users, properties):
    """Create realistic inquiries connecting buyers to properties"""
    print("Creating inquiries...")
    
    buyers = [u for u in users if u.role == 'Buyer']
    sellers = [u for u in users if u.role == 'Seller']
    
    inquiries_data = [
        {
            'buyer_email': 'karan.patel@email.com',
            'property_titles': [
                'Sea View 3BHK Apartment in Bandra',
                'Modern 2BHK Flat in Hinjewadi',
                '3BHK Apartment in Adyar',
                '4BHK Farm House in Chhatarpur'
            ],
            'messages': [
                'Interested in this sea view apartment. Please share more details about the amenities and nearby facilities.',
                'Looking for a modern flat in Hinjewadi for my family. Is the property ready for immediate possession?',
                'This Adyar apartment looks perfect for my needs. Can we schedule a site visit this weekend?',
                'The farm house looks amazing. What is the maintenance cost and are there any additional charges?'
            ]
        },
        {
            'buyer_email': 'neha.kapoor@email.com',
            'property_titles': [
                'Spacious 4BHK in Juhu',
                '3BHK in Kalyani Nagar',
                'Independent House in Jubilee Hills',
                '3BHK in South Extension'
            ],
            'messages': [
                'I love the Juhu apartment. What is the exact carpet area and is there any society maintenance?',
                'The Kalyani Nagar property looks great. Is it available for immediate possession?',
                'Interested in the Jubilee Hills house. Can you provide more details about the neighborhood?',
                'The South Extension apartment seems perfect. What are the parking arrangements?'
            ]
        },
        {
            'buyer_email': 'rohit.verma@email.com',
            'property_titles': [
                'Penthouse in Worli',
                'Independent House in Koregaon Park',
                '4BHK Villa in Banjara Hills',
                '4BHK in Greater Kailash'
            ],
            'messages': [
                'The Worli penthouse looks luxurious. What are the additional charges over the basic price?',
                'Koregaon Park house is exactly what I\'m looking for. Is the price negotiable?',
                'Banjara Hills villa seems perfect. Can you share more photos of the interiors?',
                'Greater Kailash apartment is impressive. What is the age of the building?'
            ]
        },
        {
            'buyer_email': 'ananya.das@email.com',
            'property_titles': [
                'Commercial Office Space in BKC',
                '3BHK in Magarpatta City',
                '2BHK in HITEC City',
                '2BHK in Lajpat Nagar'
            ],
            'messages': [
                'Looking for office space in BKC. What are the lease terms and conditions?',
                'Magarpatta City property looks good for my family. Is it close to schools and hospitals?',
                'HITEC City apartment is perfect for my IT job. What are the society maintenance charges?',
                'Lajpat Nagar property seems affordable. Is there any loan facility available?'
            ]
        },
        {
            'buyer_email': 'aditya.joshi@email.com',
            'property_titles': [
                'Studio Apartment in Marine Lines',
                '1BHK in Kothrud',
                '2BHK in Velachery',
                '1BHK in Paharganj'
            ],
            'messages': [
                'The Marine Lines studio looks perfect for a bachelor. What are the society rules?',
                'Kothrud 1BHK seems ideal. Is it close to public transport?',
                'Velachery apartment looks good. What are the water supply arrangements?',
                'Paharganj property is budget-friendly. Are there any hidden costs?'
            ]
        }
    ]
    
    created_inquiries = []
    statuses = ['Pending', 'Responded', 'Closed']
    
    for inquiry_data in inquiries_data:
        buyer = next(u for u in buyers if u.email == inquiry_data['buyer_email'])
        
        for i, property_title in enumerate(inquiry_data['property_titles']):
            property = next((p for p in properties if p.title == property_title), None)
            if property:
                # Get the seller/owner of the property
                owner = next(u for u in users if u.id == property.listed_by_user_id)
                
                inquiry = Inquiry(
                    property_id=property.id,
                    user_id=buyer.id,
                    owner_id=owner.id,
                    name=buyer.name,
                    email=buyer.email,
                    phone=buyer.phone,
                    message=inquiry_data['messages'][i],
                    status=random.choice(statuses),
                    created_at=datetime.now() - timedelta(days=random.randint(1, 30))
                )
                db.session.add(inquiry)
                created_inquiries.append(inquiry)
    
    db.session.commit()
    print(f"Created {len(created_inquiries)} inquiries")
    return created_inquiries

def create_favorites(users, properties):
    """Create favorites for buyers"""
    print("Creating favorites...")
    
    buyers = [u for u in users if u.role == 'Buyer']
    
    # Each buyer adds 3-5 properties to favorites
    for buyer in buyers:
        # Select random properties (avoid duplicates)
        available_properties = [p for p in properties if p.status == 'Available']
        num_favorites = random.randint(3, min(5, len(available_properties)))
        
        selected_properties = random.sample(available_properties, num_favorites)
        
        for property in selected_properties:
            # Check if already favorited
            existing = db.session.query(Favorite).filter_by(
                user_id=buyer.id,
                property_id=property.id
            ).first()
            
            if not existing:
                favorite = Favorite(
                    user_id=buyer.id,
                    property_id=property.id
                )
                db.session.add(favorite)
    
    db.session.commit()
    print("Created favorites")

def create_feedback(users):
    """Create realistic feedback entries"""
    print("Creating feedback...")
    
    feedback_data = [
        {
            'name': 'Karan Patel',
            'email': 'karan.patel@email.com',
            'rating': 5,
            'message': 'Great platform with excellent property listings. Found my dream home within a week!'
        },
        {
            'name': 'Neha Kapoor',
            'email': 'neha.kapoor@email.com',
            'rating': 4,
            'message': 'User-friendly interface and good customer support. The virtual tours are very helpful.'
        },
        {
            'name': 'Rohit Verma',
            'email': 'rohit.verma@email.com',
            'rating': 5,
            'message': 'Smooth experience from property search to purchase. The analytics insights helped me make the right decision.'
        },
        {
            'name': 'Ananya Das',
            'email': 'ananya.das@email.com',
            'rating': 4,
            'message': 'Good variety of properties and transparent pricing. The loan assistance feature is very useful.'
        },
        {
            'name': 'Aditya Joshi',
            'email': 'aditya.joshi@email.com',
            'rating': 5,
            'message': 'Excellent platform! The AI recommendations were spot on and saved me a lot of time.'
        },
        {
            'name': 'Priya Mehta',
            'email': 'priya.mehta@email.com',
            'rating': 5,
            'message': 'As a seller, I found the platform very effective. My property was sold within 2 weeks of listing.'
        },
        {
            'name': 'Amit Verma',
            'email': 'amit.verma@email.com',
            'rating': 4,
            'message': 'Great platform for agents. The lead management system is very efficient and helps track clients effectively.'
        },
        {
            'name': 'Rajesh Sharma',
            'email': 'rajesh.sharma@email.com',
            'rating': 5,
            'message': 'Outstanding service! The platform helped me connect with genuine buyers and close deals quickly.'
        },
        {
            'name': 'Sneha Iyer',
            'email': 'sneha.iyer@email.com',
            'rating': 4,
            'message': 'Good visibility for my properties. The dashboard analytics help me understand market trends better.'
        },
        {
            'name': 'Arjun Reddy',
            'email': 'arjun.reddy@email.com',
            'rating': 5,
            'message': 'Excellent platform with modern features. The mobile app is very convenient for managing listings on the go.'
        }
    ]
    
    created_feedback = []
    for feedback_info in feedback_data:
        feedback = Feedback(
            name=feedback_info['name'],
            email=feedback_info['email'],
            rating=feedback_info['rating'],
            message=feedback_info['message'],
            created_at=datetime.now() - timedelta(days=random.randint(1, 60))
        )
        db.session.add(feedback)
        created_feedback.append(feedback)
    
    db.session.commit()
    print(f"Created {len(created_feedback)} feedback entries")
    return created_feedback

def create_blog_posts():
    """Create realistic blog posts"""
    print("Creating blog posts...")
    
    blog_posts_data = [
        {
            'title': 'Top 10 Areas to Invest in Mumbai in 2025',
            'slug': 'top-10-areas-invest-mumbai-2025',
            'excerpt': 'Discover the most promising real estate investment opportunities in Mumbai for 2025.',
            'content': 'Mumbai continues to be India\'s premier real estate investment destination. In 2025, areas like Bandra-Kurla Complex, Worli, and Andheri are showing tremendous growth potential. The city\'s infrastructure development, metro connectivity, and commercial hub status make it an attractive investment destination. This comprehensive guide analyzes the top 10 areas based on ROI potential, infrastructure development, and future growth prospects. We\'ve considered factors like price appreciation rates, rental yields, and upcoming infrastructure projects to bring you the most accurate investment recommendations.',
            'category': 'Investment',
            'tags': 'mumbai, investment, real estate, 2025',
            'author_name': 'Admin User',
            'status': 'published'
        },
        {
            'title': 'Apartment vs Villa: What Should You Choose?',
            'slug': 'apartment-vs-villa-what-choose',
            'excerpt': 'A comprehensive comparison to help you decide between an apartment and a villa.',
            'content': 'Choosing between an apartment and a villa is one of the biggest decisions homebuyers face. Apartments offer community living, security, and shared amenities, while villas provide privacy, space, and independence. This detailed comparison covers aspects like maintenance costs, security arrangements, lifestyle preferences, and long-term value appreciation. We\'ve analyzed factors such as maintenance responsibilities, security arrangements, community benefits, privacy concerns, and investment potential to help you make an informed decision based on your lifestyle and financial goals.',
            'category': 'Buying Guide',
            'tags': 'apartment, villa, comparison, home buying',
            'author_name': 'Admin User',
            'status': 'published'
        },
        {
            'title': 'Real Estate Trends in India 2025',
            'slug': 'real-estate-trends-india-2025',
            'excerpt': 'Explore the latest trends shaping the Indian real estate market in 2025.',
            'content': 'The Indian real estate market is witnessing significant transformation in 2025. Key trends include the rise of sustainable buildings, smart homes, and integrated townships. Tier-2 and Tier-3 cities are emerging as new investment hotspots, while traditional markets continue to show steady growth. Digital transformation is revolutionizing property buying with virtual tours, AI-powered recommendations, and blockchain-based transactions. This comprehensive analysis covers market trends, technological advancements, policy changes, and consumer preferences that are defining the future of Indian real estate.',
            'category': 'Market Trends',
            'tags': 'real estate, trends, india, 2025, market analysis',
            'author_name': 'Admin User',
            'status': 'published'
        },
        {
            'title': 'How AI is Changing Property Buying',
            'slug': 'ai-changing-property-buying',
            'excerpt': 'Discover how artificial intelligence is revolutionizing the real estate industry.',
            'content': 'Artificial Intelligence is transforming every aspect of property buying, from property search to price prediction. AI-powered platforms now offer personalized property recommendations, virtual property tours, automated valuation models, and predictive market analysis. Machine learning algorithms analyze millions of data points to identify the best properties matching your preferences. This article explores how AI is making property buying more efficient, transparent, and personalized. We\'ll cover AI applications in property search, price prediction, fraud detection, and customer service, along with future developments in the field.',
            'category': 'Technology',
            'tags': 'AI, artificial intelligence, property buying, technology',
            'author_name': 'Admin User',
            'status': 'published'
        },
        {
            'title': 'First-Time Home Buyer Guide',
            'slug': 'first-time-home-buyer-guide',
            'excerpt': 'Complete guide for first-time home buyers in India.',
            'content': 'Buying your first home is a major milestone that requires careful planning and research. This comprehensive guide covers everything from budget planning and loan approval to property selection and registration. We\'ll walk you through the entire process step-by-step, including understanding hidden costs, negotiating with sellers, legal documentation, and post-purchase considerations. The guide also includes tips for choosing the right location, evaluating property value, and avoiding common mistakes that first-time buyers often make. Whether you\'re looking for an apartment or independent house, this guide will help you navigate the complex home buying process with confidence.',
            'category': 'Buying Guide',
            'tags': 'first time buyer, home buying, guide, tips',
            'author_name': 'Admin User',
            'status': 'published'
        }
    ]
    
    created_posts = []
    for post_data in blog_posts_data:
        post = BlogPost(
            title=post_data['title'],
            slug=post_data['slug'],
            excerpt=post_data['excerpt'],
            content=post_data['content'],
            category=post_data['category'],
            tags=post_data['tags'],
            author_name=post_data['author_name'],
            status=post_data['status'],
            created_at=datetime.now() - timedelta(days=random.randint(1, 30))
        )
        db.session.add(post)
        created_posts.append(post)
    
    db.session.commit()
    print(f"Created {len(created_posts)} blog posts")
    return created_posts

def create_localities():
    """Create locality data for better analytics"""
    print("Creating localities...")
    
    localities_data = [
        {
            'name': 'Bandra West',
            'city': 'Mumbai',
            'avg_price': 45000,
            'growth_rate': 8.5,
            'description': 'Premium residential area with sea views and excellent connectivity'
        },
        {
            'name': 'Hinjewadi',
            'city': 'Pune',
            'avg_price': 8500,
            'growth_rate': 12.3,
            'description': 'IT hub with modern infrastructure and excellent connectivity'
        },
        {
            'name': 'Jubilee Hills',
            'city': 'Hyderabad',
            'avg_price': 12000,
            'growth_rate': 9.8,
            'description': 'Upscale residential area with premium amenities and proximity to IT corridor'
        },
        {
            'name': 'Adyar',
            'city': 'Chennai',
            'avg_price': 9000,
            'growth_rate': 7.2,
            'description': 'Well-established residential area with good educational institutions'
        },
        {
            'name': 'South Extension',
            'city': 'Delhi',
            'avg_price': 25000,
            'growth_rate': 6.8,
            'description': 'Premium residential area with excellent metro connectivity'
        }
    ]
    
    created_localities = []
    for locality_data in localities_data:
        locality = Locality(
            name=locality_data['name'],
            city=locality_data['city'],
            avg_price=locality_data['avg_price'],
            growth_rate=locality_data['growth_rate'],
            description=locality_data['description']
        )
        db.session.add(locality)
        created_localities.append(locality)
    
    db.session.commit()
    print(f"Created {len(created_localities)} localities")
    return created_localities

def main():
    """Main function to seed the database"""
    print("Starting UrbanEstate AI database seeding...")
    
    app = create_app()
    
    with app.app_context():
        # Clear existing data (optional - comment out if you want to preserve data)
        print("Clearing existing data...")
        db.drop_all()
        db.create_all()
        
        # Create data in order
        users = create_users()
        properties = create_properties(users)
        property_images = create_property_images(properties)
        inquiries = create_inquiries(users, properties)
        create_favorites(users, properties)
        feedback = create_feedback(users)
        blog_posts = create_blog_posts()
        localities = create_localities()
        
        # Create additional seed data
        additional_inquiries = create_additional_inquiries(users, properties)
        additional_contacts = create_additional_contacts(users)
        lead_inquiries, lead_messages = create_lead_inquiries_and_messages(users, properties)
        additional_insights = create_additional_locality_insights()
        additional_blog_posts = create_additional_blog_posts()
        
        print("\n" + "="*50)
        print("DATABASE SEEDING COMPLETED SUCCESSFULLY!")
        print("="*50)
        print(f"Users: {len(users)}")
        print(f"Properties: {len(properties)}")
        print(f"Property Images: {len(property_images)}")
        print(f"Inquiries: {len(inquiries)}")
        print(f"Additional Inquiries: {len(additional_inquiries)}")
        print(f"Additional Contacts: {len(additional_contacts)}")
        print(f"Lead Inquiries: {len(lead_inquiries)}")
        print(f"Lead Messages: {len(lead_messages)}")
        print(f"Feedback: {len(feedback)}")
        print(f"Blog Posts: {len(blog_posts)}")
        print(f"Additional Blog Posts: {len(additional_blog_posts)}")
        print(f"Localities: {len(localities)}")
        print(f"Additional Insights: {len(additional_insights)}")
        print("="*50)
        print("Platform is now LIVE with realistic data!")
        print("Login credentials:")
        print("Admin: admin@urbanestate.ai / admin123")
        print("Seller: rajesh.sharma@email.com / seller123")
        print("Buyer: karan.patel@email.com / buyer123")
        print("Agent: amit.verma@email.com / agent123")

def create_additional_inquiries(users, properties):
    """Create additional realistic inquiries"""
    print("Creating additional inquiries...")
    
    inquiries_data = [
        {
            'user_email': 'karan.patel@email.com',
            'property_id': properties[0].id,
            'message': 'Hi, I am interested in the Sea View 3BHK Apartment in Bandra. Can you please provide more details about the parking availability and society maintenance charges? Also, is the property negotiable? I am looking for immediate possession.',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=2)
        },
        {
            'user_email': 'neha.kapoor@email.com',
            'property_id': properties[1].id,
            'message': 'Hello, I would like to schedule a site visit for the Modern 2BHK in Andheri East. I am available this weekend. Please let me know if Saturday 3 PM works for you. Also, what is the expected rental yield if I invest in this property?',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'user_email': 'rohit.verma@email.com',
            'property_id': properties[2].id,
            'message': 'I am looking for a 4BHK in Juhu for my family. Your property looks interesting. Can you share details about nearby schools and hospitals? Also, what are the payment terms and is there any discount for upfront payment?',
            'status': 'Responded',
            'created_at': datetime.now() - timedelta(days=5)
        },
        {
            'user_email': 'ananya.das@email.com',
            'property_id': properties[3].id,
            'message': 'Is the penthouse in Worli still available? I am looking for a luxury property with good views. What amenities are included in the maintenance charges? Also, is there any transfer fee or society charges?',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=1)
        },
        {
            'user_email': 'aditya.joshi@email.com',
            'property_id': properties[4].id,
            'message': 'I am interested in the commercial office space in BKC. Can you provide details about the floor plan and current commercial activity in the building? Also, what is the lock-in period and escalation clause?',
            'status': 'Closed',
            'created_at': datetime.now() - timedelta(days=7)
        },
        {
            'user_email': 'karan.patel@email.com',
            'property_id': properties[5].id,
            'message': 'The studio apartment in Marine Lines looks perfect for my investment portfolio. What is the current rental income and occupancy rate? Also, are there any restrictions on renting to corporates?',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=4)
        },
        {
            'user_email': 'neha.kapoor@email.com',
            'property_id': properties[6].id,
            'message': 'I want to buy the 3BHK in Powai for end-use. Is the society pet-friendly? What are the water and power backup facilities? Also, what is the expected possession date?',
            'status': 'Responded',
            'created_at': datetime.now() - timedelta(days=6)
        },
        {
            'user_email': 'rohit.verma@email.com',
            'property_id': properties[7].id,
            'message': 'The 2BHK in Ghatkopar seems affordable. Can you provide details about the loan eligibility and EMI calculations? Also, is there any redevelopment potential in the area?',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=2)
        },
        {
            'user_email': 'ananya.das@email.com',
            'property_id': properties[8].id,
            'message': 'Is the luxury villa in Malabar Hill still available? I need a property with home theater and wine cellar. Can you arrange a private viewing this week?',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=1)
        },
        {
            'user_email': 'aditya.joshi@email.com',
            'property_id': properties[9].id,
            'message': 'The 1RK in Dadar might be good for rental investment. What is the current rental yield and tenant profile? Also, are there any society restrictions?',
            'status': 'Closed',
            'created_at': datetime.now() - timedelta(days=8)
        },
        {
            'user_email': 'karan.patel@email.com',
            'property_id': properties[10].id,
            'message': 'The 2BHK in Hinjewadi looks perfect for IT professionals. Is there a corporate discount available? What are the amenities included in the maintenance charges?',
            'status': 'Responded',
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'user_email': 'neha.kapoor@email.com',
            'property_id': properties[11].id,
            'message': 'I want to sell my current property and buy the 3BHK in Kalyani Nagar. Can you assist with the exchange? What are the tax implications?',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=5)
        },
        {
            'user_email': 'rohit.verma@email.com',
            'property_id': properties[12].id,
            'message': 'The independent house in Koregaon Park looks interesting. Is it suitable for senior citizens? What are the security arrangements and medical facilities nearby?',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=2)
        },
        {
            'user_email': 'ananya.das@email.com',
            'property_id': properties[13].id,
            'message': 'The 1BHK in Kothrud seems budget-friendly. Can you provide details about the loan process and documentation required? Also, is there any negotiation scope?',
            'status': 'Responded',
            'created_at': datetime.now() - timedelta(days=7)
        },
        {
            'user_email': 'aditya.joshi@email.com',
            'property_id': properties[14].id,
            'message': 'The 4BHK in Magarpatta City looks perfect for my family. What are the educational facilities and healthcare services available in the township?',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=4)
        },
        {
            'user_email': 'karan.patel@email.com',
            'property_id': properties[15].id,
            'message': 'I am interested in the 3BHK in Baner. Can you provide details about the upcoming infrastructure projects in the area? Also, what is the expected appreciation?',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'user_email': 'neha.kapoor@email.com',
            'property_id': properties[16].id,
            'message': 'The 2BHK in Viman Nagar is close to the airport. Is it suitable for pilots and airline staff? What are the rental prospects?',
            'status': 'Closed',
            'created_at': datetime.now() - timedelta(days=9)
        },
        {
            'user_email': 'rohit.verma@email.com',
            'property_id': properties[17].id,
            'message': 'The penthouse in Aundh looks luxurious. Can you provide details about the private terrace and customization options? Also, what are the society rules?',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=1)
        },
        {
            'user_email': 'ananya.das@email.com',
            'property_id': properties[18].id,
            'message': 'I want to invest in the 3BHK in Wakad. What is the expected rental yield and capital appreciation? Also, are there any IT companies nearby?',
            'status': 'Responded',
            'created_at': datetime.now() - timedelta(days=6)
        },
        {
            'user_email': 'aditya.joshi@email.com',
            'property_id': properties[19].id,
            'message': 'The independent house in Jubilee Hills looks perfect. Can you arrange a site visit with my family? Also, what are the registration charges?',
            'status': 'Pending',
            'created_at': datetime.now() - timedelta(days=2)
        }
    ]
    
    created_inquiries = []
    for inquiry_data in inquiries_data:
        user = User.query.filter_by(email=inquiry_data['user_email']).first()
        if user:
            inquiry = Inquiry(
                user_id=user.id,
                property_id=inquiry_data['property_id'],
                message=inquiry_data['message'],
                status=inquiry_data['status'],
                created_at=inquiry_data['created_at']
            )
            db.session.add(inquiry)
            created_inquiries.append(inquiry)
    
    db.session.commit()
    print(f"Created {len(created_inquiries)} additional inquiries")
    return created_inquiries

def create_additional_contacts(users):
    """Create additional realistic contacts"""
    print("Creating additional contacts...")
    
    contacts_data = [
        {
            'name': 'Amitabh Singh',
            'email': 'amitabh.singh@investors.com',
            'subject': 'Commercial Property Investment Inquiry',
            'message': 'I am looking to invest in commercial properties in Mumbai and Pune. Have premium office spaces and retail shops available.',
            'created_at': datetime.now() - timedelta(days=4)
        },
        {
            'name': 'Priya Nair',
            'email': 'priya.nair@realestate.com',
            'subject': 'Bulk Property Listings Request',
            'message': 'Interested in bulk property listings for NRI clients. Need properties in Bangalore, Hyderabad, and Chennai.',
            'created_at': datetime.now() - timedelta(days=2)
        },
        {
            'name': 'Rahul Sharma',
            'email': 'rahul.sharma@builder.com',
            'subject': 'Construction Partnership Proposal',
            'message': 'We are a construction company looking to partner for property listings. Have projects in Delhi NCR and Mumbai.',
            'created_at': datetime.now() - timedelta(days=6)
        },
        {
            'name': 'Kavita Reddy',
            'email': 'kavita.reddy@agency.com',
            'subject': 'API Integration Request',
            'message': 'Real estate agency interested in API integration for property syndication. Need bulk upload facility.',
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'name': 'Vikram Joshi',
            'email': 'vikram.joshi@investments.com',
            'subject': 'Residential Investment Opportunities',
            'message': 'Looking for investment opportunities in residential properties. Budget range 2-5 crore for prime locations.',
            'created_at': datetime.now() - timedelta(days=1)
        },
        {
            'name': 'Sanjay Mehta',
            'email': 'sanjay.mehta@developers.com',
            'subject': 'Premium Property Listings',
            'message': 'Leading real estate developer with projects in Tier-1 cities. Interested in premium property listings.',
            'created_at': datetime.now() - timedelta(days=5)
        },
        {
            'name': 'Anita Desai',
            'email': 'anita.desai@architects.com',
            'subject': 'Luxury Property Collaboration',
            'message': 'Architecture firm looking for luxury property collaborations. Specialize in modern sustainable designs.',
            'created_at': datetime.now() - timedelta(days=7)
        },
        {
            'name': 'Rajiv Malhotra',
            'email': 'rajiv.malhotra@finance.com',
            'subject': 'Home Loan Partnership',
            'message': 'Financial services company offering home loans and property financing. Need partnership opportunities.',
            'created_at': datetime.now() - timedelta(days=2)
        },
        {
            'name': 'Meera Krishnan',
            'email': 'meera.krishnan@legal.com',
            'subject': 'Legal Services Partnership',
            'message': 'Real estate law firm specializing in property transactions. Looking for client referrals.',
            'created_at': datetime.now() - timedelta(days=4)
        },
        {
            'name': 'Arjun Pillai',
            'email': 'arjun.pillai@interiors.com',
            'subject': 'Interior Design Projects',
            'message': 'Interior design company working on high-end residential projects. Need property listings.',
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'name': 'Deepak Kumar',
            'email': 'deepak.kumar@consultants.com',
            'subject': 'Market Analysis Partnership',
            'message': 'Real estate consultancy providing market analysis and investment advice. Seeking data partnerships.',
            'created_at': datetime.now() - timedelta(days=8)
        },
        {
            'name': 'Pooja Shah',
            'email': 'pooja.shah@marketing.com',
            'subject': 'Property Promotion Services',
            'message': 'Digital marketing agency specializing in real estate. Looking for property promotion partnerships.',
            'created_at': datetime.now() - timedelta(days=6)
        },
        {
            'name': 'Naveen Reddy',
            'email': 'naveen.reddy@property.com',
            'subject': 'Property Management Services',
            'message': 'Property management company handling residential and commercial properties. Need new listings.',
            'created_at': datetime.now() - timedelta(days=1)
        },
        {
            'name': 'Sunita Rao',
            'email': 'sunita.rao@valuation.com',
            'subject': 'Property Valuation Services',
            'message': 'Property valuation services for banks and financial institutions. Seeking collaboration.',
            'created_at': datetime.now() - timedelta(days=5)
        },
        {
            'name': 'Manish Gupta',
            'email': 'manish.gupta@investments.com',
            'subject': 'Commercial Property Acquisition',
            'message': 'Real estate investment fund focusing on commercial properties. Looking for acquisition opportunities.',
            'created_at': datetime.now() - timedelta(days=9)
        },
        {
            'name': 'Kavita Menon',
            'email': 'kavita.menon@relocation.com',
            'subject': 'Corporate Relocation Services',
            'message': 'Corporate relocation services for multinational companies. Need property listings across India.',
            'created_at': datetime.now() - timedelta(days=7)
        },
        {
            'name': 'Rohit Verma',
            'email': 'rohit.verma@infrastructure.com',
            'subject': 'Land Parcel Development',
            'message': 'Infrastructure development company. Interested in land parcels for future projects.',
            'created_at': datetime.now() - timedelta(days=4)
        },
        {
            'name': 'Anjali Nair',
            'email': 'anjali.nair@facility.com',
            'subject': 'Facility Management Partnership',
            'message': 'Facility management company for commercial properties. Seeking new client partnerships.',
            'created_at': datetime.now() - timedelta(days=2)
        },
        {
            'name': 'Vikram Choudhary',
            'email': 'vikram.choudhary@survey.com',
            'subject': 'Land Survey Services',
            'message': 'Land survey and documentation services. Looking for property development projects.',
            'created_at': datetime.now() - timedelta(days=6)
        },
        {
            'name': 'Priyanka Patel',
            'email': 'priyanka.patel@insurance.com',
            'subject': 'Property Insurance Services',
            'message': 'Property insurance company offering comprehensive coverage. Need partnership opportunities.',
            'created_at': datetime.now() - timedelta(days=3)
        }
    ]
    
    created_contacts = []
    for contact_data in contacts_data:
        contact = Contact(
            name=contact_data['name'],
            email=contact_data['email'],
            subject=contact_data['subject'],
            message=contact_data['message'],
            created_at=contact_data['created_at']
        )
        db.session.add(contact)
        created_contacts.append(contact)
    
    db.session.commit()
    print(f"Created {len(created_contacts)} additional contacts")
    return created_contacts

def create_lead_inquiries_and_messages(users, properties):
    """Create lead inquiries and related messages"""
    print("Creating lead inquiries and messages...")
    
    lead_inquiries_data = [
        {
            'name': 'Sanjay Kumar',
            'email': 'sanjay.kumar@email.com',
            'phone': '+91 9830056789',
            'message': 'Looking for 3BHK apartment for immediate purchase. Pre-approved loan available.',
            'status': LeadStatus.NEW,
            'property_id': properties[0].id,
            'buyer_id': users[0].id,
            'created_at': datetime.now() - timedelta(days=2)
        },
        {
            'name': 'Meera Patel',
            'email': 'meera.patel@email.com',
            'phone': '+91 9830056790',
            'message': 'IT professional looking for 2BHK near Hinjewadi. Ready for immediate possession.',
            'status': LeadStatus.CONTACTED,
            'property_id': properties[1].id,
            'buyer_id': users[1].id,
            'created_at': datetime.now() - timedelta(days=4)
        },
        {
            'name': 'Ramesh Iyer',
            'email': 'ramesh.iyer@email.com',
            'phone': '+91 9830056791',
            'message': 'Looking for independent house or villa in Jubilee Hills area. Investment purpose.',
            'status': LeadStatus.REPLIED,
            'property_id': properties[2].id,
            'buyer_id': users[2].id,
            'created_at': datetime.now() - timedelta(days=6)
        },
        {
            'name': 'Anjali Sharma',
            'email': 'anjali.sharma@email.com',
            'phone': '+91 9830056792',
            'message': 'Young professional looking for 1BHK with good connectivity to Western line.',
            'status': LeadStatus.NEW,
            'property_id': properties[3].id,
            'buyer_id': users[3].id,
            'created_at': datetime.now() - timedelta(days=1)
        },
        {
            'name': 'Vikram Reddy',
            'email': 'vikram.reddy@email.com',
            'phone': '+91 9830056793',
            'message': 'Looking for luxury villa with modern amenities. Family of 5 members.',
            'status': LeadStatus.CONTACTED,
            'property_id': properties[4].id,
            'buyer_id': users[4].id,
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'name': 'Priya Nair',
            'email': 'priya.nair@email.com',
            'phone': '+91 9830056794',
            'message': 'IT couple looking for 2BHK near tech parks. Prefer ready-to-move property.',
            'status': LeadStatus.NEW,
            'property_id': properties[5].id,
            'buyer_id': users[5].id,
            'created_at': datetime.now() - timedelta(days=5)
        },
        {
            'name': 'Rahul Mehta',
            'email': 'rahul.mehta@email.com',
            'phone': '+91 9830056795',
            'message': 'Looking for 3BHK in Hiranandani area. Good schools and hospitals nearby.',
            'status': LeadStatus.REPLIED,
            'property_id': properties[6].id,
            'buyer_id': users[6].id,
            'created_at': datetime.now() - timedelta(days=7)
        },
        {
            'name': 'Sneha Desai',
            'email': 'sneha.desai@email.com',
            'phone': '+91 9830056796',
            'message': 'Looking for penthouse with terrace garden. Investment plus occasional use.',
            'status': LeadStatus.NEW,
            'property_id': properties[7].id,
            'buyer_id': users[7].id,
            'created_at': datetime.now() - timedelta(days=2)
        },
        {
            'name': 'Amit Singh',
            'email': 'amit.singh@email.com',
            'phone': '+91 9830056797',
            'message': 'Looking for commercial office space for startup. Need 2000-3000 sqft.',
            'status': LeadStatus.CONTACTED,
            'property_id': properties[8].id,
            'buyer_id': users[8].id,
            'created_at': datetime.now() - timedelta(days=4)
        },
        {
            'name': 'Kavita Krishnan',
            'email': 'kavita.krishnan@email.com',
            'phone': '+91 9830056798',
            'message': 'Student looking for 1RK near educational institutions. Budget conscious.',
            'status': LeadStatus.NEW,
            'property_id': properties[9].id,
            'buyer_id': users[9].id,
            'created_at': datetime.now() - timedelta(days=6)
        },
        {
            'name': 'Manish Gupta',
            'email': 'manish.gupta@email.com',
            'phone': '+91 9830056799',
            'message': 'Looking for 3BHK in integrated township. Need all amenities within complex.',
            'status': LeadStatus.REPLIED,
            'property_id': properties[10].id,
            'buyer_id': users[10].id,
            'created_at': datetime.now() - timedelta(days=8)
        },
        {
            'name': 'Anita Pillai',
            'email': 'anita.pillai@email.com',
            'phone': '+91 9830056800',
            'message': 'Looking for 2BHK in upscale area. Good connectivity to airport needed.',
            'status': LeadStatus.NEW,
            'property_id': properties[11].id,
            'buyer_id': users[11].id,
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'name': 'Rohit Sharma',
            'email': 'rohit.sharma@email.com',
            'phone': '+91 9830056801',
            'message': 'Looking for independent house with sea view. Entertainment professionals.',
            'status': LeadStatus.CONTACTED,
            'property_id': properties[12].id,
            'buyer_id': users[12].id,
            'created_at': datetime.now() - timedelta(days=5)
        },
        {
            'name': 'Divya Rao',
            'email': 'divya.rao@email.com',
            'phone': '+91 9830056802',
            'message': 'Young couple looking for 1BHK. Good connectivity to IT parks preferred.',
            'status': LeadStatus.NEW,
            'property_id': properties[13].id,
            'buyer_id': users[0].id,
            'created_at': datetime.now() - timedelta(days=1)
        },
        {
            'name': 'Arjun Kumar',
            'email': 'arjun.kumar@email.com',
            'phone': '+91 9830056803',
            'message': 'Looking for 3BHK villa with garden area. Family with elderly parents.',
            'status': LeadStatus.REPLIED,
            'property_id': properties[14].id,
            'buyer_id': users[1].id,
            'created_at': datetime.now() - timedelta(days=7)
        },
        {
            'name': 'Meera Iyer',
            'email': 'meera.iyer@email.com',
            'phone': '+91 9830056804',
            'message': 'Looking for retail space for restaurant chain. High footfall area preferred.',
            'status': LeadStatus.NEW,
            'property_id': properties[15].id,
            'buyer_id': users[2].id,
            'created_at': datetime.now() - timedelta(days=4)
        },
        {
            'name': 'Sanjay Desai',
            'email': 'sanjay.desai@email.com',
            'phone': '+91 9830056805',
            'message': 'Looking for 2BHK near airport. Frequent traveler needs good connectivity.',
            'status': LeadStatus.CONTACTED,
            'property_id': properties[16].id,
            'buyer_id': users[3].id,
            'created_at': datetime.now() - timedelta(days=6)
        },
        {
            'name': 'Priya Verma',
            'email': 'priya.verma@email.com',
            'phone': '+91 9830056806',
            'message': 'Looking for luxury penthouse with city views. High-net-worth individual.',
            'status': LeadStatus.NEW,
            'property_id': properties[17].id,
            'buyer_id': users[4].id,
            'created_at': datetime.now() - timedelta(days=2)
        },
        {
            'name': 'Amit Patel',
            'email': 'amit.patel@email.com',
            'phone': '+91 9830056807',
            'message': 'Looking for 3BHK with good schools nearby. Family with school-going children.',
            'status': LeadStatus.REPLIED,
            'property_id': properties[18].id,
            'buyer_id': users[5].id,
            'created_at': datetime.now() - timedelta(days=9)
        },
        {
            'name': 'Kavita Singh',
            'email': 'kavita.singh@email.com',
            'phone': '+91 9830056808',
            'message': 'Looking for affordable 1BHK for investment. Good rental yield expected.',
            'status': LeadStatus.NEW,
            'property_id': properties[19].id,
            'buyer_id': users[6].id,
            'created_at': datetime.now() - timedelta(days=5)
        }
    ]
    
    created_leads = []
    for lead_data in lead_inquiries_data:
        lead = LeadInquiry(
            name=lead_data['name'],
            email=lead_data['email'],
            phone=lead_data['phone'],
            message=lead_data['message'],
            status=lead_data['status'],
            property_id=lead_data['property_id'],
            buyer_id=lead_data['buyer_id'],
            created_at=lead_data['created_at']
        )
        db.session.add(lead)
        created_leads.append(lead)
    
    db.session.commit()
    
    # Create messages for each lead
    lead_messages_data = [
        {
            'lead_id': created_leads[0].id,
            'sender': 'Agent',
            'message': 'Hi Sanjay, I have some excellent 3BHK options in Andheri and Bandra within your budget. Would you like to schedule a visit this weekend?',
            'created_at': datetime.now() - timedelta(days=1)
        },
        {
            'lead_id': created_leads[0].id,
            'sender': 'Client',
            'message': 'Yes, Saturday would be perfect. Can you share the property details and exact locations?',
            'created_at': datetime.now() - timedelta(hours=20)
        },
        {
            'lead_id': created_leads[1].id,
            'sender': 'Agent',
            'message': 'Hello Meera, I have 2BHK options in Hinjewadi and Wakad. All properties are ready for possession. Can we discuss your specific requirements?',
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'lead_id': created_leads[2].id,
            'sender': 'Agent',
            'message': 'Mr. Iyer, we have premium villas available in Jubilee Hills. Would you be interested in properties with good rental yield potential?',
            'created_at': datetime.now() - timedelta(days=5)
        },
        {
            'lead_id': created_leads[3].id,
            'sender': 'Agent',
            'message': 'Hi Anjali, I found some good 1BHK options in Goregaon and Borivali. Both have excellent Western line connectivity.',
            'created_at': datetime.now() - timedelta(hours=18)
        },
        {
            'lead_id': created_leads[4].id,
            'sender': 'Agent',
            'message': 'Vikram, I have luxury villas in Kalyani Nagar and Koregaon Park. Would you like to see the ones with private gardens?',
            'created_at': datetime.now() - timedelta(days=2)
        },
        {
            'lead_id': created_leads[5].id,
            'sender': 'Agent',
            'message': 'Priya, there are several 2BHK options near Gachibowli and HITEC City. Most are ready-to-move as you prefer.',
            'created_at': datetime.now() - timedelta(days=4)
        },
        {
            'lead_id': created_leads[6].id,
            'sender': 'Agent',
            'message': 'Rahul, I have excellent 3BHK options in Hiranandani Powai and Vikhroli. Both areas have top-rated schools.',
            'created_at': datetime.now() - timedelta(days=6)
        },
        {
            'lead_id': created_leads[7].id,
            'sender': 'Agent',
            'message': 'Sneha, I found penthouses with terrace gardens in Baner and Aundh. Both are excellent investment options.',
            'created_at': datetime.now() - timedelta(hours=22)
        },
        {
            'lead_id': created_leads[8].id,
            'sender': 'Agent',
            'message': 'Amit, I have commercial office spaces in Financial District ranging from 2000-3000 sqft. Perfect for startups.',
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'lead_id': created_leads[9].id,
            'sender': 'Agent',
            'message': 'Kavita, I found some affordable 1RK options near Dadar and Sion educational institutions.',
            'created_at': datetime.now() - timedelta(days=5)
        },
        {
            'lead_id': created_leads[10].id,
            'sender': 'Agent',
            'message': 'Manish, Magarpatta City has excellent 3BHK options with all township amenities. Should I arrange a site visit?',
            'created_at': datetime.now() - timedelta(days=7)
        },
        {
            'lead_id': created_leads[11].id,
            'sender': 'Agent',
            'message': 'Anita, I have 2BHK options in Banjara Hills with excellent airport connectivity. Premium locations.',
            'created_at': datetime.now() - timedelta(hours=16)
        },
        {
            'lead_id': created_leads[12].id,
            'sender': 'Agent',
            'message': 'Rohit, I found independent houses with sea views in Juhu and Versova. Perfect for entertainment professionals.',
            'created_at': datetime.now() - timedelta(days=4)
        },
        {
            'lead_id': created_leads[13].id,
            'sender': 'Agent',
            'message': 'Divya, I have good 1BHK options in Kothrud and Kharadi with excellent IT park connectivity.',
            'created_at': datetime.now() - timedelta(hours=20)
        },
        {
            'lead_id': created_leads[14].id,
            'sender': 'Agent',
            'message': 'Arjun, I found 3BHK villas with garden areas in Madhapur and Kondapur. Perfect for families with elderly parents.',
            'created_at': datetime.now() - timedelta(days=6)
        },
        {
            'lead_id': created_leads[15].id,
            'sender': 'Agent',
            'message': 'Meera, I have retail spaces in BKC and Lower Parel with high footfall. Ideal for restaurant chains.',
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'lead_id': created_leads[16].id,
            'sender': 'Agent',
            'message': 'Sanjay, Viman Nagar has excellent 2BHK options near the airport. Perfect for frequent travelers.',
            'created_at': datetime.now() - timedelta(days=5)
        },
        {
            'lead_id': created_leads[17].id,
            'sender': 'Agent',
            'message': 'Priya, I have luxury penthouses with city views in Jubilee Hills. Premium properties for HNI clients.',
            'created_at': datetime.now() - timedelta(hours=24)
        },
        {
            'lead_id': created_leads[18].id,
            'sender': 'Agent',
            'message': 'Amit, I found 3BHK options in Chembur and Ghatkopar near top-rated schools. Perfect for families.',
            'created_at': datetime.now() - timedelta(days=8)
        },
        {
            'lead_id': created_leads[19].id,
            'sender': 'Agent',
            'message': 'Kavita, I have affordable 1BHK options in Pimpri and Chinchwad with good rental yield potential.',
            'created_at': datetime.now() - timedelta(days=4)
        }
    ]
    
    created_messages = []
    for msg_data in lead_messages_data:
        message = LeadMessage(
            lead_id=msg_data['lead_id'],
            sender=msg_data['sender'],
            message=msg_data['message'],
            created_at=msg_data['created_at']
        )
        db.session.add(message)
        created_messages.append(message)
    
    db.session.commit()
    print(f"Created {len(created_leads)} lead inquiries and {len(created_messages)} messages")
    return created_leads, created_messages

def create_additional_locality_insights():
    """Create additional locality insights"""
    print("Creating additional locality insights...")
    
    insights_data = [
        {
            'city': 'Mumbai',
            'area': 'Bandra West',
            'price_trend_3yr': 37.5,
            'investment_score': 8.5,
            'rental_yield': 3.2,
            'schools_nearby': 12,
            'hospitals_nearby': 8,
            'malls_nearby': 6,
            'metro_distance': '0.5 km',
            'growth_summary': 'Bandra West continues to be one of Mumbai\'s most sought-after residential destinations. The area has seen consistent price appreciation of 12-15% annually due to excellent connectivity, premium lifestyle amenities, and proximity to business districts. With the upcoming metro line expansion and infrastructure development, property values are expected to appreciate further. The area offers excellent rental yields of 3-4% making it attractive for investors.',
            'created_at': datetime.now() - timedelta(days=1)
        },
        {
            'city': 'Pune',
            'area': 'Hinjewadi',
            'price_trend_3yr': 54.6,
            'investment_score': 9.2,
            'rental_yield': 4.1,
            'schools_nearby': 8,
            'hospitals_nearby': 5,
            'malls_nearby': 4,
            'metro_distance': '2 km (planned)',
            'growth_summary': 'Hinjewadi has emerged as Pune\'s premier IT hub with tremendous growth potential. The area has witnessed 18-20% annual appreciation driven by strong demand from tech professionals. With multiple IT parks, international schools, and improved connectivity, Hinjewadi offers excellent investment opportunities. Rental yields are attractive at 4-5% with high occupancy rates.',
            'created_at': datetime.now() - timedelta(days=2)
        },
        {
            'city': 'Hyderabad',
            'area': 'Gachibowli',
            'price_trend_3yr': 47.4,
            'investment_score': 8.8,
            'rental_yield': 3.8,
            'schools_nearby': 10,
            'hospitals_nearby': 7,
            'malls_nearby': 5,
            'metro_distance': '1 km',
            'growth_summary': 'Gachibowli remains Hyderabad\'s financial district with robust infrastructure development. The area offers excellent investment potential with 15-18% annual appreciation. Strong commercial activity, proximity to international airport, and upcoming metro connectivity make it highly attractive. The area commands premium rental values with consistent demand from corporates.',
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'city': 'Mumbai',
            'area': 'Worli',
            'price_trend_3yr': 31.5,
            'investment_score': 7.5,
            'rental_yield': 2.8,
            'schools_nearby': 6,
            'hospitals_nearby': 9,
            'malls_nearby': 7,
            'metro_distance': '0.2 km',
            'growth_summary': 'Worli offers premium lifestyle with excellent connectivity and sea views. While price appreciation has moderated to 10-12%, the area provides superior livability with world-class amenities. The commercial hub status ensures consistent rental demand. Premium properties in Worli continue to be sought after by HNI individuals and corporates.',
            'created_at': datetime.now() - timedelta(days=4)
        },
        {
            'city': 'Pune',
            'area': 'Koregaon Park',
            'price_trend_3yr': 42.6,
            'investment_score': 8.3,
            'rental_yield': 3.5,
            'schools_nearby': 9,
            'hospitals_nearby': 6,
            'malls_nearby': 8,
            'metro_distance': '1.5 km',
            'growth_summary': 'Koregaon Park represents Pune\'s upscale residential destination with premium infrastructure. The area has seen steady appreciation of 14-16% annually driven by demand from affluent buyers. Excellent connectivity to IT hubs, premium educational institutions, and lifestyle amenities make it highly desirable. Investment potential remains strong with good rental yields.',
            'created_at': datetime.now() - timedelta(days=5)
        },
        {
            'city': 'Hyderabad',
            'area': 'Jubilee Hills',
            'price_trend_3yr': 40.5,
            'investment_score': 8.1,
            'rental_yield': 3.2,
            'schools_nearby': 11,
            'hospitals_nearby': 8,
            'malls_nearby': 6,
            'metro_distance': '2 km',
            'growth_summary': 'Jubilee Hills is Hyderabad\'s most prestigious residential locality with consistent demand from HNI buyers. The area offers excellent infrastructure, proximity to business districts, and premium lifestyle amenities. Price appreciation has been steady at 13-15% annually with strong rental demand. The area continues to attract investment due to its reputation and development potential.',
            'created_at': datetime.now() - timedelta(days=6)
        },
        {
            'city': 'Mumbai',
            'area': 'Andheri East',
            'price_trend_3yr': 35.4,
            'investment_score': 7.8,
            'rental_yield': 3.5,
            'schools_nearby': 7,
            'hospitals_nearby': 6,
            'malls_nearby': 5,
            'metro_distance': '0.3 km',
            'growth_summary': 'Andheri East has emerged as a strategic location due to its proximity to the international airport and metro connectivity. The area has seen 11-13% annual appreciation driven by commercial development and residential demand. Rental yields are attractive at 3-4% with high occupancy from corporate tenants. Infrastructure improvements continue to enhance the area\'s investment appeal.',
            'created_at': datetime.now() - timedelta(days=7)
        },
        {
            'city': 'Pune',
            'area': 'Kalyani Nagar',
            'price_trend_3yr': 38.4,
            'investment_score': 7.9,
            'rental_yield': 3.3,
            'schools_nearby': 8,
            'hospitals_nearby': 7,
            'malls_nearby': 4,
            'metro_distance': '3 km',
            'growth_summary': 'Kalyani Nagar has established itself as Pune\'s premium residential destination with excellent social infrastructure. The area has witnessed 12-14% annual appreciation driven by demand from affluent professionals. Strong connectivity to IT hubs and premium amenities make it highly desirable. Investment potential remains robust with consistent rental demand.',
            'created_at': datetime.now() - timedelta(days=8)
        },
        {
            'city': 'Hyderabad',
            'area': 'Banjara Hills',
            'price_trend_3yr': 36.6,
            'investment_score': 7.6,
            'rental_yield': 3.0,
            'schools_nearby': 10,
            'hospitals_nearby': 9,
            'malls_nearby': 7,
            'metro_distance': '2.5 km',
            'growth_summary': 'Banjara Hills offers premium lifestyle with excellent connectivity and infrastructure. The area has seen steady appreciation of 12-13% annually with consistent demand from high-net-worth individuals. While rental yields are moderate at 3%, the area provides excellent capital appreciation potential. Premium amenities and proximity to business districts maintain its appeal.',
            'created_at': datetime.now() - timedelta(days=9)
        },
        {
            'city': 'Mumbai',
            'area': 'Juhu',
            'price_trend_3yr': 29.4,
            'investment_score': 7.2,
            'rental_yield': 2.6,
            'schools_nearby': 5,
            'hospitals_nearby': 8,
            'malls_nearby': 6,
            'metro_distance': '1 km',
            'growth_summary': 'Juhu remains one of Mumbai\'s most prestigious residential localities with beachfront proximity. The area has seen moderate appreciation of 9-11% annually due to already high base prices. Rental yields are lower at 2.5-3% but the area offers excellent lifestyle benefits. Investment potential is moderate with focus on long-term value preservation.',
            'created_at': datetime.now() - timedelta(days=10)
        },
        {
            'city': 'Pune',
            'area': 'Baner',
            'price_trend_3yr': 49.5,
            'investment_score': 9.0,
            'rental_yield': 3.8,
            'schools_nearby': 7,
            'hospitals_nearby': 5,
            'malls_nearby': 3,
            'metro_distance': '1.8 km',
            'growth_summary': 'Baner has emerged as one of Pune\'s fastest-growing residential destinations with excellent connectivity to IT hubs. The area has witnessed impressive 16-18% annual appreciation driven by strong demand from tech professionals. Rental yields are attractive at 3.5-4% with high occupancy rates. Infrastructure development continues to boost investment potential.',
            'created_at': datetime.now() - timedelta(days=11)
        },
        {
            'city': 'Hyderabad',
            'area': 'HITEC City',
            'price_trend_3yr': 51.6,
            'investment_score': 9.3,
            'rental_yield': 4.2,
            'schools_nearby': 6,
            'hospitals_nearby': 4,
            'malls_nearby': 5,
            'metro_distance': '0.5 km',
            'growth_summary': 'HITEC City continues to be Hyderabad\'s primary IT hub with tremendous growth potential. The area has seen 17-19% annual appreciation driven by strong corporate demand. Rental yields are excellent at 4-4.5% with consistent occupancy from tech companies. The area offers excellent investment opportunities with strong infrastructure support.',
            'created_at': datetime.now() - timedelta(days=12)
        },
        {
            'city': 'Mumbai',
            'area': 'Powai',
            'price_trend_3yr': 39.6,
            'investment_score': 8.0,
            'rental_yield': 3.6,
            'schools_nearby': 9,
            'hospitals_nearby': 7,
            'malls_nearby': 4,
            'metro_distance': '1.2 km',
            'growth_summary': 'Powai has transformed into a premium residential destination with excellent infrastructure and green spaces. The area has seen 13-15% annual appreciation driven by demand from professionals. Strong connectivity to business districts and premium amenities make it highly desirable. Rental yields are attractive at 3.5-4% with consistent demand.',
            'created_at': datetime.now() - timedelta(days=13)
        },
        {
            'city': 'Pune',
            'area': 'Viman Nagar',
            'price_trend_3yr': 44.4,
            'investment_score': 8.4,
            'rental_yield': 3.9,
            'schools_nearby': 8,
            'hospitals_nearby': 6,
            'malls_nearby': 5,
            'metro_distance': '0.8 km',
            'growth_summary': 'Viman Nagar has established itself as a premium residential destination near the airport. The area has witnessed 14-16% annual appreciation driven by demand from aviation professionals and frequent travelers. Excellent connectivity and infrastructure development continue to enhance its investment appeal. Rental yields are strong at 3.5-4%.',
            'created_at': datetime.now() - timedelta(days=14)
        },
        {
            'city': 'Hyderabad',
            'area': 'Madhapur',
            'price_trend_3yr': 50.4,
            'investment_score': 9.1,
            'rental_yield': 4.0,
            'schools_nearby': 7,
            'hospitals_nearby': 5,
            'malls_nearby': 4,
            'metro_distance': '1 km',
            'growth_summary': 'Madhapur has emerged as a key residential and commercial hub near HITEC City. The area has seen 16-18% annual appreciation driven by IT sector growth. Strong rental demand from tech professionals yields 4-4.5% returns. Infrastructure improvements and proximity to business districts make it highly attractive for investment.',
            'created_at': datetime.now() - timedelta(days=15)
        },
        {
            'city': 'Mumbai',
            'area': 'Malabar Hill',
            'price_trend_3yr': 25.5,
            'investment_score': 6.8,
            'rental_yield': 2.2,
            'schools_nearby': 4,
            'hospitals_nearby': 10,
            'malls_nearby': 3,
            'metro_distance': '2 km',
            'growth_summary': 'Malabar Hill represents Mumbai\'s ultra-luxury segment with the highest property values. Price appreciation has moderated to 8-10% annually due to already premium pricing. Rental yields are lower at 2-2.5% but the area offers unmatched prestige and lifestyle. Investment is primarily for wealth preservation and status rather than returns.',
            'created_at': datetime.now() - timedelta(days=16)
        },
        {
            'city': 'Pune',
            'area': 'Aundh',
            'price_trend_3yr': 45.6,
            'investment_score': 8.5,
            'rental_yield': 3.7,
            'schools_nearby': 8,
            'hospitals_nearby': 6,
            'malls_nearby': 4,
            'metro_distance': '2.2 km',
            'growth_summary': 'Aundh has developed into a premium residential destination with excellent infrastructure. The area has seen 15-17% annual appreciation driven by demand from professionals. Strong connectivity to IT hubs and premium amenities make it highly desirable. Investment potential remains strong with good rental yields and consistent demand.',
            'created_at': datetime.now() - timedelta(days=17)
        },
        {
            'city': 'Hyderabad',
            'area': 'Kondapur',
            'price_trend_3yr': 46.5,
            'investment_score': 8.6,
            'rental_yield': 3.9,
            'schools_nearby': 7,
            'hospitals_nearby': 5,
            'malls_nearby': 4,
            'metro_distance': '1.5 km',
            'growth_summary': 'Kondapur has emerged as a strategic residential location near major IT hubs. The area has witnessed 15-17% annual appreciation driven by corporate demand. Rental yields are attractive at 3.5-4% with consistent occupancy. Infrastructure development and proximity to business districts enhance its investment appeal.',
            'created_at': datetime.now() - timedelta(days=18)
        },
        {
            'city': 'Mumbai',
            'area': 'Ghatkopar',
            'price_trend_3yr': 38.4,
            'investment_score': 7.7,
            'rental_yield': 3.4,
            'schools_nearby': 6,
            'hospitals_nearby': 5,
            'malls_nearby': 4,
            'metro_distance': '0.1 km',
            'growth_summary': 'Ghatkopar has transformed into a strategic residential hub with excellent metro connectivity. The area has seen 12-14% annual appreciation driven by infrastructure development. Strong connectivity to business districts and affordable pricing make it attractive for middle-income buyers. Rental yields are good at 3-3.5% with consistent demand.',
            'created_at': datetime.now() - timedelta(days=19)
        },
        {
            'city': 'Pune',
            'area': 'Wakad',
            'price_trend_3yr': 53.4,
            'investment_score': 9.4,
            'rental_yield': 4.1,
            'schools_nearby': 6,
            'hospitals_nearby': 4,
            'malls_nearby': 3,
            'metro_distance': '2.5 km',
            'growth_summary': 'Wakad has emerged as one of Pune\'s fastest-growing residential destinations with excellent IT connectivity. The area has witnessed impressive 17-19% annual appreciation driven by strong demand from tech professionals. Rental yields are excellent at 4-4.5% with high occupancy rates. Infrastructure development continues to boost investment potential.',
            'created_at': datetime.now() - timedelta(days=20)
        }
    ]
    
    created_insights = []
    for insight_data in insights_data:
        insight = LocalityInsight(
            city=insight_data['city'],
            area=insight_data['area'],
            price_trend_3yr=insight_data['price_trend_3yr'],
            investment_score=insight_data['investment_score'],
            rental_yield=insight_data['rental_yield'],
            schools_nearby=insight_data['schools_nearby'],
            hospitals_nearby=insight_data['hospitals_nearby'],
            malls_nearby=insight_data['malls_nearby'],
            metro_distance=insight_data['metro_distance'],
            growth_summary=insight_data['growth_summary']
        )
        db.session.add(insight)
        created_insights.append(insight)
    
    db.session.commit()
    print(f"Created {len(created_insights)} additional locality insights")
    return created_insights

def create_additional_blog_posts():
    """Create additional realistic blog posts"""
    print("Creating additional blog posts...")
    
    blog_posts_data = [
        {
            'title': 'Mumbai Real Estate Market Outlook 2024: Trends and Predictions',
            'slug': 'mumbai-real-estate-market-outlook-2024',
            'excerpt': 'The Mumbai real estate market continues to show resilience and growth potential in 2024 with premium locations maintaining steady demand.',
            'content': 'The Mumbai real estate market continues to show resilience and growth potential in 2024. Premium locations like South Mumbai, Bandra-Worli, and Andheri have maintained steady demand despite global economic uncertainties. The luxury segment has seen particular strength with HNI buyers continuing to invest in prime properties. Infrastructure developments like the coastal road and metro expansions are expected to further boost property values. Residential prices in prime locations are expected to appreciate 8-12% annually. The commercial office space market is seeing consolidation with Grade A buildings commanding premium rentals. Investors are advised to focus on properties with good connectivity and upcoming infrastructure benefits.',
            'category': 'Market Analysis',
            'tags': 'Mumbai, Real Estate, Market Analysis, Investment',
            'author_name': 'UrbanEstate AI Research Team',
            'status': 'published',
            'featured': True,
            'created_at': datetime.now() - timedelta(days=1)
        },
        {
            'title': 'Pune IT Corridor: Real Estate Investment Hotspots',
            'slug': 'pune-it-corridor-real-estate-investment',
            'excerpt': 'Pune\'s IT corridor spanning Hinjewadi, Wakad, and Baner continues to be the hottest real estate investment destination.',
            'content': 'Pune\'s IT corridor spanning Hinjewadi, Wakad, and Baner continues to be the hottest real estate investment destination. The area has witnessed 18-22% annual appreciation over the past three years. Strong demand from tech professionals has driven both residential and commercial property values. The upcoming metro line and international airport connectivity are expected to further fuel growth. 2BHK and 3BHK apartments in the 50-150 lakh range are particularly in demand. Rental yields of 4-5% make it attractive for investors. The area offers excellent social infrastructure with international schools, hospitals, and shopping centers.',
            'category': 'Investment Guide',
            'tags': 'Pune, IT Corridor, Investment, Hinjewadi',
            'author_name': 'UrbanEstate AI Analytics',
            'status': 'published',
            'featured': False,
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'title': 'Hyderabad Real Estate: Emerging Opportunities in 2024',
            'slug': 'hyderabad-real-estate-emerging-opportunities-2024',
            'excerpt': 'Hyderabad has emerged as one of India\'s most dynamic real estate markets with consistent growth across residential and commercial segments.',
            'content': 'Hyderabad has emerged as one of India\'s most dynamic real estate markets with consistent growth across residential and commercial segments. The financial district of Gachibowli and upscale areas like Jubilee Hills and Banjara Hills continue to command premium values. The city\'s excellent infrastructure, growing IT sector, and favorable government policies have attracted significant investment. Property prices have appreciated 12-18% annually in prime locations. The upcoming metro rail expansion and airport development are expected to further boost connectivity. Investors should focus on properties near IT hubs and infrastructure projects for maximum returns.',
            'category': 'Market Trends',
            'tags': 'Hyderabad, Real Estate, Investment, Gachibowli',
            'author_name': 'UrbanEstate AI Market Research',
            'status': 'published',
            'featured': True,
            'created_at': datetime.now() - timedelta(days=5)
        },
        {
            'title': 'Smart Home Technology: Transforming Indian Real Estate',
            'slug': 'smart-home-technology-transforming-indian-real-estate',
            'excerpt': 'Smart home technology is rapidly becoming a standard feature in Indian residential properties with IoT devices and automation systems.',
            'content': 'Smart home technology is rapidly becoming a standard feature in Indian residential properties. Home automation systems, IoT devices, and energy management solutions are no longer luxury amenities but expected features. Modern buyers are looking for properties equipped with smart lighting, climate control, security systems, and voice assistants. Properties with integrated smart home features command 8-12% premium in the market. Developers are increasingly offering these as standard amenities in premium projects. The technology not only enhances convenience but also improves energy efficiency and security. Home automation is particularly popular among young professionals and NRI buyers who value remote monitoring and control.',
            'category': 'Technology',
            'tags': 'Smart Homes, Technology, Real Estate Trends',
            'author_name': 'UrbanEstate AI Tech Insights',
            'status': 'published',
            'featured': False,
            'created_at': datetime.now() - timedelta(days=7)
        },
        {
            'title': 'RERA Compliance: Protecting Home Buyers in India',
            'slug': 'rera-compliance-protecting-home-buyers-india',
            'excerpt': 'The Real Estate Regulatory Authority (RERA) has significantly transformed the Indian real estate landscape, providing much-needed protection to home buyers.',
            'content': 'The Real Estate Regulatory Authority (RERA) has significantly transformed the Indian real estate landscape, providing much-needed protection to home buyers. RERA has brought transparency in project approvals, construction quality, and delivery timelines. Developers are now required to register projects and provide regular updates on progress. The authority has established mechanisms for dispute resolution and compensation for delays. Home buyers should verify RERA registration before investing and use the portal for tracking project status. The compliance has improved buyer confidence and reduced fraudulent activities. Understanding RERA provisions is essential for safe property investment in India.',
            'category': 'Legal Guide',
            'tags': 'RERA, Real Estate Law, Buyer Protection',
            'author_name': 'UrbanEstate AI Legal Team',
            'status': 'published',
            'featured': True,
            'created_at': datetime.now() - timedelta(days=10)
        },
        {
            'title': 'Real Estate Investment Strategies for Young Professionals',
            'slug': 'real-estate-investment-strategies-young-professionals',
            'excerpt': 'Young professionals in India are increasingly turning to real estate as a wealth-building tool with rising incomes and access to home loans.',
            'content': 'Young professionals in India are increasingly turning to real estate as a wealth-building tool. With rising incomes and access to home loans, many are making their first property investments in their late 20s and early 30s. The strategy often involves starting with affordable 1BHK or 2BHK properties in emerging locations. IT professionals particularly favor properties near their workplaces for convenience and potential rental income. The key is to balance EMI affordability with long-term appreciation potential. Financial planning should include maintenance costs, property taxes, and potential vacancy periods. Real estate offers diversification benefits and can serve as a hedge against inflation.',
            'category': 'Investment Strategy',
            'tags': 'Investment, Young Professionals, Real Estate Strategy',
            'author_name': 'UrbanEstate AI Investment Advisory',
            'status': 'published',
            'featured': False,
            'created_at': datetime.now() - timedelta(days=12)
        },
        {
            'title': 'NRI Real Estate Investment: Guide to Buying Property in India',
            'slug': 'nri-real-estate-investment-guide-buying-property-india',
            'excerpt': 'Non-Resident Indians (NRIs) continue to be significant investors in Indian real estate, driven by emotional connection and investment potential.',
            'content': 'Non-Resident Indians (NRIs) continue to be significant investors in Indian real estate, driven by emotional connection and investment potential. The rupee depreciation and strong rental yields make Indian property attractive for NRI investors. Popular investment destinations include Mumbai, Pune, Bangalore, and Hyderabad. NRIs need to understand specific regulations including FEMA guidelines, tax implications, and repatriation rules. Due diligence should include verifying property titles, RERA compliance, and developer reputation. Property management services are essential for maintaining and renting out the property. Digital platforms have made it easier for NRIs to monitor and manage their investments remotely.',
            'category': 'NRI Guide',
            'tags': 'NRI Investment, Real Estate Guide, Foreign Investment',
            'author_name': 'UrbanEstate AI NRI Desk',
            'status': 'published',
            'featured': True,
            'created_at': datetime.now() - timedelta(days=14)
        },
        {
            'title': 'Commercial Real Estate: Post-Pandemic Recovery Trends',
            'slug': 'commercial-real-estate-post-pandemic-recovery-trends',
            'excerpt': 'The commercial real estate sector in India is showing strong recovery post-pandemic with changing office space requirements.',
            'content': 'The commercial real estate sector in India is showing strong recovery post-pandemic with changing office space requirements. Hybrid work models have led to increased demand for flexible office spaces and co-working facilities. Grade A office buildings in prime locations continue to command premium rentals. The retail sector is seeing consolidation with premium malls performing better than traditional markets. Warehousing and logistics real estate has boomed due to e-commerce growth. Investors are focusing on properties with modern amenities, sustainability features, and digital infrastructure. The sector offers attractive rental yields of 6-8% compared to residential properties.',
            'category': 'Commercial Real Estate',
            'tags': 'Commercial Real Estate, Office Space, Post-Pandemic',
            'author_name': 'UrbanEstate AI Commercial Analysis',
            'status': 'published',
            'featured': False,
            'created_at': datetime.now() - timedelta(days=16)
        },
        {
            'title': 'Sustainable Living: Green Buildings and Eco-Friendly Homes',
            'slug': 'sustainable-living-green-buildings-eco-friendly-homes',
            'excerpt': 'Sustainable and eco-friendly buildings are gaining significant traction in Indian real estate with developers incorporating green building features.',
            'content': 'Sustainable and eco-friendly buildings are gaining significant traction in Indian real estate. Developers are increasingly incorporating green building features to meet environmental regulations and buyer preferences. Features include rainwater harvesting, solar panels, energy-efficient lighting, and waste management systems. Green buildings typically offer 20-30% reduction in energy consumption and water usage. Buyers are willing to pay 5-10% premium for certified green buildings. The government is promoting sustainable construction through various incentives and regulations. These buildings not only reduce environmental impact but also offer long-term cost savings and healthier living environments.',
            'category': 'Sustainability',
            'tags': 'Green Buildings, Sustainable Living, Eco-Friendly',
            'author_name': 'UrbanEstate AI Sustainability Team',
            'status': 'published',
            'featured': True,
            'created_at': datetime.now() - timedelta(days=18)
        },
        {
            'title': 'Real Estate Financing: Understanding Home Loan Options',
            'slug': 'real-estate-financing-understanding-home-loan-options',
            'excerpt': 'Home loans remain the primary financing option for Indian home buyers, with banks and housing finance companies offering various products.',
            'content': 'Home loans remain the primary financing option for Indian home buyers, with banks and housing finance companies offering various products. Interest rates have stabilized around 8-9% for most borrowers. Key factors affecting loan eligibility include credit score, income stability, and existing debt obligations. The loan-to-value ratio typically ranges from 80-90% of property value. Borrowers should compare processing fees, prepayment charges, and customer service quality. Government schemes like PMAY provide subsidies for first-time home buyers. Understanding terms like EMI, tenure, and floating vs fixed rates is crucial for making informed decisions.',
            'category': 'Finance',
            'tags': 'Home Loans, Financing, Real Estate Finance',
            'author_name': 'UrbanEstate AI Financial Advisory',
            'status': 'published',
            'featured': False,
            'created_at': datetime.now() - timedelta(days=20)
        },
        {
            'title': 'Property Registration and Legal Due Diligence in India',
            'slug': 'property-registration-legal-due-diligence-india',
            'excerpt': 'Property registration is a critical step in real estate transactions that requires careful attention to legal details.',
            'content': 'Property registration is a critical step in real estate transactions that requires careful attention to legal details. The registration process involves stamp duty payment, document verification, and registration at the sub-registrar office. Buyers must conduct thorough due diligence including verifying property title, building approvals, and encumbrance certificates. Common legal issues include unclear titles, unauthorized construction, and pending litigation. Engaging a qualified real estate lawyer is essential for complex transactions. Digital registration initiatives have streamlined the process but physical verification remains important. Understanding state-specific regulations and stamp duty rates is crucial for budget planning.',
            'category': 'Legal Guide',
            'tags': 'Property Registration, Legal Due Diligence, Real Estate Law',
            'author_name': 'UrbanEstate AI Legal Advisory',
            'status': 'published',
            'featured': True,
            'created_at': datetime.now() - timedelta(days=22)
        },
        {
            'title': 'Real Estate Portfolio Diversification Strategies',
            'slug': 'real-estate-portfolio-diversification-strategies',
            'excerpt': 'Portfolio diversification is key to successful real estate investment, balancing risk and returns across different property types and locations.',
            'content': 'Portfolio diversification is key to successful real estate investment, balancing risk and returns across different property types and locations. Investors should consider mixing residential and commercial properties to optimize returns. Geographic diversification across different cities reduces location-specific risks. Different property types offer varying risk-return profiles - residential properties provide stable appreciation while commercial properties offer higher rental yields. The ideal allocation depends on investment goals, risk tolerance, and investment horizon. Regular portfolio review and rebalancing ensures alignment with changing market conditions and personal circumstances.',
            'category': 'Investment Strategy',
            'tags': 'Portfolio Diversification, Investment Strategy, Risk Management',
            'author_name': 'UrbanEstate AI Portfolio Management',
            'status': 'published',
            'featured': False,
            'created_at': datetime.now() - timedelta(days=24)
        },
        {
            'title': 'Emerging Real Estate Markets: Tier-2 and Tier-3 Cities',
            'slug': 'emerging-real-estate-markets-tier-2-tier-3-cities',
            'excerpt': 'Tier-2 and Tier-3 cities in India are emerging as attractive real estate investment destinations with high growth potential.',
            'content': 'Tier-2 and Tier-3 cities in India are emerging as attractive real estate investment destinations with high growth potential. Cities like Jaipur, Lucknow, Indore, and Coimbatore are witnessing rapid infrastructure development and economic growth. These cities offer affordable property prices compared to metro cities with appreciation potential of 15-20% annually. The government\'s focus on developing smart cities and improving connectivity is driving growth in these markets. IT companies are expanding to these cities, creating job opportunities and housing demand. Investors should focus on cities with strong economic fundamentals and infrastructure development plans.',
            'category': 'Emerging Markets',
            'tags': 'Tier-2 Cities, Emerging Markets, Real Estate Growth',
            'author_name': 'UrbanEstate AI Emerging Markets',
            'status': 'published',
            'featured': True,
            'created_at': datetime.now() - timedelta(days=26)
        },
        {
            'title': 'Real Estate Technology: Proptech Revolution in India',
            'slug': 'real-estate-technology-proptech-revolution-india',
            'excerpt': 'Proptech (property technology) is revolutionizing the Indian real estate sector with digital innovations transforming how properties are bought, sold, and managed.',
            'content': 'Proptech (property technology) is revolutionizing the Indian real estate sector with digital innovations transforming how properties are bought, sold, and managed. Online platforms are making property search more transparent and efficient with virtual tours and AI-powered recommendations. Blockchain technology is being explored for secure property transactions and title verification. IoT devices are enabling smart building management and predictive maintenance. Data analytics is helping investors make informed decisions based on market trends and predictive models. Digital payment systems and online documentation are streamlining transaction processes. The adoption of proptech is improving transparency, reducing fraud, and enhancing customer experience.',
            'category': 'Technology',
            'tags': 'Proptech, Real Estate Technology, Digital Innovation',
            'author_name': 'UrbanEstate AI Technology Insights',
            'status': 'published',
            'featured': False,
            'created_at': datetime.now() - timedelta(days=28)
        },
        {
            'title': 'Luxury Real Estate Market: Trends and Opportunities',
            'slug': 'luxury-real-estate-market-trends-opportunities',
            'excerpt': 'The luxury real estate segment in India is witnessing strong growth driven by increasing HNI population and changing lifestyle preferences.',
            'content': 'The luxury real estate segment in India is witnessing strong growth driven by increasing HNI population and changing lifestyle preferences. Luxury properties are defined by premium locations, exclusive amenities, and superior build quality. Key markets include Mumbai\'s South Mumbai, Delhi\'s Lutyens\' Zone, and Bangalore\'s Whitefield. Buyers are increasingly seeking properties with smart home features, sustainability certifications, and wellness amenities. The segment has shown resilience during economic downturns with consistent demand from wealthy individuals. Luxury properties offer lower rental yields but higher capital appreciation potential. Developers are focusing on ultra-luxury projects with personalized services and exclusive facilities.',
            'category': 'Luxury Real Estate',
            'tags': 'Luxury Real Estate, HNI Properties, Premium Housing',
            'author_name': 'UrbanEstate AI Luxury Market Analysis',
            'status': 'published',
            'featured': True,
            'created_at': datetime.now() - timedelta(days=30)
        },
        {
            'title': 'Real Estate Taxation: Understanding Tax Implications',
            'slug': 'real-estate-taxation-understanding-tax-implications',
            'excerpt': 'Understanding tax implications is crucial for real estate investors to optimize returns and ensure compliance with tax regulations.',
            'content': 'Understanding tax implications is crucial for real estate investors to optimize returns and ensure compliance. Capital gains tax applies when selling properties, with rates varying based on holding period. Long-term capital gains (held for more than 2 years) are taxed at 20% with indexation benefits. Short-term gains are taxed at applicable income tax slabs. Home loan interest and principal payments offer tax deductions under various sections. Property owners must pay annual property tax to local authorities. Rental income is taxable after standard deductions. GST applies to under-construction properties at 1% for affordable housing and 5% for others. Proper tax planning can significantly improve investment returns.',
            'category': 'Taxation',
            'tags': 'Real Estate Taxation, Capital Gains, Tax Planning',
            'author_name': 'UrbanEstate AI Tax Advisory',
            'status': 'published',
            'featured': False,
            'created_at': datetime.now() - timedelta(days=32)
        },
        {
            'title': 'Real Estate Market Cycles: Timing Your Investment',
            'slug': 'real-estate-market-cycles-timing-investment',
            'excerpt': 'Understanding real estate market cycles is essential for making informed investment decisions and maximizing returns.',
            'content': 'Understanding real estate market cycles is essential for making informed investment decisions. Real estate markets typically follow cyclical patterns of expansion, peak, contraction, and recovery. During expansion phases, demand outpaces supply leading to price appreciation. Peak markets show maximum activity but also highest prices. Contraction phases see reduced demand and price corrections. Recovery phases present buying opportunities before the next expansion. Key indicators include interest rates, GDP growth, employment rates, and government policies. Investors should adopt different strategies based on market phases - buying during recovery, holding during expansion, and being cautious at peaks. Long-term investors benefit from staying invested across cycles.',
            'category': 'Market Analysis',
            'tags': 'Market Cycles, Investment Timing, Real Estate Economics',
            'author_name': 'UrbanEstate AI Market Cycles',
            'status': 'published',
            'featured': True,
            'created_at': datetime.now() - timedelta(days=34)
        },
        {
            'title': 'Co-living Spaces: The Future of Urban Housing',
            'slug': 'co-living-spaces-future-urban-housing',
            'excerpt': 'Co-living spaces are emerging as a popular housing solution in urban India, particularly among young professionals and students.',
            'content': 'Co-living spaces are emerging as a popular housing solution in urban India, particularly among young professionals and students. These spaces offer fully furnished private rooms with shared common areas like kitchens, living rooms, and workspaces. The concept addresses urban housing affordability challenges while providing community living experiences. Co-living operators handle maintenance, utilities, and community events, making it hassle-free for residents. The sector has seen significant investment from venture capital and real estate developers. Key markets include Mumbai, Bangalore, Pune, and Hyderabad with high student and working populations. Co-living offers 20-30% cost savings compared to traditional rentals while providing premium amenities and flexibility.',
            'category': 'Housing Trends',
            'tags': 'Co-living, Urban Housing, Shared Living',
            'author_name': 'UrbanEstate AI Housing Trends',
            'status': 'published',
            'featured': False,
            'created_at': datetime.now() - timedelta(days=36)
        },
        {
            'title': 'Real Estate and ESG: Environmental, Social, and Governance Factors',
            'slug': 'real-estate-esg-environmental-social-governance-factors',
            'excerpt': 'ESG (Environmental, Social, and Governance) factors are becoming increasingly important in real estate investment decisions.',
            'content': 'ESG (Environmental, Social, and Governance) factors are becoming increasingly important in real estate investment decisions. Environmental factors include energy efficiency, carbon footprint, and sustainable building practices. Social factors encompass community impact, accessibility, and tenant well-being. Governance involves transparency, ethical practices, and stakeholder management. ESG-compliant properties are seeing higher demand from institutional investors and premium tenants. Green building certifications like LEED and IGBC are becoming standard requirements. Properties with strong ESG credentials command premium rentals and better occupancy rates. Investors are using ESG metrics to assess long-term sustainability and risk management.',
            'category': 'ESG',
            'tags': 'ESG, Sustainable Real Estate, Green Buildings',
            'author_name': 'UrbanEstate AI ESG Advisory',
            'status': 'published',
            'featured': True,
            'created_at': datetime.now() - timedelta(days=38)
        }
    ]
    
    created_posts = []
    for post_data in blog_posts_data:
        post = BlogPost(
            title=post_data['title'],
            slug=post_data['slug'],
            excerpt=post_data['excerpt'],
            content=post_data['content'],
            category=post_data['category'],
            tags=post_data['tags'],
            author_name=post_data['author_name'],
            status=post_data['status'],
            featured=post_data['featured'],
            created_at=post_data['created_at']
        )
        db.session.add(post)
        created_posts.append(post)
    
    db.session.commit()
    print(f"Created {len(created_posts)} additional blog posts")
    return created_posts

if __name__ == '__main__':
    main()
